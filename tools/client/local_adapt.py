"""用当前网络独立检查每条线路，生成本机 Clash / Mihomo 配置和汇总报告。"""
from __future__ import annotations

import argparse
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from contextlib import contextmanager, ExitStack
import copy
import datetime as dt
from functools import lru_cache
import hashlib
import http.client
import ipaddress
from itertools import zip_longest
import json
import os
from pathlib import Path
import re
import shutil
import socket
import ssl
import subprocess
import sys
import tempfile
import time
from urllib.error import HTTPError
from urllib.parse import urlsplit
from urllib.request import HTTPRedirectHandler, Request, build_opener


DEFAULT_SOURCE = "https://lemonnova.github.io/free-clash-nodes/sub/auto.yaml"
RAW_SOURCE = "https://raw.githubusercontent.com/lemonnova/free-clash-nodes/main/sub/auto.yaml"
MANUAL = "手动选择"
AUTO = "跨区自动"
LOCAL = "自动切换 · "
GEMINI = "🚀 Gemini"
SPECIAL = "🔄 Gemini 故障切换"
BACKUP = "🛟 Gemini 备用"
SHORTLISTS = {"亚洲优选", "美国优选", "网页优先", "视频优先"}
GOOGLE = "https://www.google.com/generate_204"
GEMINI_URL = "https://gemini.google.com/app"
CHALLENGES = (
    b"unusual traffic", b"our systems have detected", b'id="captcha-form"',
    b"<title>just a moment", b"google.com/sorry/index",
)
MAX_SOURCE = 16 * 1024 * 1024
MAX_BODY = 65536
TIMEOUT = 6
BATCH_SIZE = 36
MAX_ACTIVE = 36
WINDOW_FLAGS = getattr(subprocess, "CREATE_NO_WINDOW", 0)
PORTABLE = getattr(sys, "frozen", False)
YAML_DROP = (len(sys.argv) == 2 and not sys.argv[1].startswith("-")
             and Path(sys.argv[1]).suffix.lower() in (".yaml", ".yml"))
INTERACTIVE = (__name__ == "__main__" and os.name == "nt" and (len(sys.argv) == 1 or YAML_DROP)
               and sys.stdin is not None and sys.stdin.isatty())


class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self, *args):
        return None


def read_http_body(response, limit, deadline, connection=None):
    body = bytearray()
    while not response.isclosed() and len(body) < limit:
        remaining = deadline - time.monotonic()
        if remaining <= 0:
            raise TimeoutError
        if connection is not None:
            connection.settimeout(remaining)
        chunk = response.read1(min(MAX_BODY, limit - len(body)))
        if not chunk:
            break
        body.extend(chunk)
    if time.monotonic() > deadline:
        raise TimeoutError
    # read1() can return EOF without raising when Content-Length is unmet.
    if len(body) < limit and isinstance(response.length, int) and response.length > 0:
        raise http.client.IncompleteRead(bytes(body), response.length)
    return bytes(body)


def read_source(source, timeout=25):
    if "://" in source:
        try:
            url = urlsplit(source)
            if url.scheme != "https" or not url.hostname or url.username is not None or url.port == 0:
                raise ValueError
            request = Request(source, headers={"User-Agent": "free-clash-nodes-local/1"})
        except ValueError:
            raise ValueError("远程订阅需使用有效的无凭据 HTTPS 地址") from None
        deadline = time.monotonic() + timeout
        with build_opener(NoRedirect()).open(request, timeout=timeout) as stream:
            data = read_http_body(stream, MAX_SOURCE + 1, deadline)
    else:
        with Path(source).open("rb") as stream:
            data = stream.read(MAX_SOURCE + 1)
    if not data or len(data) > MAX_SOURCE:
        raise ValueError("订阅为空或超过 16 MiB")
    return data


def read_subscription(source):
    """Only fail over for the public default. Never forward a user's URL or local path."""
    if source != DEFAULT_SOURCE:
        return read_source(source)
    try:
        return read_source(DEFAULT_SOURCE, timeout=12)
    except HTTPError as exc:
        exc.close()
        if exc.code not in (404, 408, 500, 502, 503, 504):
            raise
    except (OSError, http.client.HTTPException):
        pass
    print("GitHub Pages 暂时无法下载，正在尝试本项目的 GitHub Raw 备用地址。", file=sys.stderr)
    return read_source(RAW_SOURCE, timeout=13)


