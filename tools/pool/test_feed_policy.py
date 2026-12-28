import unittest
import time
import datetime as dt
from threading import Lock
from urllib.error import HTTPError

from fetch_sources import FetchResult, fetch_many, fetch_one
from feed_policy import (
    load_feed_catalog,
    normalize_feed_host,
    normalize_feed_row,
    should_retry_status,
    unique_sources,
)


class FeedHostTests(unittest.TestCase):
    def test_public_ip_literals_and_domain_names_are_normalized(self):
        cases = {
            "Example.COM.": "example.com",
            "例子.测试": "xn--fsqu00a.xn--0zwm56d",
            "8.8.8.8": "8.8.8.8",
            "2606:4700:4700:0:0:0:0:1111": "2606:4700:4700::1111",
            "[2606:4700:4700:0:0:0:0:1111]": "2606:4700:4700::1111",
        }
        for host, expected in cases.items():
            with self.subTest(host=host):
                self.assertEqual(normalize_feed_host(host), expected)

    def test_local_malformed_and_nonpublic_hosts_are_rejected(self):
        hosts = (
            None, "", "https://node.invalid", "name@node.invalid", "node.invalid:443",
            "a..node.invalid", "localhost", "api.localhost", "node.local", "node.lan",
            "node.internal", "127.1", "127.0.0.1", "169.254.1.1", "224.0.0.1",
            "::1", "[::1]", "[fd00::1]", "[fe80::1%4]", "[::ffff:127.0.0.1]",
            "[2606:4700:4700::1111]:443", "[2606:4700:4700::1111",
            "2606:4700:4700::1111]", "[node.invalid]", "bad name.invalid",
            "node.invalid\ntext",
        )
        for host in hosts:
            with self.subTest(host=host):
                self.assertIsNone(normalize_feed_host(host))

    def test_ipv6_spellings_collapse_without_mutating_input(self):
        original = {"type": "trojan", "server": "[2606:4700:4700::1111]", "port": 443}
        normalized = normalize_feed_row(original)
        self.assertEqual(normalized, {
            "type": "trojan", "server": "2606:4700:4700::1111", "port": 443,
        })
        self.assertEqual(original["server"], "[2606:4700:4700::1111]")
        expanded = {"type": "trojan", "server": "2606:4700:4700:0:0:0:0:1111", "port": 443}
        self.assertEqual(normalize_feed_row(expanded), normalized)
        self.assertIsNone(normalize_feed_row(["node.invalid"]))


class FeedCatalogTests(unittest.TestCase):
    def test_catalog_has_unique_public_urls(self):
        sources = load_feed_catalog()
        self.assertEqual(len(sources), 31)
        self.assertEqual(len({source["url"] for source in sources}), len(sources))
        self.assertEqual(sum(s["url"].startswith("https://raw.githubusercontent.com/") for s in sources), 17)
        self.assertEqual(sum(s["url"].startswith("https://t.me/s/") for s in sources), 14)

    def test_duplicate_sources_keep_the_first_label(self):
        url = "https://raw.githubusercontent.com/example/project/main/feed.yaml"
        sources = unique_sources(({"label": "first", "url": url},
                                  {"label": "second", "url": url}))
        self.assertEqual(sources, [{"label": "first", "url": url}])

    def test_catalog_protocol_limits(self):
        url = "https://raw.githubusercontent.com/example/project/main/feed.yaml"
        entry = dict(label="public", url=url, types=["anytls", "anytls", "hysteria2"])
        self.assertEqual(unique_sources([entry]), [dict(entry, types=["anytls", "hysteria2"])])
        for types in ([], "vless", ["socks5"], ["http"], [[]]):
            with self.subTest(types=types), self.assertRaises(ValueError):
                unique_sources([dict(entry, types=types)])
        with self.assertRaises(ValueError):
            unique_sources([dict(entry, url="https://t.me/s/example")])

    def test_private_or_unexpected_source_urls_are_rejected(self):
        urls = (
            "https://t.me/+private",
            "https://t.me/s/public?before=2",
            "https://t.me/s/public/3",
            "https://t.me.example.org/s/public",
            "http://raw.githubusercontent.com/example/project/main/feed.yaml",
            "https://user@raw.githubusercontent.com/example/project/main/feed.yaml",
            "https://raw.githubusercontent.com/example/project/main/../secret",
            "https://example.invalid/feed.yaml",
            "https://raw.githubusercontent.com/example/project/main/feed.yaml?token=x",
        )
        for url in urls:
            with self.subTest(url=url):
                with self.assertRaises(ValueError):
                    unique_sources(({"label": "test", "url": url},))


class RetryPolicyTests(unittest.TestCase):
    def test_only_transient_failures_get_one_retry(self):
        for status in (None, 0, 408, 425, 500, 502, 503, 504):
            with self.subTest(status=status):
                self.assertTrue(should_retry_status(status, attempt=1, max_attempts=2))
        for status in (200, 301, 400, 401, 403, 404, 429, 501):
            with self.subTest(status=status):
                self.assertFalse(should_retry_status(status, attempt=1, max_attempts=2))
        self.assertFalse(should_retry_status(503, attempt=2, max_attempts=2))


