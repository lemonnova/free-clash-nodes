import datetime as dt
import unittest

from telegram_feeds import discovery_page, parse_preview, public_subscriptions, public_uris, suggest_channels


class ChannelPreview(unittest.TestCase):
    now = dt.datetime(2026, 12, 20, 8, tzinfo=dt.timezone.utc)

    def post(self, text, channel='my_feed', date='2026-12-20T08:00:00+00:00'):
        return (f'<div data-post="{channel}/123"><div class="tgme_widget_message_text">'
                f'{text}</div><time datetime="{date}"></time></div>').encode()

    def test_extract_only_share_lines_and_decode_html(self):
        raw = self.post('Clash<br><code>vless://fixture.invalid?foo=1&amp;bar=2</code><br>'
                        'https://other.invalid/subscribe<br>Join this chat ss://example.invalid')
        self.assertEqual(public_uris(raw + raw, 'My_Feed', self.now),
                         b'vless://fixture.invalid?foo=1&bar=2')

    def test_only_public_messages_from_requested_channel_within_three_days(self):
        uri = 'ss://fixture.invalid'
        for date in ('invalid', '2026-12-17T07:59:59+00:00','2026-12-20T09:00:00+00:00',
                     '2026-12-20T08:00:00'):
            self.assertEqual(public_uris(self.post(uri,date=date),'my_feed',self.now),b'')
        self.assertEqual(public_uris(self.post(uri,channel='other'),'my_feed',self.now),b'')
        self.assertEqual(public_uris(self.post(uri,date='2026-12-17T08:00:00+00:00'),
                                     'my_feed', self.now),uri.encode())

    def test_caps_and_rejects_non_message_content(self):
        raw = self.post('<br>'.join(f'ss://fixture{i}.invalid' for i in range(405)))
        self.assertEqual(len(public_uris(raw,'my_feed',self.now).splitlines()),300)
        self.assertEqual(public_uris(b'<a href="ss://other">link</a>','my_feed',self.now),b'')
        self.assertEqual(public_uris(self.post('ss://'+'a'*9000),'my_feed',self.now),b'')

    def test_scripts_and_styles_inside_message_are_not_share_lines(self):
        raw = self.post('<script>ss://script.invalid</script><br>'
                        '<style>ss://style.invalid</style><br>ss://visible.invalid')
        self.assertEqual(public_uris(raw, 'my_feed', self.now), b'ss://visible.invalid')

    def test_recent_public_subscription_links_are_allowlisted_and_deduplicated(self):
        token = 'a' * 64
        links = ''.join((
            f'<a href="https://nodebuf.com/node-sub/{token}/singbox">s</a>',
            f'<a href="https://nodebuf.com/node-sub/{token}/v2ray">v</a>',
            ' <a href="https://zhuhai.uk/subs/TG-%40my_feed-abcdef123456.txt">z</a>',
            ' <a href="https://other.example/sub">other</a>',
            ' <a href="http://pastee.dev/r/abcdefgh/1">http</a>',
            ' <a href="https://pastee.dev/r/abcdefgh/1">paste</a>',
            ' <a href="https://pastee.dev/r/abcdefgh/1#extra">fragment</a>',
        ))
        raw = (f'<div data-post="my_feed/123"><div class="tgme_widget_message_text">'
               f'{links}</div><time datetime="2026-12-20T08:00:00+00:00"></time></div>'
               f'<div data-post="other/123"><div class="tgme_widget_message_text">'
               f'<a href="https://nodebuf.com/node-sub/{"b" * 64}/mihomo">wrong post</a>'
               f'</div><time datetime="2026-12-20T08:00:00+00:00"></time></div>').encode()
        self.assertEqual(public_subscriptions(raw, 'my_feed', self.now), sorted((
            f'https://nodebuf.com/node-sub/{token}/mihomo',
            'https://zhuhai.uk/subs/TG-%40my_feed-abcdef123456.txt',
            'https://pastee.dev/r/abcdefgh/1',
        )))

    def test_subscription_links_use_the_same_public_channel_and_age_window(self):
        raw = (f'<div data-post="other/1"><div class="tgme_widget_message_text">'
               '<a href="https://pastee.dev/r/abcdefgh/1">link</a></div>'
               '<time datetime="2026-12-20T08:00:00+00:00"></time></div>').encode()
        self.assertEqual(public_subscriptions(raw, 'my_feed', self.now), [])
        stale = self.post('<a href="https://pastee.dev/r/abcdefgh/1">link</a>',
                          date='2026-12-17T07:59:59+00:00')
        self.assertEqual(public_subscriptions(stale,'my_feed',self.now),[])

    def test_one_pass_counts_only_recent_posts_and_keeps_links_after_direct_cap(self):
        recent = self.post('<br>'.join(f'ss://fixture{i}.invalid' for i in range(305)))
        older = self.post('<a href="https://pastee.dev/r/abcdefgh/1">feed</a>',
                          date='2026-12-19T22:00:00-02:00')
        expired = self.post('ss://old.invalid',date='2026-12-17T07:59:59+00:00')
        outside = b'<time datetime="2026-12-20T08:00:00+00:00"></time>'
        result = parse_preview(recent + older + expired + outside, 'my_feed', self.now)
        self.assertEqual(result.recent_posts,2)
        self.assertEqual(len(result.direct.splitlines()),300)
        self.assertEqual(result.subscriptions,('https://pastee.dev/r/abcdefgh/1',))
        self.assertNotIn('abcdefgh',repr(result))

    def test_only_full_public_subscription_paths_are_accepted(self):
        for url in ('https://pastee.dev/r/abcdefgh/1?token=private',
                    'https://guest@pastee.dev/r/abcdefgh/1','https://pastee.dev:443/r/abcdefgh/1',
                    'https://pastee.dev/r/abcdefgh/1?', 'https://pastee.dev/r//abcdefgh/1',
                    'https://pastee.dev/r/%2Fabcdefgh/1', 'https://pastee.dev/r/abcdefgh/1#post',
                    'https://example.org/api/v1/client/subscribe?token='+'a'*32):
            html = self.post(f'<a href="{url}">subscription</a><a href>none</a>')
            self.assertEqual(public_subscriptions(html,'my_feed',self.now),[])

    def test_repeated_credits_are_case_insensitive_and_bounded(self):
        names = ['@new_config @new_config https://t.me/s/RoutedPublic/10 @known_vpn',
                 '@new_config @known_vpn t.me/routedpublic @freebot @random_name',
                 '@New_Config @known_vpn t.me/routedpublic @freebot @random_name']
        names += ['mail@somevpn.example @onlyonce_vpn @freebot @random_name'] * 2
        self.assertEqual(suggest_channels(names, ['Known_VPN']), ['new_config','routedpublic'])
        self.assertEqual(suggest_channels(names, ['Known_VPN'],limit=1), ['new_config'])

    def test_rotation_survives_changed_rankings_and_supports_manual_pages(self):
        labels = [f'@config_{i:02}' for i in range(44) for _ in range(3)]
        excluded = ['config_03']
        history = {}
        pages = []
        for page in range(1, 4):
            batch, count = discovery_page(labels, excluded, page=page)
            self.assertEqual(count, 3)
            self.assertLessEqual(len(batch), 16)
            pages.extend(batch)
        self.assertEqual(len(set(pages)), 43)
        self.assertNotIn('config_03', pages)
        first, _ = discovery_page(labels, excluded, limit=50)
        self.assertEqual(first, pages[:16])
        history.update(dict.fromkeys(first, 1))
        labels = list(reversed(labels)) + ['@new_config'] * 10
        second, _ = discovery_page(labels, excluded, last_checked=history)
        self.assertEqual(second[0], 'new_config')
        self.assertFalse(set(first).intersection(second))
        history.update(dict.fromkeys(second, 2))
        third, _ = discovery_page(labels, excluded, last_checked=history)
        self.assertEqual(len(set(first + second + third)), 44)
        self.assertFalse(set(second).intersection(third))
        with self.assertRaises(ValueError):
            discovery_page(labels, excluded, page=4)
        self.assertEqual(discovery_page(labels, excluded, limit=0), ([], 0))
        self.assertEqual(discovery_page([], excluded), ([], 0))
