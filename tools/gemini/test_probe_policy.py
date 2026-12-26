"""Offline tests. All data is synthetic."""

import unittest
from datetime import datetime, timedelta, timezone
from unittest.mock import Mock

from probe_policy import (
    STAGES, classify_web_response, confirmed_invalid_ids,
    select_late_retry_candidates, should_retry_web_probe,
)


def identity(config):
    return f"{config['host']}/{config['variant']}"


def success(ident, **fields):
    return {"id": ident, "verdict": "S", "web": {"ok": True},
            "final_web": {"ok": True}, **fields}


class WebTests(unittest.TestCase):
    def test_page_and_non_app(self):
        result = classify_web_response(200, b"<HTML lang='en'>GEMINI</HTML>")
        self.assertEqual(result, {"ok": True, "status": 200, "reason": ""})
        self.assertFalse(should_retry_web_probe(result, 1))
        for body in (b"Gemini", b"<html>other", b"<html>" + b"x" * 65536 + b"Gemini"):
            self.assertEqual(classify_web_response(200, body)["reason"], "not_app")

    def test_challenge_takes_priority_and_stops(self):
        replies = [(302, b"", "/SORRY/index"), (200, b'<html>Gemini id="captcha-form"', ""),
                   (200, b"<html>Gemini Unusual Traffic", "")]
        for args in replies:
            result = classify_web_response(*args)
            self.assertEqual(result["reason"], "challenge")
            self.assertFalse(should_retry_web_probe(result, 1))

    def test_auth_and_rate_limit_are_terminal(self):
        for status in (401, 403, 429):
            result = classify_web_response(status)
            self.assertFalse(result["ok"])
            self.assertFalse(should_retry_web_probe(result, 1))

    def test_redirect_target_only_and_no_retained_location(self):
        for location, expected in [
            ('https://www.google.com/sorry/index?sample', 'challenge'),
            ('//consent.google.com/m?sample', 'challenge'),
            ('https://www.google.com/?next=/sorry/', 'redirect'),
            ('https://google.com.example.org/sorry/', 'redirect'),
            ('https://[bad/sorry/', 'redirect'),
            (None, 'redirect'),
        ]:
            with self.subTest(location=location):
                result = classify_web_response(302, location=location)
                self.assertEqual(result, {'ok': False, 'status': 302, 'reason': expected})
                self.assertFalse(should_retry_web_probe(result, 1))

    def test_non_app_and_challenge_with_gateway_status_do_not_retry(self):
        for code, body in [(200, b'<html>other'), (503, b'<title>Just a moment')]:
            result = classify_web_response(code, body)
            self.assertFalse(should_retry_web_probe(result, 1))

    def test_transient_failures_have_one_retry(self):
        for code, reason in ((0, "unreachable"), (502, "http_502"), (503, "http_503"), (504, "http_504")):
            result = classify_web_response(code)
            self.assertEqual(result["reason"], reason)
            self.assertTrue(should_retry_web_probe(result, 1))
            self.assertFalse(should_retry_web_probe(result, 1, 1))
            self.assertFalse(should_retry_web_probe(result, 2, 5))


class CandidateTests(unittest.TestCase):
    def setUp(self):
        self.now = datetime(2026, 1, 2, tzinfo=timezone.utc)
        self.recent = self.now - timedelta(hours=2)
        configs = [{"host": f"host-{i}.invalid", "variant": 0} for i in range(7)]
        self.nodes = [{"proxy": c, "id": identity(c)} for c in configs]
        self.ids = [n["id"] for n in self.nodes]
        self.protected = set(self.ids[:-1])
        self.dead = dict.fromkeys(self.ids, "prescreen_failed_twice")

    def choose(self, history, limit=4):
        selected = select_late_retry_candidates(self.nodes, self.dead, history, self.protected,
                                                now=self.now, identity=identity, limit=limit)
        return [n["id"] for n in selected]

    def test_newest_first_deduplicated_with_hard_cap(self):
        older = (self.recent - timedelta(hours=1), [success(i) for i in self.ids])
        newer = (self.recent, [success(self.ids[4], verdict="A"), success(self.ids[4])])
        expected = [self.ids[4], *self.ids[:3]]
        self.assertEqual(self.choose([older, newer], 10), expected)
        self.assertEqual(self.choose([older, newer], 2), expected[:2])
        self.assertEqual(self.choose([older, newer], 0), [])

    def test_exact_time_window(self):
        edge = self.now - timedelta(days=1)
        times = [edge, edge - timedelta(seconds=1), self.now, self.now + timedelta(seconds=1)]
        history = [(at, [success(i)]) for at, i in zip(times, self.ids)]
        self.assertEqual(self.choose(history), self.ids[:1])

    def test_configuration_priority_and_two_failures_are_required(self):
        self.nodes[0]["proxy"]["variant"] += 1
        for i, reason in enumerate(("prescreen_failed_once", "invalid_config", None), start=1):
            self.dead[self.ids[i]] = reason
        self.assertEqual(self.choose([(self.recent, [success(i) for i in self.ids])]), self.ids[4:6])

    def test_skipped_stages_override_success(self):
        for stage in STAGES:
            row = success(self.ids[0], **{stage: {"ok": True, "skipped": True}})
            self.assertEqual(self.choose([(self.recent, [row])]), [], stage)

    def test_incomplete_success_is_ignored(self):
        rows = [None, success([]), success(self.ids[0], verdict="F"), success(self.ids[1], web=None),
                success(self.ids[2], final_web={"ok": 1}), success(self.ids[3], web={"ok": False})]
        self.assertEqual(self.choose([(self.recent, rows)]), [])

    def invalid(self, batches, check, protected=()):
        return confirmed_invalid_ids(self.nodes, batches, protected, identity=identity, is_invalid=check)

    def test_only_exact_unprotected_repeated_errors_are_rechecked(self):
        self.nodes[0]["proxy"]["variant"] += 1
        batches = [set(self.ids[:5]), set(self.ids[:4])]
        check = Mock(side_effect=[True, False])
        self.assertEqual(self.invalid(batches, check, self.ids[3:4]), {self.ids[1]})
        self.assertEqual(check.call_count, 2)

    def test_ambiguous_validation_keeps_candidates(self):
        batches = [set(self.ids[:3])] * 2
        for check in (Mock(return_value=None), Mock(return_value=1), Mock(side_effect=OSError)):
            self.assertEqual(self.invalid(batches, check), set())

    def test_no_shortcut_without_two_batches_or_when_all_suspect(self):
        check = Mock(return_value=True)
        for batches in ([set(self.ids[:2])], [None, set()], [set(self.ids)] * 2):
            self.assertEqual(self.invalid(batches, check), set())
        check.assert_not_called()


if __name__ == "__main__":
    unittest.main()