def validate_rules(rules, groups):
    if not isinstance(rules, list) or rules[-1:] != ["MATCH,手动选择"]:
        raise ValueError("请选择本项目的规则模式订阅")
    allowed = {"DIRECT", "REJECT", MANUAL}
    if GEMINI in groups:
        allowed.add(GEMINI)
    for rule in rules[:-1]:
        fields = rule.split(",") if isinstance(rule, str) else []
        if len(fields) != 3 and not (len(fields) == 4 and fields[-1] == "no-resolve"):
            raise ValueError("服务分流规则无效，请重新下载订阅")
        if not fields[1].strip() or fields[2] not in allowed or fields[0] not in (
            "DOMAIN", "DOMAIN-SUFFIX", "DOMAIN-KEYWORD", "PROCESS-NAME",
            "IP-CIDR", "IP-CIDR6", "IP-ASN", "GEOIP", "NETWORK",
        ):
            raise ValueError("请选择本项目内置分流规则的配置")


def load_config(data):
    """Accept the project's self-contained profiles. Keep control of the test process local."""
    try:
        doc = json.loads(data)
    except (ValueError, RecursionError):
        try:
            import yaml
        except ImportError:
            raise ValueError("其他 YAML 文件需要 PyYAML。请使用本项目原始订阅或安装 PyYAML") from None
        try:
            doc = yaml.load(data, Loader=getattr(yaml, "CSafeLoader", yaml.SafeLoader))
        except (yaml.YAMLError, ValueError, RecursionError):
            raise ValueError("订阅内容无法解析，请检查文件格式") from None
    if not isinstance(doc, dict) or not isinstance(doc.get("proxies"), list):
        raise ValueError("请选择本项目的 Clash 完整配置或自动选线版")
    if not doc["proxies"] or not isinstance(doc.get("proxy-groups"), list):
        raise ValueError("订阅没有候选节点或地区组")
    names = set()
    for item in doc["proxies"] + doc["proxy-groups"]:
        name = item.get("name") if isinstance(item, dict) else None
        if not isinstance(name, str) or not name or name in names or name in ("DIRECT", "REJECT"):
            raise ValueError("节点或组名称缺失、重复或保留")
        names.add(name)
    for proxy in doc["proxies"]:
        host = proxy.get("server")
        if not isinstance(host, str) or not host or proxy.get("type") not in (
            "ss", "ssr", "vmess", "vless", "trojan", "http", "socks5", "hysteria",
            "hysteria2", "tuic", "anytls", "snell", "wireguard", "mieru",
        ):
            raise ValueError("订阅包含不支持的节点类型或地址")
        if any(key in proxy for key in ("dialer-proxy", "interface-name", "routing-mark", "plugin",
                                        "plugin-path", "client-cert", "client-key", "certificate",
                                        "ca", "ca-str", "private-key", "users", "listeners", "tunnels")):
            raise ValueError("请选择不含上游链路、网卡绑定、外部文件和插件的公开配置")
        if isinstance(proxy.get("port"), str) and re.fullmatch(r"[0-9]{1,5}", proxy["port"]):
            proxy["port"] = int(proxy["port"])
        if type(proxy.get("port")) is not int or not 1 <= proxy["port"] <= 65535:
            raise ValueError("节点端口无效")
        try:
            address = ipaddress.ip_address(host.strip("[]"))
        except ValueError:
            try:
                host = host.encode("idna").decode("ascii").lower().removesuffix(".")
            except UnicodeError:
                raise ValueError("节点地址无效") from None
            if "." not in host or host == "localhost.localdomain" or len(host) > 253 or any(
                not re.fullmatch(r"[a-z0-9_][a-z0-9_-]{0,62}", part) or part.endswith("-")
                for part in host.split(".")
            ) or host.endswith(
                (".localhost", ".local", ".internal", ".lan")
            ) or re.fullmatch(r"(?:0x[0-9a-f]+|\d+)(?:\.(?:0x[0-9a-f]+|\d+))*", host):
                raise ValueError("节点地址无效") from None
        else:
            target = getattr(address, "ipv4_mapped", None) or address
            if not target.is_global or target.is_multicast or "%" in host:
                raise ValueError("节点地址需为公网地址")
    for group in doc["proxy-groups"]:
        if group.get("type") not in ("select", "fallback", "url-test") or not isinstance(group.get("proxies"), list):
            raise ValueError("请使用自带节点的选择组配置")
        if any(not isinstance(ref, str) or (ref not in names and ref not in ("DIRECT", "REJECT"))
               for ref in group["proxies"]):
            raise ValueError("组内存在无效引用")
    if not doc["proxy-groups"] or doc["proxy-groups"][0]["name"] != MANUAL:
        raise ValueError("请选择含「手动选择」的主订阅或自动选线版")
    groups = {g["name"] for g in doc["proxy-groups"]}
    rules = doc.get("rules")
    validate_rules(rules, groups)
    metadata = doc.get("x-routing-rules", {})
    network = [rule for rule in rules if rule.startswith("NETWORK,")]
    if not isinstance(metadata, dict):
        raise ValueError("分流规则说明无效")
    if metadata.get("domains_before_service_ips") is True:
        seen_service_ip = False
        for rule in rules:
            if rule.startswith(("DOMAIN-KEYWORD,", "PROCESS-NAME,")) or (
                seen_service_ip and rule.startswith(("DOMAIN,", "DOMAIN-SUFFIX,"))
            ):
                raise ValueError("订阅的服务规则会抢先匹配国内应用，请重新下载")
            if rule.startswith(("IP-CIDR,", "IP-CIDR6,", "IP-ASN,")):
                fields = rule.split(",")
                if fields[2] in (MANUAL, GEMINI):
                    seen_service_ip = True
    if metadata.get("service_asns_after_geoip") is True:
        country = "GEOIP,CN,DIRECT"
        if rules.count(country) != 1 or any(
            rule.startswith("IP-ASN,") for rule in rules[:rules.index(country)]
        ):
            raise ValueError("订阅的大陆 IP 分流顺序有误，请重新下载")
    if network or "udp_fallback" in metadata:
        guard = ["NETWORK,udp,手动选择", "NETWORK,udp,REJECT"]
        if metadata.get("udp_fallback") != "REJECT" or network != guard or rules[-3:-1] != guard:
            raise ValueError("UDP 分流规则不完整，请重新下载订阅")
        # Mihomo skips a proxy rule when its selected node lacks UDP support.
        # Every service must have an adjacent guard with identical match options.
        expected = None
        for rule in rules[:-3]:
            if expected is not None:
                if rule != expected:
                    raise ValueError("UDP 保护规则与服务不匹配，请重新下载订阅")
                expected = None
                continue
            fields = rule.split(",")
            if fields[2] not in ("DIRECT", MANUAL, GEMINI):
                raise ValueError("服务分流目标无效，请重新下载订阅")
            if fields[2] != "DIRECT":
                fields[2] = "REJECT"
                expected = ",".join(fields)
        if expected is not None:
            raise ValueError("缺少 UDP 保护规则，请重新下载订阅")
    grouped = regions(doc)
    if not grouped:
        raise ValueError("配置中缺少地区组，请选用原始订阅")
    menu = [name for name in doc["proxy-groups"][0]["proxies"] if name in grouped or name in SHORTLISTS]
    if len(menu) != len(set(menu)) or not set(menu).issubset(groups):
        raise ValueError("手动选择中的地区或优选组重复或缺失")
    generated = {AUTO, *(LOCAL + name for name in menu)}
    if GEMINI in groups:
        generated.add(SPECIAL)
    if any(p["name"] in generated for p in doc["proxies"]):
        raise ValueError("节点名与本地自动切换组冲突")
    members = [name for group in grouped.values() for name in group]
    if len(members) != len(set(members)) or not set(members).issubset(p["name"] for p in doc["proxies"]):
        raise ValueError("地区组含有重复或无效节点")
    return doc


