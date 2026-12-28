"""Count recent Telegram candidates against the repository's published Clash pool."""
import argparse
import base64
import datetime as dt
import hashlib
import json
import os
from pathlib import Path
import re
import tempfile
import time
from urllib.parse import unquote, urlsplit

try:
    import yaml
except ModuleNotFoundError:
    raise SystemExit("Install PyYAML with python -m pip install PyYAML") from None

from feed_policy import normalize_feed_host, public_channel, unique_sources
from fetch_sources import fetch_many, load_sources
from telegram_feeds import CHANNEL, SCHEMES, discovery_page


ROOT = Path(__file__).resolve().parents[2]
CACHE_SECONDS = 180
MAX_CHANNELS = 32


def decode_text(text):
    text = text.strip().rstrip("=")
    return base64.b64decode(text + "=" * (-len(text) % 4), altchars=b"-_", validate=True).decode()


def share_row(uri):
    """Read only the fields needed for deduplication and public channel credits."""
    kind, _, body = uri.partition("://")
    if kind == "vmess":
        row = json.loads(decode_text(body))
        if not isinstance(row, dict) or not row.get("id"):
            return None
        return dict(type=kind, server=row.get("add"), port=row.get("port") or 443,
                    uuid=row["id"], name=row.get("ps", ""))
    if kind == "ss":
        address, _, label = body.partition("#")
        address = address.partition("?")[0].rstrip("/")
        if "@" not in address:
            address = decode_text(address)
        credentials, _, host = address.rpartition("@")
        if ":" not in credentials:
            credentials = decode_text(credentials)
        _, separator, password = credentials.partition(":")
        if not separator or not password:
            return None
        parsed = urlsplit("//" + host)
        return dict(type=kind, server=parsed.hostname, port=8388 if parsed.port is None else parsed.port,
                    password=password, name=unquote(label))
    if kind not in ("vless", "trojan", "hy2", "hysteria2", "tuic"):
        return None
    parsed = urlsplit(uri)
    if not parsed.username:
        return None
    row = dict(type="hysteria2" if kind == "hy2" else kind, server=parsed.hostname,
               port=443 if parsed.port is None else parsed.port, name=unquote(parsed.fragment))
    if kind in ("vless", "tuic"):
        row["uuid"] = parsed.username
        if kind == "tuic":
            row["password"] = unquote(parsed.password or "")
    else:
        row["password"] = unquote(parsed.username)
    return row


def rows(data):
    text = data.decode("utf-8-sig", "replace").strip()
    if text.startswith("{") or re.search(r'''(?m)^(?:proxies|"proxies"|'proxies')\s*:''', text):
        try:
            doc = yaml.load(text, Loader=getattr(yaml, "CSafeLoader", yaml.SafeLoader))
        except (yaml.YAMLError, ValueError, RecursionError):
            return
        if isinstance(doc, dict) and isinstance(doc.get("proxies"), list):
            yield from doc["proxies"]
        return
    if "://" not in text:
        try:
            text = decode_text("".join(text.split()))
        except ValueError:
            return
    for line in text.split("\n"):
        uri = line.removesuffix("\r")
        if len(uri) > 16384 or not uri.startswith(SCHEMES):
            continue
        target, _, label = uri.partition("#")
        if re.search(r"\s", target) or "://" in label or re.search(r"[\x00-\x1f\x7f-\x9f]", uri):
            continue
        try:
            yield share_row(uri)
        except (ValueError, RecursionError):
            continue


def endpoints(data, kinds=None):
    """Map canonical endpoint identities to display labels in memory."""
    found = {}
    for row in rows(data):
        if not isinstance(row, dict) or not isinstance(row.get("type"), str) or not row["type"]:
            continue
        if kinds is not None and row["type"] not in kinds:
            continue
        if type(row.get("port")) not in (str, int):
            continue
        host = normalize_feed_host(row.get("server"))
        try:
            port = int(row.get("port"))
        except (TypeError, ValueError, OverflowError):
            continue
        if not host or not 1 <= port <= 65535:
            continue
        fields = [row.get(k, "") for k in ("uuid", "password", "auth", "username")]
        if not all(isinstance(value, (str, int)) for value in fields):
            continue
        key = (row["type"], host, port, *(str(value) for value in fields))
        label = row.get("name")
        found.setdefault(key, label if isinstance(label, str) else "")
    return found


