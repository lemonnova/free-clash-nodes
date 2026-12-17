import unittest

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
    def test_catalog_has_unique_public_raw_urls(self):
        sources = load_feed_catalog()
        self.assertEqual(len(sources), 8)
        self.assertEqual(len({source["url"] for source in sources}), 8)
        self.assertTrue(all(source["url"].startswith(
            "https://raw.githubusercontent.com/") for source in sources))

    def test_duplicate_sources_keep_the_first_label(self):
        url = "https://raw.githubusercontent.com/example/project/main/feed.yaml"
        sources = unique_sources(({"label": "first", "url": url},
                                  {"label": "second", "url": url}))
        self.assertEqual(sources, [{"label": "first", "url": url}])

    def test_private_or_unexpected_source_urls_are_rejected(self):
        urls = (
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


if __name__ == "__main__":
    unittest.main()