def binary_path(value):
    if value:
        path = Path(value).expanduser()
        if path.is_file():
            return path.resolve()
        raise ValueError("找不到指定的 Mihomo 内核")
    for name in ("mihomo", "verge-mihomo", "mihomo-windows-amd64-compatible"):
        path = shutil.which(name + (".exe" if os.name == "nt" else ""))
        if path:
            return Path(path).resolve()
    if os.name == "nt":
        roots = [Path(os.environ[key]) for key in ("ProgramFiles", "ProgramFiles(x86)", "LOCALAPPDATA")
                 if os.environ.get(key)]
        roots.extend((Path("D:/"), Path("C:/")))
        for root in roots:
            for folder in ("Clash Verge", "Clash Verge Rev", "Programs/Clash Verge", "Programs/Clash Verge Rev"):
                path = root / folder / "verge-mihomo.exe"
                if path.is_file():
                    return path
    if INTERACTIVE:
        chosen = input("请拖入 verge-mihomo.exe 或 mihomo.exe，按回车确认。\n").strip().strip('"')
        if chosen:
            return binary_path(chosen)
    raise ValueError("找不到内核，请用 --binary 指定 verge-mihomo.exe 或 mihomo 的完整路径")


@lru_cache(maxsize=1)
def tls_context():
    context = ssl.create_default_context()
    context.set_alpn_protocols(["http/1.1"])
    return context