def scan(entries, baseline, discover=False, page=1):
    entries = unique_sources(entries)
    kinds_by_url = {entry["url"]: frozenset(entry["types"]) for entry in entries if "types" in entry}
    known = set(baseline)
    credited = set()
    labels = {}
    report = {"channels": [], "discovery_additions": {}, "catalog_feeds_read": 0,
              "catalog_feeds_failed": 0}

    def collect(results, discovered=False):
        for result in results:
            channel = public_channel(result.url)
            direct = endpoints(result.body, kinds_by_url.get(result.url))
            found = dict(direct)
            for body in result.documents:
                found.update(endpoints(body))
            if not channel:
                field = "catalog_feeds_read" if found else "catalog_feeds_failed"
                report[field] += 1
                known.update(found)
                labels.update(found)
                continue
            if discovered:
                gain = len(found.keys() - known - credited)
                if gain:
                    report["discovery_additions"][channel] = gain
            labels.update(found)
            credited.update(found)
            report["channels"].append({
                "name": channel, "discovered": discovered, "direct_unique": len(direct),
                "documents": len(result.documents), "parsed_unique": len(found),
                "error": result.error or "",
            })

    collect(fetch_many(entries))
    if discover:
        channels = [item["name"] for item in report["channels"]]
        names, count = discovery_page(labels.values(), channels, MAX_CHANNELS - len(channels), page=page)
        report.update(discovery_pages=count, discovery_page=page if count else 0)
        if names:
            collect(fetch_many(channel_entries(names)), discovered=True)
    report["all_unique_endpoints"] = len(credited)
    report["new_vs_baseline"] = len(credited - known)
    report["new_from_discovery_only"] = sum(report["discovery_additions"].values())
    return report


def channel_entries(names):
    return unique_sources({"label": "Telegram/" + n, "url": "https://t.me/s/" + n} for n in names)


def cached_summary(path, key, now):
    try:
        record = json.loads(path.read_text(encoding="utf8"))
        age = now - dt.datetime.fromisoformat(record["summary"]["as_of"])
        if record["key"] == key and 0 <= age.total_seconds() < CACHE_SECONDS:
            return record["summary"]
    except (OSError, ValueError, TypeError, KeyError):
        pass
    return None


def save_summary(path, key, summary):
    path.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile(dir=path.parent, delete=False) as handle:
        temporary = Path(handle.name)
    try:
        temporary.write_text(json.dumps({"key": key, "summary": summary}), encoding="utf8")
        os.replace(temporary, path)
    finally:
        temporary.unlink(missing_ok=True)


def main(argv=None):
    start = time.monotonic()
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("channels", nargs="*", help="public channel names, defaults to the catalog")
    parser.add_argument("--discover", action="store_true", help="also look for repeated public channel credits")
    parser.add_argument("--page", type=int, help="discovery page, starting at 1")
    parser.add_argument("--fresh", action="store_true", help="bypass the three-minute counts cache")
    args = parser.parse_args(argv)
    if args.page is not None and (not args.discover or args.page < 1):
        parser.error("--page requires --discover and a positive page number")
    if any(not CHANNEL.fullmatch(name) for name in args.channels):
        parser.error("provide public channel names without URLs or @ prefixes")
    catalog = load_sources()
    entries = channel_entries(args.channels) if args.channels else [
        source for source in catalog if public_channel(source["url"])]
    if len(entries) > MAX_CHANNELS or (args.discover and len(entries) >= MAX_CHANNELS):
        parser.error("allow up to 32 channels, including discovery results")
    if args.discover:
        entries.extend(source for source in catalog if not public_channel(source["url"]))
    baseline = (ROOT / "clash.yaml").read_bytes()
    key = [hashlib.sha256(baseline).hexdigest(), entries, args.discover, args.page]
    cache = Path.home() / ".cache" / "free-clash-nodes" / "telegram-summary.json"
    now = dt.datetime.now(dt.timezone.utc)
    summary = None if args.fresh else cached_summary(cache, key, now)
    cached = summary is not None
    if not cached:
        try:
            summary = scan(entries, endpoints(baseline), args.discover, args.page or 1)
        except ValueError as exc:
            parser.error(str(exc))
        summary["as_of"] = now.isoformat(timespec="seconds")
        if not summary["catalog_feeds_failed"] and all(not row["error"] for row in summary["channels"]):
            try:
                save_summary(cache, key, summary)
            except OSError:
                pass
    print(json.dumps(dict(summary, cached=cached, elapsed_s=round(time.monotonic() - start, 2))))
    return 0 if any(row["parsed_unique"] for row in summary["channels"]) else 1


if __name__ == "__main__":
    raise SystemExit(main())
