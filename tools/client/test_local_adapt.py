"""Offline checks for the local profile generator and its privacy boundary."""
from contextlib import contextmanager, redirect_stdout
import io
import json
import os
from pathlib import Path
import tempfile
import unittest
from unittest.mock import call, patch, MagicMock
from urllib.error import HTTPError

import local_adapt as app


def group(name, members, kind="select"):
    return {"name": name, "type": kind, "proxies": members}


def fixture():
    nodes = ["first", "second", "third", "outside", "special"]
    return {
        "proxies": [dict(name=n, type="http", server=n + ".example", port=443) for n in nodes],
        "proxy-groups": [
            group(app.MANUAL, [app.AUTO, "日本", "美国", "台湾", "亚洲优选", "DIRECT"]),
            group(app.AUTO, ["first", "second"], "url-test"),
            group("日本", [app.LOCAL + "日本", "first", "third"]),
            group(app.LOCAL + "日本", ["first", "third"], "fallback"),
            group("美国", ["second"]), group("台湾", ["outside"]),
            group("亚洲优选", ["first", "third"]),
            group(app.GEMINI, [app.SPECIAL, "special", app.MANUAL]),
            group(app.SPECIAL, ["special"], "url-test"),
        ],
        "rules": ["DOMAIN-SUFFIX,gemini.google.com," + app.GEMINI, "MATCH," + app.MANUAL],
        "external-controller": "0.0.0.0:1234", "tun": {"enable": True},
    }


def passed(ms, **extra):
    return dict(reason="", ms=ms, **extra)


def http_response(body, missing=0):
    sock = MagicMock()
    headers = f"HTTP/1.1 200 OK\r\nContent-Length: {len(body) + missing}\r\n\r\n"
    sock.makefile.return_value = io.BytesIO(headers.encode() + body)
    response = app.http.client.HTTPResponse(sock)
    response.begin()
    return response