class _Response:
    def __init__(self, status, body=b""):
        self.status = status
        self.body = body

    def __enter__(self):
        return self

    def __exit__(self, *unused):
        return False

    def read(self, limit):
        return self.body[:limit]


class FetchTests(unittest.TestCase):
    source = {"label": "fixture", "url":
              "https://raw.githubusercontent.com/example/project/main/feed.yaml"}

    def test_fetch_success_is_bounded_and_returns_bytes_in_memory(self):
        result = fetch_one(self.source, opener=lambda request, timeout: _Response(200, b"feed"),
                           max_bytes=4, backoff=0, sleep_fn=lambda delay: None)
        self.assertEqual(result, FetchResult("fixture", self.source["url"], 200, 1, b"feed"))

    def test_channel_reposts_share_a_single_fetch_and_keep_catalog_order(self):
        calls = []
        channels = ["FeedA", "feeda", "FeedB"]
        sources = [{"label": name, "url": "https://t.me/s/" + name} for name in channels]
        stamp = dt.datetime.now(dt.timezone.utc).isoformat()

        def opener(request, timeout):
            url = request.full_url
            calls.append(url)
            if url.startswith("https://t.me/"):
                name = url.split("/")[-1]
                html = (f'<div data-post="{name}/1"><div class="tgme_widget_message_text">'
                        '<a href="https://pastee.dev/r/abcdefgh/1">shared</a>'
                        f'</div><time datetime="{stamp}"></time></div>')
                return _Response(200, html.encode())
            self.assertEqual(url, "https://pastee.dev/r/abcdefgh/1")
            return _Response(200, b"sample_document")

        items = fetch_many(sources, opener=opener, workers=2)
        self.assertEqual(len(calls), 3)
        self.assertEqual([row.label for row in items], ["FeedA", "FeedB"])
        self.assertTrue(all(row.ok and row.documents == (b"sample_document",) for row in items))
        self.assertNotIn("sample_document", repr(items))
        self.assertNotIn("abcdefgh", repr(items))

    def test_expired_document_does_not_hide_direct_shares(self):
        stamp = dt.datetime.now(dt.timezone.utc).isoformat()
        html = ('<div data-post="FeedA/3"><div class="tgme_widget_message_text">'
                'ss://fixture.invalid<br><a href="https://pastee.dev/r/abcdefgh/1">expired</a>'
                f'</div><time datetime="{stamp}"></time></div>')

        def opener(request, timeout):
            if request.full_url.startswith("https://t.me/"):
                return _Response(200, html.encode())
            raise HTTPError(request.full_url, 410, "gone", None, None)

        item = fetch_one({"label": "FeedA", "url": "https://t.me/s/FeedA"}, opener=opener)
        self.assertTrue(item.ok)
        self.assertEqual(item.body, b"ss://fixture.invalid")
        self.assertEqual(item.documents, ())

    def test_retry_transient_http_once_and_never_retry_not_found(self):
        calls = []

        def retrying_opener(request, timeout):
            calls.append(request.full_url)
            if len(calls) == 1:
                raise HTTPError(request.full_url, 503, "unavailable", None, None)
            return _Response(200, b"ok")

        result = fetch_one(self.source, opener=retrying_opener, backoff=0,
                           sleep_fn=lambda delay: None)
        self.assertTrue(result.ok)
        self.assertEqual(result.attempts, 2)
        self.assertEqual(len(calls), 2)

        calls.clear()
        result = fetch_one(self.source,
                           opener=lambda request, timeout: (_ for _ in ()).throw(
                               HTTPError(request.full_url, 404, "missing", None, None)),
                           backoff=0, sleep_fn=lambda delay: None)
        self.assertEqual(result.error, "http_404")
        self.assertEqual(result.attempts, 1)

    def test_network_error_retries_once_and_oversize_response_is_discarded(self):
        calls = []

        def flaky_opener(request, timeout):
            calls.append(request.full_url)
            if len(calls) == 1:
                raise TimeoutError
            return _Response(200, b"large")

        result = fetch_one(self.source, opener=flaky_opener, max_bytes=4, backoff=0,
                           sleep_fn=lambda delay: None)
        self.assertEqual(result.error, "body_too_large")
        self.assertEqual(result.body, b"")
        self.assertEqual(result.attempts, 2)

    def test_parallel_fetch_deduplicates_urls_and_preserves_order(self):
        sources = (self.source, {"label": "duplicate", "url": self.source["url"]},
                   {"label": "second", "url":
                    "https://raw.githubusercontent.com/example/other/main/feed.yaml"})
        lock = Lock()
        active = 0
        maximum = 0

        def opener(request, timeout):
            nonlocal active, maximum
            with lock:
                active += 1
                maximum = max(maximum, active)
            time.sleep(0.02)
            with lock:
                active -= 1
            return _Response(200, request.full_url.encode())

        results = fetch_many(sources, opener=opener, workers=2, backoff=0,
                             sleep_fn=lambda delay: None)
        self.assertEqual([item.label for item in results], ["fixture", "second"])
        self.assertEqual(len(results), 2)
        self.assertGreaterEqual(maximum, 2)
        self.assertTrue(all(item.ok for item in results))


if __name__ == "__main__":
    unittest.main()