def redirect_reason(location):
    """Return a fixed category without storing or following the Location URL."""
    if not isinstance(location, str) or not location:
        return "redirect"
    try:
        target = urlsplit(location)
        if target.scheme not in ("", "http", "https") or target.username is not None:
            return "redirect"
        if target.port not in (None, 80, 443):
            return "redirect"
    except ValueError:
        return "redirect"
    if target.hostname == "consent.google.com":
        return "consent"
    relative = not target.scheme and not target.netloc and not location.startswith("//")
    if relative or target.hostname in ("google.com", "www.google.com", "gemini.google.com"):
        path = target.path.lower()
        if path == "/sorry" or path.startswith("/sorry/"):
            return "challenge"
    return "redirect"


def probe(port, host, path, expected, keyword=b""):
    """Explicit CONNECT keeps the SNI, certificate check and destination on the assigned path."""
    start = time.monotonic()
    conn = http.client.HTTPSConnection("127.0.0.1", port, context=tls_context(), timeout=TIMEOUT)
    conn.set_tunnel(host, 443)
    try:
        conn.request("GET", path, headers={"Host": host, "User-Agent": "Mozilla/5.0",
                     "Accept-Encoding": "identity", "Cache-Control": "no-cache"})
        connection = conn.sock
        deadline = start + TIMEOUT
        remaining = deadline - time.monotonic()
        if remaining <= 0:
            return "timeout", 0
        if connection is not None:
            connection.settimeout(remaining)
        with conn.getresponse() as response:
            if time.monotonic() > deadline:
                return "timeout", 0
            if 300 <= response.status < 400:
                return redirect_reason(response.getheader("Location")), 0
            if response.status != expected:
                return f"http_{response.status}", 0
            if keyword:
                page = read_http_body(response, MAX_BODY, deadline, connection).lower()
                if b"<title>before you continue" in page:
                    return "consent", 0
                if any(marker in page for marker in CHALLENGES):
                    return "challenge", 0
                if b"<html" not in page or keyword not in page:
                    return "unexpected_page", 0
        elapsed = time.monotonic() - start
        if elapsed > TIMEOUT:
            return "timeout", 0
        return "", max(1, round(elapsed * 1000))
    except TimeoutError:
        return "timeout", 0
    except ssl.SSLError:
        return "tls", 0
    except (http.client.HTTPException, OSError):
        return "connection", 0
    finally:
        conn.close()


def check_node(port, specialist=False):
    reason, delay = probe(port, "www.google.com", "/generate_204", 204)
    if reason:
        return {"reason": "204_" + reason}
    reason, _ = probe(port, "www.google.com", "/", 200, b"google")
    if reason:
        return {"reason": "home_" + reason}
    result = {"reason": "", "ms": delay}
    if specialist:
        for path in ("/app", "/?hl=en-GB"):
            reason, _ = probe(port, "gemini.google.com", path, 200, b"gemini")
            if reason:
                break
        result["gemini"] = not reason
        if reason:
            result["gemini_reason"] = "gemini_" + reason
    return result