class LocalProfile(unittest.TestCase):
    def manual_spares(self):
        doc = fixture()
        doc['proxies'].append(dict(name='reserve', type='http',server='reserve.example',port=443))
        entry = next(g for g in doc['proxy-groups'] if g['name']==app.GEMINI)
        entry['proxies'].insert(-1, '🛟 Gemini 备用')
        doc['proxy-groups'].append(group('🛟 Gemini 备用',['reserve','third','reserve']))
        return doc

    def test_health_checked_backups_stay_available_when_all_primaries_fail(self):
        doc = self.manual_spares()
        checks = {'first':passed(100),'third':passed(80,gemini=False),
                  'special':passed(90,gemini=False), 'reserve':passed(120,gemini=True)}
        for primary in (False,True):
            with self.subTest(primary=primary):
                checks['special']['gemini']=primary
                result=app.build_output(doc,checks)
                groups={g['name']:g['proxies'] for g in result['proxy-groups']}
                self.assertIn('🛟 Gemini 备用',groups[app.GEMINI])
                self.assertEqual(groups['🛟 Gemini 备用'],['reserve'])
                self.assertEqual(groups[app.GEMINI][0],app.SPECIAL if primary else app.MANUAL)
                self.assertNotIn('reserve',groups.get(app.SPECIAL,[]))
                self.assertNotIn('reserve',groups[app.AUTO])
                self.assertIn('third',groups['日本'])
                self.assertIn('reserve',[p['name'] for p in result['proxies']])
                report=app.report(doc,checks,result,'A',2,'0'*64)
                self.assertEqual(report['gemini_passed'],1+int(primary))
                self.assertNotIn('reserve.example',str(report))
                self.assertEqual(app.load_config(app.encode(result))['proxy-groups'],result['proxy-groups'])

    def test_only_explicit_backup_group_gets_both_pages_and_all_rounds_must_pass(self):
        doc = self.manual_spares()
        doc['proxy-groups'] = [g for g in doc['proxy-groups'] if g['name']!=app.SPECIAL]
        entry = next(g for g in doc['proxy-groups'] if g['name']==app.GEMINI)
        entry['proxies']=[app.MANUAL,'🛟 Gemini 备用']
        @contextmanager
        def ports(nodes, *args):
            yield {p['name']:p['name'] for p in nodes}
        calls=[]
        def probe(name, specialist):
            calls.append((name,specialist))
            if specialist:
                return passed(55,gemini=(name=='third' or calls.count((name, True))>1))
            return passed(80)
        with patch.object(app,'kernel',ports),patch.object(app,'check_node',side_effect=probe):
            checks=app.measure(doc,None,1,2,MagicMock())
        self.assertEqual([name for name,flag in calls if flag],['third','reserve']*2)
        result=app.build_output(doc,checks)
        groups={g['name']:g['proxies'] for g in result['proxy-groups']}
        self.assertEqual(groups[app.GEMINI],[app.MANUAL,'🛟 Gemini 备用'])
        self.assertEqual(groups['🛟 Gemini 备用'],['third'])
        self.assertNotIn(app.SPECIAL,groups)
        self.assertNotIn('reserve',[p['name']for p in result['proxies']])
        entry['proxies']=[app.MANUAL]
        self.assertNotIn('🛟 Gemini 备用',[g['name'] for g in app.build_output(doc,checks)['proxy-groups']])

    def test_public_subscription_prefers_pages_and_retries_raw_on_transport_failure(self):
        self.assertEqual(app.DEFAULT_SOURCE, 'https://lemonnova.github.io/free-clash-nodes/sub/auto.yaml')
        self.assertEqual(app.RAW_SOURCE, 'https://raw.githubusercontent.com/lemonnova/free-clash-nodes/main/sub/auto.yaml')
        data = app.encode(fixture())
        for failure in (HTTPError(app.DEFAULT_SOURCE, 503, 'unavailable', {}, None), TimeoutError()):
            with self.subTest(reason=type(failure).__name__), \
                    patch.object(app, 'read_source', side_effect=[failure, data]) as read:
                self.assertEqual(app.read_subscription(app.DEFAULT_SOURCE), data)
                self.assertEqual(read.call_args_list, [call(app.DEFAULT_SOURCE, timeout=12),
                                                      call(app.RAW_SOURCE, timeout=13)])
        with patch.object(app, 'read_source', return_value=data) as read:
            self.assertEqual(app.read_subscription(app.DEFAULT_SOURCE), data)
            read.assert_called_once_with(app.DEFAULT_SOURCE, timeout=12)

    def test_custom_source_and_invalid_content_never_switch_addresses(self):
        for source in ('https://example.org/profile', 'profile.yaml', app.RAW_SOURCE):
            with self.subTest(source=source), patch.object(app, 'read_source', side_effect=TimeoutError()) as read:
                with self.assertRaises(TimeoutError):
                    app.read_subscription(source)
                read.assert_called_once_with(source)
        for error in (ValueError('invalid'), HTTPError(app.DEFAULT_SOURCE, 403, 'denied', {}, None)):
            with patch.object(app, 'read_source', side_effect=error) as read:
                with self.assertRaises(type(error)):
                    app.read_subscription(app.DEFAULT_SOURCE)
                read.assert_called_once()

    def test_remote_source_rejects_incomplete_or_late_download(self):
        data = app.encode(fixture())
        with patch.object(app, "build_opener") as opener:
            download = opener.return_value.open
            download.return_value = http_response(data, missing=5)
            with self.assertRaises(app.http.client.IncompleteRead):
                app.read_source("https://example.invalid/profile")
            download.return_value = http_response(data)
            with patch.object(app.time, "monotonic", side_effect=[0, 13]), self.assertRaises(TimeoutError):
                app.read_source("https://example.invalid/profile", timeout=12)
            download.return_value = http_response(data)
            self.assertEqual(app.read_source("https://example.invalid/profile"), data)

    def test_invalid_url_does_not_expose_authority_in_errors(self):
        with patch.object(app, "build_opener") as opener:
            for url in ("https://private-marker@bad／host.invalid/x", "https://@example.invalid/x",
                        "https://example.invalid:private-marker/x"):
                with self.subTest(url=url), self.assertRaises(ValueError) as error:
                    app.read_source(url)
                self.assertNotIn("private-marker", str(error.exception))
            opener.assert_not_called()

    def test_pool_spreads_shared_accounts_and_still_covers_all_regions(self):
        first = ["hk1", "hk2", "hk3"]
        second = ["jp1", "jp2"]
        third = ["sg1"]
        nodes = [dict(name=n, server=n + ".example", type="ss", password="same")
                 for n in first + second + third]
        nodes[2]["password"] = "independent"
        nodes[4]["password"] = "independent2"
        with patch.object(app, "MAX_ACTIVE", 4):
            selected = app.candidates([first, second, third], nodes)
        self.assertEqual(selected, ["hk1", "jp2", "sg1", "hk3"])
        self.assertEqual([p["name"] for p in app.sample(fixture(), 3)],
                         ["first", "second", "outside"])
        self.assertEqual(app.sample(fixture(), 0), fixture()["proxies"])

    def test_active_limit_and_no_account_server_grouping(self):
        names = [str(i) for i in range(60)]
        nodes = [dict(name=n, server=n + ".example", type="http") for n in names]
        nodes[1]["server"] = nodes[0]["server"]
        selected = app.candidates([names, ["0"]], nodes)
        self.assertEqual(len(set(selected)), 36)
        self.assertNotIn("1", selected)
        self.assertEqual(selected, app.candidates([names, ["0"]], nodes))

    def test_entry_groups_are_local_prefixes_and_exact_hostnames(self):
        with patch.object(app.socket, "getaddrinfo", side_effect=AssertionError("unexpected DNS")):
            key = app.entry_group
            self.assertEqual(key("192.0.2.3"), key("192.0.2.199"))
            self.assertEqual(key("[::ffff:192.0.2.199]"), key("192.0.2.3"))
            self.assertNotEqual(key("192.0.2.3"), key("192.0.3.3"))
            self.assertEqual(key("2001:db8:1::2"), key("[2001:DB8:1:ffff::1]"))
            self.assertNotEqual(key("2001:db8:1::2"), key("2001:db8:2::2"))
            self.assertEqual(key("  Foo.EXAMPLE. "), key("foo.example"))
            self.assertNotEqual(key("foo.example"), key("other.foo.example"))

    def test_spread_entries_preserves_legacy_order_when_disabled(self):
        names = ["first", "near", "far"]
        nodes = [dict(name=n, type="http", server=addr, username=n) for n, addr in zip(
            names, ["192.0.2.1", "192.0.2.2", "198.51.100.6"])]
        for preferred in [(), names]:
            self.assertEqual(app.candidates([names], nodes, preferred=preferred),
                             ["first", "far", "near"])
            self.assertEqual(app.candidates([names], nodes, preferred=preferred,
                                            spread_entries=False), names)
        self.assertEqual(app.candidates([["first", "far"], ["near"]], nodes), names)

    def test_repeat_account_bonus_requires_new_entry_and_prior_measurements(self):
        names = ["first", "same", "second", "third", "other"]
        servers = ["192.0.2.1", "192.0.2.2", "198.51.100.1", "203.0.113.1", "192.0.2.3"]
        nodes = [dict(name=n, type="http", server=addr, username="y" if n == "other" else "x")
                 for n, addr in zip(names, servers)]
        self.assertEqual(app.candidates([names], nodes)[:2], ["first", "other"])
        self.assertEqual(app.candidates([names], nodes, preferred=names[:-1])[:3],
                         ["first", "second", "other"])
        self.assertEqual(app.candidates([names], nodes, preferred=["first", "same"])[:2],
                         ["first", "other"])
        self.assertEqual(app.candidates([names], nodes, preferred=names[:-1],
                                        spread_entries=False)[:2], ["first", "other"])

    def test_shortlist_balances_regions_accounts_and_protocols_before_history(self):
        columns = [["new", "repeat", "shared", "other"], ["second"], ["third"]]
        nodes = [dict(name=n, type="http", server=n + ".example")
                 for column in columns for n in column]
        nodes[2]["server"] = nodes[1]["server"]
        nodes[3]["type"] = "ss"
        with patch.object(app, "MAX_ACTIVE", 5):
            picks = app.candidates(columns, nodes, preferred={"repeat", "shared", "unknown"})
            self.assertEqual(picks, ["repeat", "second", "third", "other", "new"])
            self.assertEqual(app.candidates(columns, nodes, preferred={"unknown"}),
                             app.candidates(columns, nodes))

    def test_partial_sample_honors_auto_candidates_only_inside_regions(self):
        doc = fixture()
        doc["proxy-groups"][1]["proxies"] = ["third", "special", "DIRECT"]
        self.assertEqual([p["name"] for p in app.sample(doc, 3)], ["third", "second", "outside"])
        self.assertEqual(app.sample(doc, 0), doc["proxies"])
        local = app.build_output(doc, {"first": passed(35), "third": passed(280)})
        self.assertEqual(app.regions(local)["日本"], ["first", "third"])

    def test_legacy_specialists_and_challenge_evidence(self):
        doc = fixture()
        doc["proxy-groups"].pop()
        doc["proxy-groups"][-1]["proxies"] = ["special", app.MANUAL]
        self.assertEqual(app.specialist_names(doc), ["special"])
        checks = {"first": passed(25), "special": passed(50, gemini=False, gemini_reason="gemini_challenge")}
        output = app.build_output(doc, checks)
        summary = app.report(doc, checks, output, "local", 2, "1" * 64)
        self.assertEqual(summary["failures"], {"gemini_challenge": 1})
        self.assertEqual(summary["gemini_passed"], 0)
        self.assertEqual(summary["passed_count"], 1)
        with patch.object(app.http.client, "HTTPSConnection") as connection:
            reply = connection.return_value.getresponse.return_value.__enter__.return_value
            reply.status = 302
            reply.getheader.return_value = "https://www.google.com/sorry/index"
            self.assertEqual(app.probe(1234, "gemini.google.com", "/app", 200)[0], "challenge")

    def test_udp_guards_survive_rebuilding_and_partial_tails_are_rejected(self):
        doc = fixture()
        doc["x-routing-rules"] = {"udp_fallback": "REJECT"}
        doc["rules"][1:1] = ["DOMAIN-SUFFIX,gemini.google.com,REJECT", "GEOIP,CN,DIRECT",
                              "NETWORK,udp,手动选择", "NETWORK,udp,REJECT"]
        checked = app.load_config(json.dumps(doc).encode())
        result = app.build_output(checked, {"third": passed(120)})
        self.assertEqual(result["rules"], doc["rules"])
        for index in (0, 1, -3, -2):
            broken = list(doc["rules"])
            del broken[index]
            with self.assertRaises(ValueError):
                app.load_config(json.dumps(dict(doc, rules=broken)).encode())

    def test_service_guards_must_be_adjacent_and_preserve_no_resolve(self):
        doc = fixture()
        doc["x-routing-rules"] = {"udp_fallback": "REJECT"}
        rules = ["DOMAIN-SUFFIX,ggpht.cn,手动选择", "DOMAIN-SUFFIX,ggpht.cn,REJECT",
                 "DOMAIN-SUFFIX,cn,DIRECT", "IP-ASN,62041,手动选择,no-resolve",
                 "IP-ASN,62041,REJECT,no-resolve", "GEOIP,CN,DIRECT",
                 "NETWORK,udp,手动选择", "NETWORK,udp,REJECT", "MATCH,手动选择"]
        doc["rules"] = rules
        self.assertEqual(app.load_config(app.encode(doc))["rules"], rules)
        for bad in (rules[:1] + rules[2:], rules[:1] + rules[2:3] + rules[1:2] + rules[3:],
                    rules[:4] + ["IP-ASN,62041,REJECT"] + rules[5:],
                    rules[:4] + rules[-3:]):
            with self.assertRaises(ValueError):
                app.load_config(app.encode(dict(doc, rules=bad)))

    def test_shared_asn_cannot_override_domestic_ip_in_updated_profiles(self):
        doc = fixture()
        doc["x-routing-rules"] = {"service_asns_after_geoip": True, "udp_fallback": "REJECT"}
        asn = ["IP-ASN,20473,手动选择,no-resolve", "IP-ASN,20473,REJECT,no-resolve"]
        country = ["GEOIP,CN,DIRECT"]
        tail = ["NETWORK,udp,手动选择", "NETWORK,udp,REJECT", "MATCH,手动选择"]
        doc["rules"] = country + asn + tail
        self.assertEqual(app.load_config(app.encode(doc))["rules"], doc["rules"])
        for invalid in (asn, asn + country, country + asn + country):
            with self.assertRaisesRegex(ValueError, "大陆 IP 分流顺序有误"):
                app.load_config(app.encode(dict(doc, rules=invalid + tail)))

    def test_stale_process_rules_cannot_override_mobile_domains(self):
        doc = fixture()
        doc["x-routing-rules"] = {
            "udp_fallback": "REJECT",
            "domains_before_service_ips": True,
        }
        doc["rules"] = [
            "PROCESS-NAME,org.telegram.messenger,手动选择",
            "PROCESS-NAME,org.telegram.messenger,REJECT",
            "MATCH,手动选择",
        ]
        with self.assertRaisesRegex(ValueError, "服务规则会抢先匹配国内应用"):
            app.load_config(app.encode(doc))

    def test_service_ips_cannot_preempt_domestic_domains_when_order_is_declared(self):
        doc = fixture()
        doc["x-routing-rules"] = {"domains_before_service_ips": True}
        direct = "DOMAIN-SUFFIX,cn,DIRECT"
        tail = "MATCH," + app.MANUAL
        for prefix in ("IP-CIDR,192.0.2.0/24", "IP-CIDR6,2001:db8::/32", "IP-ASN,64500"):
            service = prefix + "," + app.MANUAL + ",no-resolve"
            with self.subTest(prefix=prefix), self.assertRaises(ValueError):
                app.load_config(app.encode(dict(doc, rules=[service, direct, tail])))
            valid = ["IP-CIDR,10.0.0.0/8,DIRECT,no-resolve", direct, service, tail]
            self.assertEqual(app.load_config(app.encode(dict(doc, rules=valid)))["rules"], valid)
            self.assertEqual(app.load_config(app.encode(dict(fixture(), rules=[service, direct, tail])))["rules"],
                             [service, direct, tail])

    def test_discard_dead_regions_and_repopulate_cross_region_from_all_survivors(self):
        doc = fixture()
        checks = {"first": {"reason": "timeout"}, "outside": passed(90), "third": passed(180)}
        result = app.build_output(doc, checks)
        groups = {g["name"]: g["proxies"] for g in result["proxy-groups"]}
        self.assertEqual(groups[app.AUTO], ["outside", "third"])
        self.assertEqual(groups["日本"], [app.LOCAL + "日本", "third"])
        self.assertEqual(groups[app.LOCAL + "日本"], ["third"])
        self.assertNotIn("美国", groups[app.MANUAL])
        self.assertEqual(groups["亚洲优选"], [app.LOCAL + "亚洲优选", "third"])
        self.assertEqual(groups[app.GEMINI], [app.MANUAL])
        self.assertEqual(result["rules"], doc["rules"])
        self.assertNotIn("external-controller", result)
        self.assertNotIn("tun", result)
        self.assertEqual(len(doc["proxies"]), 5)

    def test_local_order_and_specialist_do_not_mix(self):
        checks = {"first": passed(240), "third": passed(70), "special": passed(25, gemini=True)}
        result = app.build_output(fixture(), checks)
        groups = {g["name"]: g["proxies"] for g in result["proxy-groups"]}
        self.assertEqual(groups[app.AUTO], ["third", "first"])
        self.assertEqual(groups["日本"], [app.LOCAL + "日本", "third", "first"])
        self.assertEqual(groups[app.SPECIAL], ["special"])
        checks["special"]["gemini"] = False
        result = app.build_output(fixture(), checks)
        self.assertNotIn("special", [p["name"] for p in result["proxies"]])

    def test_zero_survivors_and_secret_free_report(self):
        doc = fixture()
        checks = {"first": {"reason": "204_timeout"}, "special": passed(100, gemini=False)}
        self.assertIsNone(app.build_output(doc, checks))
        report = app.report(doc, checks, None, "home", 2, "0" * 64)
        self.assertEqual(report["passed_count"], 0)
        self.assertEqual(report["failures"], {"204_timeout": 1, "policy_excluded": 1})
        self.assertEqual(report["regions"], [{"region": "日本", "tested": 1, "passed": 0, "best_ms": None}])
        for value in ("first", ".example", "password", "special", "://"):
            self.assertNotIn(value, json.dumps(report))

    def test_redirects_are_classified_by_target_without_following(self):
        for location, expected in [
            ("//consent.google.com/m?continue=/sorry/", "consent"),
            ("https://www.google.com/SORRY/index?sample", "challenge"),
            ("/sorry", "challenge"),
            ("https://www.google.com/?next=/sorry/", "redirect"),
            ("https://google.com.example.org/sorry/", "redirect"),
            ("https://[bad/sorry/", "redirect"),
            (None, "redirect"),
        ]:
            with self.subTest(location=location), patch.object(app.http.client, "HTTPSConnection") as conn:
                reply = conn.return_value.getresponse.return_value.__enter__.return_value
                reply.status = 302
                reply.getheader.return_value = location
                self.assertEqual(app.check_node(1234), {"reason": "204_" + expected})
                conn.return_value.request.assert_called_once()

    def test_one_network_probe_must_fail_closed(self):
        for response, status, expected in [
            (b"<html>Google</html>", 200, ""),
            (b"<html>Google unusual traffic</html>", 200, "challenge"),
            (b"<html><title>Before you continue to Google</title>", 200, "consent"),
            (b"<html>Gemini</html>", 200, "unexpected_page"),
            (b"", 302, "redirect"), (b"", 429, "http_429")
        ]:
            with patch.object(app.http.client, "HTTPSConnection") as connection:
                reply = connection.return_value.getresponse.return_value.__enter__.return_value
                reply.status = status
                reply.isclosed.return_value = False
                reply.read1.side_effect = [response, b""]
                reason, _ = app.probe(5678, "www.google.com", "/", 200, b"google")
                self.assertEqual(reason, expected)
                self.assertEqual(connection.call_args.args, ("127.0.0.1", 5678))
                connection.return_value.set_tunnel.assert_called_once_with("www.google.com", 443)
                connection.return_value.close.assert_called_once()

    def test_truncated_html_is_not_a_pass_and_body_limit_is_preserved(self):
        page = b"<html>Google</html>"
        with patch.object(app.http.client, "HTTPSConnection") as conn:
            for body, missing, reason in ((page, 20, "connection"), (page, 0, ""),
                                          (page + b" " * app.MAX_BODY, 0, "")):
                with self.subTest(length=len(body), missing=missing):
                    conn.return_value.getresponse.return_value = http_response(body, missing)
                    self.assertEqual(app.probe(1234, "www.google.com", "/", 200, b"google")[0], reason)

    def test_probe_spends_one_timeout_on_request_and_headers(self):
        with patch.object(app.http.client, "HTTPSConnection") as conn, \
                patch.object(app.time, "monotonic", side_effect=[0, 4, 7]):
            reply = conn.return_value.getresponse.return_value.__enter__.return_value
            reply.status = 503
            self.assertEqual(app.probe(1234, "www.google.com", "/", 200), ("timeout", 0))
            conn.return_value.sock.settimeout.assert_called_once_with(app.TIMEOUT - 4)
            conn.return_value.close.assert_called_once()

    def test_gemini_entry_redirect_is_a_failure(self):
        with patch.object(app, "probe", side_effect=[("", 10), ("", 20), ("", 30), ("redirect", 0)]) as read:
            check = app.check_node(4567, True)
        self.assertFalse(check["gemini"])
        self.assertEqual(read.call_args.args[2], "/?hl=en-GB")
        with patch.object(app, "probe", return_value=("timeout", 0)) as read:
            self.assertEqual(app.check_node(4567)["reason"], "204_timeout")
            self.assertEqual(read.call_count, 1)

    def test_retest_only_first_pass_uses_worse_latency_and_both_results(self):
        @contextmanager
        def batch(nodes, *args):
            yield {n["name"]: n["port"] for n in nodes}

        answers = [passed(30), {"reason": "home_tls"}, passed(20), passed(40),
                   passed(15, gemini=False), passed(80), passed(10),
                   {"reason": "204_timeout"}, passed(10, gemini=True)]
        with patch.object(app, "kernel", batch), patch.object(app, "check_node", side_effect=answers) as probe:
            checks = app.measure(fixture(), None, 1, 2, MagicMock())
        self.assertEqual(probe.call_count, 9)
        self.assertEqual(checks["first"]["ms"], 80)
        self.assertEqual(checks["third"]["ms"], 20)
        self.assertEqual(checks["outside"]["reason"], "204_timeout")
        self.assertFalse(checks["special"]["gemini"])

    def test_kernel_start_failure_does_not_leave_process(self):
        with tempfile.TemporaryDirectory() as temp, patch.object(app.subprocess, "Popen") as mock, \
                patch.object(app.time, "monotonic", side_effect=[0, 13]):
            mock.return_value.poll.return_value = None
            with self.assertRaises(RuntimeError):
                with app.kernel(fixture()["proxies"][:2], "mihomo", Path(temp), True):
                    self.fail("unexpected ready")
            config = json.loads((Path(temp) / "check.yaml").read_bytes())
            self.assertEqual(len({x["port"] for x in config["listeners"]}), 2)
            self.assertTrue(all(x["listen"] == "127.0.0.1" for x in config["listeners"]))
            self.assertEqual(config["rules"], ["MATCH,REJECT"])
            mock.return_value.terminate.assert_called_once()
            mock.return_value.wait.assert_called_once()

    def test_late_listener_does_not_start_a_batch_and_slow_exit_is_reaped(self):
        with tempfile.TemporaryDirectory() as folder, patch.object(app.socket, "socket") as sock, \
                patch.object(app.socket, "create_connection") as connect, \
                patch.object(app.subprocess, "Popen") as start, \
                patch.object(app.time, "monotonic", side_effect=[0, 11.95, 12.01]):
            sock.return_value.__enter__.return_value.getsockname.return_value = ("127.0.0.1", 1234)
            process = start.return_value
            process.poll.return_value = None
            process.wait.side_effect = [app.subprocess.TimeoutExpired("mock", 4), 0]
            with self.assertRaisesRegex(RuntimeError, "启动失败"):
                with app.kernel(fixture()["proxies"][:1], "mock", Path(folder), True):
                    self.fail("a late listener was accepted")
            self.assertAlmostEqual(connect.call_args.kwargs["timeout"], 0.05)
            process.terminate.assert_called_once()
            process.kill.assert_called_once()
            self.assertEqual(process.wait.call_args_list, [call(timeout=4), call(timeout=4)])

    def test_kernel_cleanup_timeout_does_not_expose_the_command(self):
        with tempfile.TemporaryDirectory() as folder, patch.object(app.socket, "socket") as sock, \
                patch.object(app.socket, "create_connection"), patch.object(app.subprocess, "Popen") as start:
            sock.return_value.__enter__.return_value.getsockname.return_value = ("127.0.0.1", 1234)
            process = start.return_value
            process.poll.return_value = None
            process.wait.side_effect = app.subprocess.TimeoutExpired("private-marker", 4)
            with self.assertRaises(RuntimeError) as error:
                with app.kernel(fixture()["proxies"][:1], "mock", Path(folder), True):
                    pass
            self.assertNotIn("private-marker", str(error.exception))
            process.kill.assert_called_once()

    def test_interrupt_cancels_pending_checks_before_releasing_ports(self):
        events = []

        @contextmanager
        def batch(nodes, *args):
            try:
                yield {n["name"]: n["port"] for n in nodes}
            finally:
                events.append("release")

        with patch.object(app, "kernel", batch), patch.object(app, "ThreadPoolExecutor") as executor:
            pool = executor.return_value.__enter__.return_value
            pool.submit.return_value.result.side_effect = KeyboardInterrupt()
            pool.shutdown.side_effect = lambda **kwargs: events.append(kwargs.get("cancel_futures"))
            with self.assertRaises(KeyboardInterrupt):
                app.measure(fixture(), None, 1, 2, MagicMock())
        self.assertEqual(events, [True, "release"])

    def test_old_http_flags_and_local_paths_stay_out_of_results(self):
        doc = fixture()
        doc['proxies'][0].update(udp=True, _sample='private')
        doc['proxies'][1].update(type='ss', udp=True)
        checks = {'first': passed(60), 'second': passed(95)}
        output = app.build_output(doc, checks)
        self.assertNotIn('udp', output['proxies'][0])
        self.assertNotIn('_sample', output['proxies'][0])
        self.assertTrue(output['proxies'][1]['udp'])
        self.assertTrue(doc['proxies'][0]['udp'])
        with tempfile.TemporaryDirectory() as folder, redirect_stdout(io.StringIO()) as log, \
                patch.object(app, 'binary_path', return_value=Path('mihomo')), \
                patch.object(app, 'read_source', return_value=app.encode(doc)), \
                patch.object(app, 'measure', return_value=checks):
            out = Path(folder) / 'network-a.yaml'
            self.assertEqual(app.main(['--output', str(out)]), 0)
            self.assertIn('network-a.yaml', log.getvalue())
            self.assertIn('network-a.local-report.json', log.getvalue())
            self.assertNotIn(folder, log.getvalue())

    def test_all_fail_keeps_existing_config_and_writes_failure_report(self):
        with tempfile.TemporaryDirectory() as folder:
            out = Path(folder)/"local.yaml"
            out.write_bytes(b"prior")
            with patch.object(app, "binary_path", return_value=Path("mihomo")), \
                    patch.object(app, "read_source", return_value=app.encode(fixture())), \
                    patch.object(app, "measure", return_value={"first":{"reason":"204_timeout"}}):
                self.assertEqual(app.main(["--output", str(out)]), 2)
            self.assertEqual(out.read_bytes(), b"prior")
            self.assertEqual(json.loads(out.with_suffix(".local-report.json").read_bytes())["passed_count"], 0)

    def test_malformed_source_and_chaining_are_rejected(self):
        good = fixture()
        self.assertEqual(app.load_config(app.encode(good)), good)
        for field, value in (("dialer-proxy", "other"), ("type", "direct"), ("server", "127.0.0.1"),
                             ("port", 0), ("name", "second"), ("server", "localhost"),
                             ("server", "localhost.localdomain."), ("server", "a..example"),
                             ("server", "１２７.０.０.１"), ("port", "65536"), ("port", True),
                             ("plugin-path", "example.bin"), ("client-key", "example.pem")):
            doc = fixture()
            doc["proxies"][0][field] = value
            with self.assertRaises(ValueError):
                app.load_config(app.encode(doc))

    def test_quoted_numeric_port_is_normalized_before_creating_the_kernel(self):
        doc = fixture()
        doc["proxies"][0]["port"] = "443"
        self.assertEqual(app.load_config(app.encode(doc)), fixture())

    def test_reject_ambiguous_groups_and_early_catch_all_before_measurement(self):
        duplicate = fixture()
        duplicate["proxy-groups"][0]["proxies"].append("日本")
        missing = fixture()
        missing["proxy-groups"].pop(6)
        missing["proxies"].append(dict(name="亚洲优选", type="http", server="new.example", port=443))
        collision = fixture()
        helper = app.LOCAL + "美国"
        collision["proxies"].append(dict(name=helper, type="http", server="new.example", port=443))
        collision["proxy-groups"][4]["proxies"].append(helper)
        catch_all = fixture()
        catch_all["rules"].insert(0, "MATCH," + app.MANUAL)
        for case, doc in (("duplicate", duplicate), ("missing", missing), ("collision", collision),
                          ("catch-all", catch_all)):
            with self.subTest(case=case), self.assertRaises(ValueError):
                app.load_config(app.encode(doc))

    def test_invalid_routing_input_cannot_replace_a_previous_report(self):
        with tempfile.TemporaryDirectory() as folder, patch.object(app, "binary_path", return_value=Path("mock")), \
                patch.object(app, "read_source") as read, patch.object(app, "measure", return_value={}) as measure:
            report = Path(folder) / "report.json"
            report.write_bytes(b"prior")
            for rule in ("DOMAIN-SUFFIX,cn,unknown", "DOMAIN-SUFFIX,,DIRECT", "DOMAIN,cn,extra,DIRECT"):
                doc = fixture()
                doc["rules"].insert(0, rule)
                read.return_value = app.encode(doc)
                with self.subTest(rule=rule), self.assertRaises(ValueError):
                    app.main(["--output", str(Path(folder) / "config.yaml"), "--report", str(report)])
            measure.assert_not_called()
            self.assertEqual(report.read_bytes(), b"prior")

    def test_interrupted_second_write_rolls_back_report(self):
        with tempfile.TemporaryDirectory() as folder:
            report, profile = Path(folder) / "report", Path(folder) / "profile"
            profile.write_bytes(b"original")
            replace = os.replace

            def interrupt(src, dest):
                if dest == profile:
                    raise KeyboardInterrupt()
                replace(src, dest)

            for prior in (None, b"before"):
                if prior is not None:
                    report.write_bytes(prior)
                with patch.object(app.os, "replace", side_effect=interrupt), self.assertRaises(KeyboardInterrupt):
                    app.write_results({report: b"after", profile: b"changed"})
                self.assertEqual(report.read_bytes() if report.exists() else None, prior)
                self.assertEqual(profile.read_bytes(), b"original")

    def test_interrupt_just_after_replace_restores_both_files(self):
        with tempfile.TemporaryDirectory() as folder:
            report, profile = Path(folder) / "report", Path(folder) / "profile"
            report.write_bytes(b"before")
            profile.write_bytes(b"original")
            replace = os.replace

            def interrupt_after_replace(src, dest):
                replace(src, dest)
                if dest == profile and dest.read_bytes() == b"changed":
                    raise KeyboardInterrupt()

            with patch.object(app.os, "replace", side_effect=interrupt_after_replace), \
                    self.assertRaises(KeyboardInterrupt):
                app.write_results({report: b"after", profile: b"changed"})
            self.assertEqual(report.read_bytes(), b"before")
            self.assertEqual(profile.read_bytes(), b"original")
            self.assertEqual(set(Path(folder).iterdir()), {report, profile})

    def test_locked_rollback_retains_a_recoverable_old_report(self):
        with tempfile.TemporaryDirectory() as folder:
            report, profile = Path(folder) / "report", Path(folder) / "profile"
            report.write_bytes(b"before")
            profile.write_bytes(b"original")
            replace = os.replace

            def lock_after_first_write(src, dest):
                if dest == profile or report.read_bytes() == b"after":
                    raise PermissionError()
                replace(src, dest)

            with patch.object(app.os, "replace", side_effect=lock_after_first_write), \
                    self.assertRaises((OSError, RuntimeError)) as error:
                app.write_results({report: b"after", profile: b"changed"})
            self.assertEqual(profile.read_bytes(), b"original")
            backups = set(Path(folder).iterdir()) - {report, profile}
            self.assertEqual(len(backups), 1)
            backup = backups.pop()
            self.assertEqual(backup.read_bytes(), b"before")
            self.assertIn(backup.name, str(error.exception))
            self.assertNotIn(folder, str(error.exception))

    def test_second_file_failure_restores_previous_report(self):
        with tempfile.TemporaryDirectory() as folder:
            first, second = Path(folder)/"report", Path(folder)/"profile"
            first.write_bytes(b"before")
            second.write_bytes(b"original")
            replace = os.replace

            def fail(src, dest):
                if dest == second:
                    raise PermissionError()
                replace(src, dest)

            with patch.object(app.os, "replace", side_effect=fail), self.assertRaises(PermissionError):
                app.write_results({first: b"after", second: b"changed"})
            self.assertEqual(first.read_bytes(), b"before")
            self.assertEqual(second.read_bytes(), b"original")
            self.assertEqual(set(Path(folder).iterdir()), {first, second})


if __name__ == "__main__":
    unittest.main()
