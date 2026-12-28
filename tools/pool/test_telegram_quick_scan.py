import base64
import datetime as dt
from io import StringIO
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
    def test_packed_bom_and_ssr_match_their_yaml_identities(self):
        payload = b"ssr.example:443:origin:aes-256-cfb:plain:" + encode(b"demo")
        uri = b"ssr://" + encode(payload + b"/?remarks=" + encode(b"@demo_config"))
        links = b"vless://id@one.example:443\n" + uri
        yaml = (b"proxies:\n- {type: vless, server: one.example, port: 443, uuid: id}\n"
                b"- {type: ssr, server: ssr.example, port: 443, password: demo, name: '@demo_config'}")
        self.assertEqual(scan.endpoints(links), scan.endpoints(yaml))
        self.assertEqual(scan.endpoints(encode(b"\xef\xbb\xbf" + links)), scan.endpoints(yaml))
        self.assertFalse(scan.endpoints(b"ssr://" + encode(b"bad")))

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
        zero_port = encode(json.dumps({"add": "vm.example", "port": 0, "id": "sample"}).encode())
        self.assertFalse(scan.endpoints(b"vmess://" + zero_port))

    def test_only_standalone_public_share_lines_and_explicit_root_proxies(self):
        plain = (b"trojan://demo@one.example:443#First label\r\n"
                 b"trojan://demo@two.example:443#Name vless://demo@another.example:443\n"
                 b"trojan://demo@three.example:443?path=/with space#Name\n"
                 b"trojan://demo@four.example:443#Bad\tlabel\n")
        for data in (plain, encode(plain)):
            self.assertEqual(list(scan.endpoints(data).values()), ["First label"])
        yaml = b'"proxies":\n- {type: ss, server: one.example, port: 443}\n'
        self.assertEqual(len(scan.endpoints(yaml)), 1)
        self.assertEqual(len(scan.endpoints(b"  proxies: [{type: ss, server: one.example, port: 443}]")), 1)
        self.assertFalse(scan.endpoints(encode(yaml)))
        self.assertFalse(scan.endpoints(b'{"profile":{"proxies":[]}}'))
        self.assertFalse(scan.endpoints(b"  trojan://demo@one.example:443"))
        self.assertFalse(scan.endpoints(b"trojan://demo@one.example:443#name\t"))

    def test_quick_scan_and_daily_accept_only_decimal_ports(self):
        def doc(port):
            return json.dumps({'proxies': [dict(type='ss', server='edge.example', port=port)]}).encode()

        self.assertEqual(scan.endpoints(doc('443')), scan.endpoints(doc(443)))
        self.assertEqual(len(scan.endpoints(doc(65535))), 1)
        for value in ('8_0', '+443', ' 443', '443 ', '000443', '４４３', True, 443.0, 0, 65536):
            with self.subTest(value=value):
                self.assertFalse(scan.endpoints(doc(value)))

    def test_catalog_skips_local_plugin_dependencies_with_both_path_separators(self):
        for name in (r'..\fixture', '../fixture', r'X:\fixture', 'X:/fixture'):
            row = dict(type='ss', server='edge.example', port=443, plugin='obfs')
            row['plugin-opts'] = {'config': name}
            body = json.dumps({'proxies': [row]}).encode()
            self.assertFalse(scan.endpoints(body, scan.SHARE_TYPES))

    def test_default_catalog_filter_is_narrower_than_telegram_documents(self):
        url = "https://raw.githubusercontent.com/test/feed/main/sub"
        body = (b"proxies:\n- {type: http, server: one.example, port: 443}\n"
                b"- {type: ss, server: two.example, port: 443}\n"
                b"- {type: ss, server: shortname, port: 443}\n"
                b"- {type: ss, server: three.example, port: 443, dialer-proxy: local}\n"
                b"- {type: unknown, server: four.example, port: 443}\n")
        raw = FetchResult("raw", url, 200, 1, body)
        fixed = preview("fixed", b"", body)
        entries = [dict(label="raw", url=url), *scan.channel_entries(["fixed"])]
        with patch.object(scan, "fetch_many", return_value=[raw, fixed]):
            report = scan.scan(entries, set())
        self.assertEqual(report["all_unique_endpoints"], 4)
        self.assertEqual(report["new_vs_baseline"], 3)

    def test_shared_documents_are_parsed_once_and_keep_first_public_credit(self):
        direct = b"\n".join(f"vless://id@node{i}.example:443#@next_config".encode() for i in range(3))
        shared = b"\n".join(f"vless://id@node{i}.example:443".encode() for i in range(3))
        results = [preview("first", direct, shared), preview("second", b"", shared)]
        with patch.object(scan, "fetch_many", side_effect=[results, []]) as fetch, \
                patch.object(scan, "endpoints", wraps=scan.endpoints) as parse:
            report = scan.scan(scan.channel_entries(["first", "second"]), set(), discover=True)
        self.assertEqual(sum(call.args[0] == shared for call in parse.call_args_list), 1)
        self.assertEqual(fetch.call_args.args[0], scan.channel_entries(["next_config"]))
        self.assertEqual([row["parsed_unique"] for row in report["channels"]], [3, 3])
        self.assertEqual(report["all_unique_endpoints"], 3)

    def test_catalog_protocol_limit_is_applied_before_discovery(self):
        url = "https://raw.githubusercontent.com/test/feed/main/sub"
        raw = FetchResult("raw", url, 200, 1,
                          b"vless://demo@one.example:443\nhy2://demo@two.example:443")
        fixed = preview("fixed", b"vless://demo@one.example:443\nhy2://demo@two.example:443")
        entries = [dict(label="raw", url=url, types=["hysteria2"])]
        with patch.object(scan, "fetch_many", return_value=[raw, fixed]):
            report = scan.scan(entries, set())
        self.assertEqual(report["catalog_feeds_read"], 1)
        self.assertEqual(report["all_unique_endpoints"], 2)
        self.assertEqual(report["new_vs_baseline"], 1)

    def test_discovery_counts_only_unseen_endpoints_once(self):
        base = b'{"proxies":[{"type":"vless","server":"edge.example","port":443,"uuid":"id"}]}'
        linked = b"proxies:\n- {type: trojan, server: node.example, port: 443, password: sample}\n"
        fixed = preview("fixed", b"vless://id@EDGE.example:443#renamed", linked)
        catalog = FetchResult("raw", "https://raw.githubusercontent.com/test/feed/main/sub", 200, 1,
                              b"\n".join(f"vless://id@node{i}.example:443#@next_config".encode()
                                         for i in range(3)))
        other = preview("next_config", b"vless://id@node0.example:443\ntrojan://sample@new.example:443", linked)
        with patch.object(scan, "fetch_many", side_effect=[[fixed, catalog], [other]]) as fetch, \
                patch.object(scan, "endpoints", wraps=scan.endpoints) as parse:
            report = scan.scan([], scan.endpoints(base), discover=True)
        self.assertEqual(sum(call.args[0] == linked for call in parse.call_args_list), 1)
        self.assertEqual(fetch.call_args.args[0][0]["url"], "https://t.me/s/next_config")
        self.assertEqual(report["all_unique_endpoints"], 4)
        self.assertEqual(report["new_vs_baseline"], 2)
        self.assertEqual(report["discovery_additions"], {"next_config": 1})
        self.assertEqual(report["new_from_discovery_only"], 1)
        self.assertNotIn("sample", json.dumps(report))
        self.assertNotIn(".example", json.dumps(report))

    def test_unsuccessful_or_incomplete_refresh_preserves_old_summary(self):
        valid = b"vless://demo@one.example:443#fixture"
        for body, failed, status in ((b"ss://broken", False, 1), (valid, True, 0), (valid, False, 0)):
            with self.subTest(failed=failed, status=status):
                result = preview("fixed", body)
                if failed:
                    result = FetchResult("fixed", result.url, 200, 1, body, documents_failed=True)
                with patch.object(scan, "load_sources", return_value=[]), \
                        patch.object(scan, "fetch_many", return_value=[result]), \
                        patch.object(Path, "read_bytes", return_value=b"proxies: []"), \
                        patch.object(scan, "save_summary") as save, patch("builtins.print") as output:
                    self.assertEqual(scan.main(["fixed", "--fresh"]), status)
                self.assertEqual(save.call_count, int(status == 0 and not failed))
                self.assertNotIn("one.example", output.call_args.args[0])
                self.assertNotIn("demo", output.call_args.args[0])

    def test_invalid_baseline_does_not_turn_every_candidate_into_a_new_endpoint(self):
        fixed = preview("fixed", b"vless://demo@one.example:443")
        with patch.object(scan, "load_sources", return_value=[]), \
                patch.object(scan, "fetch_many", return_value=[fixed]) as fetch, \
                patch.object(Path, "read_bytes", return_value=b"proxies: [private-marker"), \
                patch.object(scan, "save_summary") as save, patch("sys.stderr", new_callable=StringIO) as stderr, \
                patch("sys.stdout", new_callable=StringIO), self.assertRaises(SystemExit) as exit_status:
            scan.main(["fixed", "--fresh"])
        self.assertEqual(exit_status.exception.code, 2)
        self.assertIn("clash.yaml", stderr.getvalue())
        self.assertNotIn("private-marker", stderr.getvalue())
        fetch.assert_not_called()
        save.assert_not_called()

    def test_existing_baseline_formats_match_the_same_channel(self):
        uri = b"vless://demo@one.example:443"
        yaml = b"proxies: [{type: vless, server: one.example, port: 443, uuid: demo}]"
        with patch.object(scan, "load_sources", return_value=[]), \
                patch.object(scan, "fetch_many", return_value=[preview("fixed", uri)]), \
                patch.object(scan, "save_summary"), patch("builtins.print") as output:
            for baseline in (yaml, uri, encode(uri)):
                with self.subTest(baseline=baseline), patch.object(Path, "read_bytes", return_value=baseline):
                    self.assertEqual(scan.main(["fixed", "--fresh"]), 0)
                    self.assertEqual(json.loads(output.call_args.args[0])["new_vs_baseline"], 0)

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
            scan.save_summary(path, key, dict(summary, all_unique_endpoints=0))
            self.assertIsNone(scan.cached_summary(path, key, now))
            path.write_text("invalid JSON", encoding="utf8")
            self.assertIsNone(scan.cached_summary(path, key, now))