@contextmanager
def kernel(nodes, executable, folder, ipv6):
    """Hold all port reservations until the instant the isolated kernel starts."""
    with ExitStack() as sockets:
        listeners, proxies, ports = [], [], {}
        for i, proxy in enumerate(nodes):
            sock = sockets.enter_context(socket.socket())
            sock.bind(("127.0.0.1", 0))
            port = sock.getsockname()[1]
            alias = f"node-{i}"
            ports[proxy["name"]] = port
            proxies.append(dict(proxy, name=alias))
            listeners.append({"type": "mixed", "listen": "127.0.0.1", "port": port,
                              "name": f"check-{i}", "proxy": alias})
        config = {"proxies": proxies, "listeners": listeners, "rules": ["MATCH,REJECT"],
                  "mode": "rule", "log-level": "silent", "allow-lan": False, "ipv6": ipv6,
                  "tcp-concurrent": True, "unified-delay": True, "find-process-mode": "off"}
        path = folder / "check.yaml"
        path.write_text(json.dumps(config, ensure_ascii=False), encoding="utf8")
    proc = subprocess.Popen([str(executable), "-d", str(folder), "-f", str(path)],
                            stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
                            creationflags=WINDOW_FLAGS)
    try:
        waiting = list(ports.values())
        deadline = time.monotonic() + 12
        while True:
            remaining = deadline - time.monotonic()
            if proc.poll() is not None or remaining <= 0:
                raise RuntimeError("Mihomo 测试内核启动失败，请检查版本及节点格式")
            if not waiting:
                break
            try:
                with socket.create_connection(("127.0.0.1", waiting[-1]), timeout=min(0.15, remaining)):
                    waiting.pop()
            except OSError:
                time.sleep(min(0.1, remaining))
        yield ports
        if proc.poll() is not None:
            raise RuntimeError("测试内核提前退出，本次结果已丢弃")
    finally:
        if proc.poll() is None:
            try:
                proc.terminate()
                proc.wait(timeout=4)
            except (OSError, subprocess.TimeoutExpired):
                proc.kill()
                try:
                    proc.wait(timeout=4)
                except subprocess.TimeoutExpired:
                    raise RuntimeError("测试内核退出超时，本次结果已丢弃") from None


def entry_group(server):
    """Group literal ingress addresses locally. Hostnames never trigger a DNS lookup."""
    host = str(server).strip().casefold().rstrip(".")
    try:
        address = ipaddress.ip_address(host.strip("[]"))
    except ValueError:
        return host
    address = getattr(address, "ipv4_mapped", None) or address
    prefix = 24 if address.version == 4 else 48
    return ipaddress.ip_network((address, prefix), strict=False)


def candidates(columns, proxies, *, preferred=(), spread_entries=True):
    """Cover regions, favor tested routes and limit common points of failure."""
    region = {name: index for index, members in enumerate(columns) for name in members}
    left = list(dict.fromkeys(name for row in zip_longest(*columns) for name in row if name))
    preferred = set(preferred).intersection(region)
    families, entries = {}, {}
    for proxy in proxies:
        # Compare only in memory. Never include credentials or account hashes in the report.
        credentials = tuple(str(proxy.get(k) or "") for k in ("uuid", "password", "auth", "username"))
        identity = credentials if any(credentials) else proxy.get("server", proxy["name"])
        families[proxy["name"]] = (proxy["type"], identity)
        entries[proxy["name"]] = entry_group(proxy.get("server", proxy["name"]))
    family_count, region_count, entry_count = Counter(), Counter(), Counter()
    transports, protocols = set(), set()

    def rank(name):
        area, family = region[name], families[name]
        # A large returning cohort can share a protocol. Give other protocols
        # a first slot before filling the rest with previously tested routes.
        history = (family[0] in protocols, name not in preferred) if preferred else ()
        shared = family_count[family]
        load = entry_count[entries[name]] if spread_entries else 0
        # A second route on an account may cover an unused network. Favor
        # distinct accounts on ties and defer further repeats behind alternatives.
        repeats = max(0, shared - 1) if spread_entries and preferred and not load else shared
        return (region_count[area] > 0, repeats, *history, max(load, shared), shared, load,
                region_count[area], (area, family[0]) in transports)

    selected = []
    while left and len(selected) < MAX_ACTIVE:
        # min keeps the original local ranking when the priorities are tied.
        name = min(left, key=rank)
        left.remove(name)
        selected.append(name)
        area, family = region[name], families[name]
        family_count[family] += 1
        entry_count[entries[name]] += 1
        region_count[area] += 1
        transports.add((area, family[0]))
        protocols.add(family[0])
    return selected


def sample(doc, limit):
    """A short test should reach several regions even if the source is sorted by country."""
    if not limit or limit >= len(doc["proxies"]):
        return doc["proxies"]
    columns = list(regions(doc).values())
    shortlist = next((g["proxies"] for g in doc["proxy-groups"]
                      if g["name"] == AUTO and g.get("type") == "url-test"), ())
    picks = candidates(columns, doc["proxies"], preferred=shortlist)
    lookup = {p["name"]: p for p in doc["proxies"]}
    spread = (name for row in zip_longest(*columns) for name in row if name)
    order = dict.fromkeys([*picks, *spread, *lookup])
    return [lookup[name] for name in list(order)[:limit]]


