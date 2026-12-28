"""Offline policy helpers for public proxy-feed intake."""

from collections.abc import Mapping
import ipaddress
import json
from pathlib import Path
import re
from urllib.parse import unquote, urlsplit


_LOCAL_SUFFIXES = (".localhost", ".local", ".lan", ".internal")
_TRANSIENT_STATUSES = frozenset((408, 425, 500, 502, 503, 504))
_NO_RETRY_STATUSES = frozenset((401, 403, 404, 429))
SHARE_TYPES = frozenset({'ss', 'ssr', 'vmess', 'vless', 'trojan', 'hysteria',
                         'hysteria2', 'tuic', 'anytls'})
REMOTE_TYPES = SHARE_TYPES | {'http', 'socks5', 'wireguard', 'snell', 'mieru', 'ssh'}
_LOCAL_FIELDS = frozenset({'interface-name', 'routing-mark', 'dialer-proxy', 'certificate',
                           'private-key', 'client-cert', 'client-key', 'ca', 'ca-str',
                           'plugin-path', 'users', 'listeners', 'tunnels'})


def normalize_feed_host(host):
    """Return a canonical public IP literal or syntactically valid hostname.

    Brackets around a bare IPv6 literal are accepted and removed. This helper
    deliberately does not resolve DNS names or claim that a host is reachable.
    """
    if not isinstance(host, str) or not host or len(host) > 254:
        return None
    if any(character.isspace() for character in host):
        return None
    if any(character in host for character in "/?#@=\\"):
        return None

    try:
        if host.startswith("[") or host.endswith("]"):
            if not (host.startswith("[") and host.endswith("]")):
                return None
            literal = host[1:-1]
            if "%" in literal:
                return None
            address = ipaddress.IPv6Address(literal)
            public_address = address.ipv4_mapped or address
            if not public_address.is_global or public_address.is_multicast:
                return None
            return str(address)

        if ":" in host:
            if "%" in host:
                return None
            address = ipaddress.IPv6Address(host)
            public_address = address.ipv4_mapped or address
            if not public_address.is_global or public_address.is_multicast:
                return None
            return str(address)

        name = host.encode("idna").decode("ascii").lower().removesuffix(".")
        if re.fullmatch(r"[0-9.]+", name):
            address = ipaddress.IPv4Address(name)
            return str(address) if address.is_global and not address.is_multicast else None

        if re.fullmatch(r"(?:0x[a-f0-9]+|[0-9]+)(?:[.](?:0x[a-f0-9]+|[0-9]+))*", name):
            return None
        if (not name or len(name) > 253 or name in ("localhost", "localhost.localdomain")
                or name.endswith(_LOCAL_SUFFIXES)):
            return None
        labels = name.split(".")
        if not all(re.fullmatch(r"[a-z0-9_][a-z0-9_-]{0,62}", label)
                   and not label.endswith("-") for label in labels):
            return None
        return name
    except (UnicodeError, ValueError):
        return None


def normalize_feed_row(proxy):
    """Copy a mapping and canonicalize its server host, or return None."""
    if not isinstance(proxy, Mapping):
        return None
    host = normalize_feed_host(proxy.get("server"))
    if host is None:
        return None
    normalized = dict(proxy)
    normalized["server"] = host
    return normalized


def public_share_row(row, host, kinds):
    """Apply the daily public GitHub policy before crediting catalog endpoints."""
    if row["type"] not in kinds or ("." not in host and ":" not in host):
        return False
    if not _LOCAL_FIELDS.isdisjoint(row):
        return False
    if row.get("plugin") not in (None, "", "v2ray-plugin", "obfs", "obfs-local", "shadow-tls"):
        return False
    return not re.search(r"(?i)file://|[A-Z]:[\\/]|[.][.][\\/]|/(?:etc|proc|users)/", str(row.get("plugin-opts", "")))


def _is_public_raw_url(url):
    if not isinstance(url, str) or len(url) > 2048 or re.search(r"[^!-~]", url):
        return False
    try:
        parts = urlsplit(url)
        if (parts.scheme != "https" or parts.hostname != "raw.githubusercontent.com"
                or parts.username is not None or parts.password is not None
                or parts.query or parts.fragment or parts.port not in (None, 443)):
            return False
    except ValueError:
        return False

    segments = unquote(parts.path).split("/")[1:]
    return (len(segments) >= 4 and all(segment not in ("", ".", "..")
                                       for segment in segments))


def public_channel(url):
    match = re.fullmatch(r'https://t[.]me/s/([A-Za-z][A-Za-z0-9_]{3,31})', url) if isinstance(url, str) else None
    return match.group(1) if match else None


def unique_sources(sources):
    """Only fetch public raw repositories or channel previews."""
    result = []
    seen = set()
    for source in sources:
        if not isinstance(source, Mapping):
            raise ValueError("each source must be an object")
        label, url = source.get("label"), source.get("url")
        if not isinstance(label, str) or not label or len(label) > 120:
            raise ValueError("source label is invalid")
        channel = public_channel(url)
        if not _is_public_raw_url(url) and not channel:
            raise ValueError("source URL must be a public GitHub raw file or Telegram preview")
        entry = {"label": label, "url": url}
        if "types" in source:
            kinds = source["types"]
            if channel or not isinstance(kinds, list) or not kinds or not all(
                    isinstance(kind, str) and kind in SHARE_TYPES for kind in kinds):
                raise ValueError("source types must be supported public share protocols")
            entry["types"] = list(dict.fromkeys(kinds))
        key = url.casefold() if channel else url
        if key not in seen:
            result.append(entry)
            seen.add(key)
    return result


def load_feed_catalog(path=None):
    """Load and validate the checked-in source catalog."""
    catalog_path = Path(path) if path is not None else Path(__file__).with_name("feed_sources.json")
    document = json.loads(catalog_path.read_text(encoding="utf-8"))
    if not isinstance(document, Mapping) or not isinstance(document.get("sources"), list):
        raise ValueError("feed catalog must contain a sources list")
    return unique_sources(document["sources"])


def should_retry_status(status, attempt=1, max_attempts=2):
    """Allow one retry for a transient response, never for permanent failures."""
    if (type(attempt) is not int or type(max_attempts) is not int
            or attempt < 1 or max_attempts < 1 or attempt >= max_attempts):
        return False
    if status is None or status == 0:
        return True
    if type(status) is not int or status in _NO_RETRY_STATUSES:
        return False
    return status in _TRANSIENT_STATUSES
