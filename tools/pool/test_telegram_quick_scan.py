import base64
import datetime as dt
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

from fetch_sources import FetchResult
import telegram_quick_scan as scan


def encode(data):
    return base64.urlsafe_b64encode(data).rstrip(b"=")


def preview(channel, body, *documents):
    return FetchResult(channel, "https://t.me/s/" + channel, 200, 1, body, documents=documents)


class QuickScan(unittest.TestCase):
    def test_supported_links_and_packed_feeds_share_endpoint_identity(self):
        vmess = encode(json.dumps({"add": "vm.example", "port": "443",
                                   "id": "sample", "ps": "@config_test"}).encode())
        ss = encode(b"demo:sample")
        links = b"\n".join((
            b"ss://" + ss + b"@one.example:8388",
            b"ss://" + encode(b"demo:sample@one.example:8388"),
            b"vmess://" + vmess,
            b"vless://sample@vless.example:443?security=tls",
            b"trojan://sample@tr.example:443",
            b"tuic://user:sample@tu.example:443",
            b"hy2://sample@hy.example:443",
            b"hysteria2://sample@hy.example:443#different-label",
        ))
        decoded = scan.endpoints(links)
        self.assertEqual(len(decoded), 6)
        self.assertEqual(scan.endpoints(encode(links)), decoded)
        self.assertIn("@config_test", decoded.values())
        self.assertFalse(scan.endpoints(b"vmess://bad\nss://broken\nvless://bad@localhost:0"))

    def test_discovery_counts_only_unseen_endpoints_once(self):
        base = b'{"proxies":[{"type":"vless","server":"edge.example","port":443,"uuid":"id"}]}'
        linked = b"proxies:\n- {type: trojan, server: node.example, port: 443, password: sample}\n"
        fixed = preview("fixed", b"vless://id@EDGE.example:443#renamed", linked)
        catalog = FetchResult("raw", "https://raw.githubusercontent.com/test/feed/main/sub", 200, 1,
                              b"\n".join(f"vless://id@node{i}.example:443#@next_config".encode()
                                         for i in range(3)))
        other = preview("next_config", b"vless://id@node0.example:443\ntrojan://sample@new.example:443", linked)
        with patch.object(scan, "fetch_many", side_effect=[[fixed, catalog], [other]]) as fetch:
            report = scan.scan([], scan.endpoints(base), discover=True)
        self.assertEqual(fetch.call_args.args[0][0]["url"], "https://t.me/s/next_config")
        self.assertEqual(report["all_unique_endpoints"], 4)
        self.assertEqual(report["new_vs_baseline"], 2)
        self.assertEqual(report["discovery_additions"], {"next_config": 1})
        self.assertEqual(report["new_from_discovery_only"], 1)
        self.assertNotIn("sample", json.dumps(report))
        self.assertNotIn(".example", json.dumps(report))

    def test_cache_expires_and_respects_the_selected_catalog_and_baseline(self):
        now = dt.datetime.now(dt.timezone.utc)
        summary = {"as_of": now.isoformat(), "all_unique_endpoints": 7}
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "summary.json"
            key = ["generation", ["first"], False]
            scan.save_summary(path, key, summary)
            self.assertEqual(scan.cached_summary(path, key, now), summary)
            for changed in (["other", ["first"], False], ["generation", ["second"], False]):
                self.assertIsNone(scan.cached_summary(path, changed, now))
            for seconds in (-1, scan.CACHE_SECONDS):
                self.assertIsNone(scan.cached_summary(path, key, now + dt.timedelta(seconds=seconds)))
            path.write_text("invalid JSON", encoding="utf8")
            self.assertIsNone(scan.cached_summary(path, key, now))