def specialist_names(doc, *, backup=False):
    groups = {g["name"]: g["proxies"] for g in doc["proxy-groups"]}
    nodes = {p["name"] for p in doc["proxies"]}
    menu = groups.get(GEMINI, [])
    spares = groups.get(BACKUP, []) if BACKUP in menu else []
    if backup:
        return [name for name in dict.fromkeys(spares) if name in nodes]
    # Older profiles exposed verified specialists directly in the Gemini selector.
    entries = groups.get(SPECIAL, menu)
    return [name for name in dict.fromkeys(entries) if name in nodes and name not in spares]


def measure(doc, executable, workers, rounds, progress, limit=0):
    specialists = set(specialist_names(doc))
    specialists.update(specialist_names(doc, backup=True))
    pending = sample(doc, limit)
    checks = {}
    tls_context()
    with tempfile.TemporaryDirectory(prefix="clash-check-") as tmp, ThreadPoolExecutor(workers) as pool:
        for turn in range(rounds):
            if not pending:
                break
            for pos in range(0, len(pending), BATCH_SIZE):
                batch = pending[pos:pos + BATCH_SIZE]
                with kernel(batch, executable, Path(tmp), doc.get("ipv6", True)) as ports:
                    try:
                        jobs = {name: pool.submit(check_node, port, name in specialists)
                                for name, port in ports.items()}
                        results = {name: job.result() for name, job in jobs.items()}
                    except BaseException:
                        # Stop queued checks and drain active ones before their ports are released.
                        pool.shutdown(cancel_futures=True)
                        raise
                for name, row in results.items():
                    prior = checks.get(name, {})
                    if not row["reason"]:
                        row["ms"] = max(prior.get("ms", 0), row["ms"])
                        if name in specialists:
                            row["gemini"] = row["gemini"] and prior.get("gemini", True)
                            if prior.get("gemini_reason"):
                                row["gemini_reason"] = prior["gemini_reason"]
                    checks[name] = row
                progress(turn + 1, min(pos + len(batch), len(pending)), len(pending))
            pending = [p for p in pending if not checks[p["name"]]["reason"]]
    return checks


def regions(doc):
    groups = {g["name"]: g for g in doc["proxy-groups"]}
    result = {}
    for name in groups[MANUAL]["proxies"]:
        if name in SHORTLISTS or name == AUTO or name not in groups:
            continue
        if not re.fullmatch(r"[\u3400-\u9fff]{2,12}|[A-Z]{2}", name):
            continue
        group = groups.get(LOCAL + name, groups[name])
        result[name] = group["proxies"]
    return result


def public_proxy(proxy):
    """Copy one outbound without probe metadata or an unsupported HTTP UDP flag."""
    result = {k: copy.deepcopy(v) for k, v in proxy.items() if not str(k).startswith("_")}
    if result.get("type") == "http":
        result.pop("udp", None)
    return result


def build_output(doc, checks):
    """Rebuild selectors bottom-up. Refill cross-region slots from local survivors."""
    groups = {g["name"]: g for g in doc["proxy-groups"]}
    geo = regions(doc)
    surviving = {name for name, row in checks.items() if not row["reason"]}
    ordinary = {n for members in geo.values() for n in members}

    def ranked(members):
        return sorted((name for name in members if name in surviving and name in ordinary),
                      key=lambda n: checks[n]["ms"])

    visible, hidden, columns = [], [], []
    for name in groups[MANUAL]["proxies"]:
        if name not in geo and name not in SHORTLISTS:
            continue
        members = ranked(geo[name] if name in geo else groups[name]["proxies"])
        if not members:
            continue
        if name in geo:
            columns.append(members)
        helper = LOCAL + name
        visible.append({"name": name, "type": "select", "proxies": [helper, *members]})
        hidden.append({"name": helper, "type": "fallback", "proxies": members, "hidden": True,
                       "url": GOOGLE, "expected-status": "204", "timeout": 5000, "interval": 120,
                       "lazy": True, "max-failed-times": 2})
    if not columns:
        return None
    columns.sort(key=lambda members: checks[members[0]]["ms"])
    pool = candidates(columns, doc["proxies"])
    hidden.append({"name": AUTO, "type": "url-test", "proxies": pool, "hidden": True,
                   "url": GOOGLE, "expected-status": "204", "interval": 180, "lazy": False,
                   "tolerance": 150, "timeout": 6000, "max-failed-times": 2})
    menu = [AUTO, *(g["name"] for g in visible)]
    if "DIRECT" in groups[MANUAL]["proxies"]:
        menu.append("DIRECT")
    selectors = [{"name": MANUAL, "type": "select", "proxies": menu}]
    kept = {n for members in columns for n in members}
    if GEMINI in groups:
        verified = {n for n in surviving if checks[n].get("gemini") is True}
        api = [n for n in specialist_names(doc) if n in verified]
        spares = [n for n in specialist_names(doc, backup=True) if n in verified]
        choices = [MANUAL]
        if api:
            choices = [SPECIAL, *api, MANUAL]
            kept.update(api)
            hidden.append({"name": SPECIAL, "type": "url-test", "hidden": True,
                           "proxies": api + api[:1] if len(api) > 1 else api,
                           "url": GEMINI_URL, "expected-status": "200/204", "interval": 180,
                           "timeout": 6000, "tolerance": 30000, "lazy": True, "max-failed-times": 2})
        else:
            choices.extend(g["name"] for g in visible if g["name"] in ("美国优选", "网页优先")
                           and g["name"] in groups[GEMINI]["proxies"])
        if spares:
            # Keep manual-only access even if all primaries failed this network's checks.
            choices.insert(choices.index(MANUAL) if api else 1, BACKUP)
            kept.update(spares)
        selectors.append({"name": GEMINI, "type": "select", "proxies": choices})
        if spares:
            selectors.append({"name": BACKUP, "type": "select", "proxies": spares})
    validate_rules(doc["rules"], groups)
    result = {key: doc[key] for key in ("mixed-port", "ipv6", "x-routing-rules") if key in doc}
    result.update({"allow-lan": False, "mode": "rule", "log-level": "warning",
                   "profile": {"store-selected": True}, "unified-delay": True, "tcp-concurrent": True,
                   "proxies": [public_proxy(p) for p in doc["proxies"] if p["name"] in kept],
                   "proxy-groups": selectors + visible + hidden, "rules": doc["rules"]})
    return result


def report(doc, checks, output, label, rounds, digest):
    kept = {p["name"] for p in output["proxies"]} if output else set()
    counts = []
    for name, members in regions(doc).items():
        tested = [n for n in members if n in checks]
        if not tested:
            continue
        delays = [checks[n]["ms"] for n in tested if n in kept]
        counts.append({"region": name, "tested": len(tested), "passed": len(delays),
                       "best_ms": min(delays, default=None)})
    failed = Counter(row["reason"] or row.get("gemini_reason", "policy_excluded")
                     for name, row in checks.items() if name not in kept)
    return {
        "schema": "free-clash-local/v1", "label": label,
        "checked_at": dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds"),
        "source_sha256": digest, "source_count": len(doc["proxies"]),
        "input_count": len(checks), "passed_count": len(kept), "rounds": rounds,
        "gemini_passed": sum(n in kept and row.get("gemini") is True for n, row in checks.items()),
        "failures": dict(failed), "regions": counts,
    }


def write_results(files):
    """Stage beside the destinations, and restore prior files on a replacement failure."""
    pending = {}
    saved = {}

    def discard_backup(path):
        if path in saved:
            saved[path].unlink(missing_ok=True)

    with ExitStack() as cleanup:
        for path, data in files.items():
            path.parent.mkdir(parents=True, exist_ok=True)
            if path.exists() and not path.is_file():
                raise ValueError("输出位置须为文件")
            with tempfile.NamedTemporaryFile(dir=path.parent, delete=False) as stream:
                pending[path] = Path(stream.name)
                cleanup.callback(pending[path].unlink, missing_ok=True)
                stream.write(data)
            if path.exists():
                with tempfile.NamedTemporaryFile(dir=path.parent, suffix=".bak", delete=False) as stream:
                    saved[path] = Path(stream.name)
                    cleanup.callback(discard_backup, path)
                shutil.copyfile(path, saved[path])
        try:
            for path, temporary in pending.items():
                os.replace(temporary, path)
        except BaseException:
            # A signal can arrive after replace succeeded but before Python resumes.
            failures = []
            for path, temporary in reversed(pending.items()):
                if temporary.exists():
                    continue
                try:
                    if path in saved:
                        os.replace(saved[path], path)
                    else:
                        path.unlink(missing_ok=True)
                except OSError:
                    if path in saved:
                        backup = saved.pop(path)
                        failures.append(f"{path.name} 的旧版保存在同目录的 {backup.name}")
                    else:
                        failures.append(f"未能删除新文件 {path.name}")
            if failures:
                raise RuntimeError("输出回滚未完成。" + "。".join(failures)) from None
            raise


def progress(turn, checked, count):
    print(f"第 {turn} 轮 · 已检查 {checked}/{count}", file=sys.stderr, flush=True)


def encode(value):
    return (json.dumps(value, ensure_ascii=False, indent=2, allow_nan=False) + "\n").encode()


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", default=DEFAULT_SOURCE, help="本地文件或本项目 HTTPS 订阅")
    parser.add_argument("--binary", help="Mihomo 或 verge-mihomo.exe 路径")
    default_dir = Path(sys.executable).parent if PORTABLE and INTERACTIVE else Path.cwd()
    parser.add_argument("--output", type=Path, default=default_dir / "clash-local.yaml")
    parser.add_argument("--report", type=Path, help="本地报告，默认与配置保存在一起")
    parser.add_argument("--label", default="当前网络", help="报告中的网络代号，如「网络 A」")
    parser.add_argument("--max-nodes", type=int, default=0, help="限制本轮检查数量，默认检查全部")
    parser.add_argument("--workers", type=int, default=6, help="并行检查数，默认 6")
    parser.add_argument("--rounds", type=int, choices=(1, 2), default=2, help="默认复核首轮通过的线路")
    args = parser.parse_args(["--source", sys.argv[1]] if argv is None and YAML_DROP else argv)
    if args.max_nodes < 0 or not 1 <= args.workers <= 16:
        parser.error("检查数应为非负数，并行数应为 1 到 16")
    label = args.label.strip()
    if INTERACTIVE and argv is None:
        label = input("请输入网络简称，例如网络 A。直接回车可跳过。\n").strip() or label
    if not 1 <= len(label) <= 40 or not label.isprintable():
        parser.error("请使用 1 到 40 个字符的网络标签")
    dest = args.output.resolve()
    receipt = (args.report or dest.with_suffix(".local-report.json")).resolve()
    if dest == receipt:
        parser.error("输出配置和报告应分别保存")
    executable = binary_path(args.binary)
    if executable in (dest, receipt):
        parser.error("输出位置与 Mihomo 内核冲突")
    try:
        data = read_subscription(args.source)
    except (OSError, http.client.HTTPException):
        if not INTERACTIVE or args.source != DEFAULT_SOURCE:
            raise
        path = input("订阅下载失败。可将已下载的 auto.yaml 拖入窗口，按回车继续。\n")
        args.source = path.strip().strip('"')
        data = read_source(args.source)
    if "://" not in args.source and Path(args.source).resolve() in (dest, receipt):
        parser.error("请将源文件、输出配置和报告分别保存")
    doc = load_config(data)
    print(f"已读取 {len(doc['proxies'])} 条线路，开始检查 Google 204 和首页。", file=sys.stderr)
    checks = measure(doc, executable, args.workers, args.rounds, progress, args.max_nodes)
    output = build_output(doc, checks)
    digest = hashlib.sha256(data).hexdigest()
    summary = report(doc, checks, output, label, args.rounds, digest)
    files = {receipt: encode(summary)}
    if output:
        files[dest] = encode(output)
    write_results(files)
    print(f"本轮保留 {summary['passed_count']}/{summary['input_count']} 条。报告文件 {receipt.name}")
    if not output:
        print("本轮没有可用的普通线路。已保留原配置。", file=sys.stderr)
        return 2
    print(f"在 Clash Verge 中导入本地配置 {dest.name}")
    return 0


if __name__ == "__main__":
    for stream in (sys.stdout, sys.stderr):
        if stream is not None and not stream.isatty():
            stream.reconfigure(encoding="utf-8", errors="replace")
    try:
        code = main()
    except (OSError, ValueError, RuntimeError, http.client.HTTPException) as exc:
        message = str(exc) if isinstance(exc, (ValueError, RuntimeError)) else type(exc).__name__
        print("检测未完成，请检查订阅和内核。" + message, file=sys.stderr)
        code = 1
    except (EOFError, KeyboardInterrupt):
        print("已取消检测。", file=sys.stderr)
        code = 130
    if INTERACTIVE and code != 130:
        input("按回车退出。")
    raise SystemExit(code)
