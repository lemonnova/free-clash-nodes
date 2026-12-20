import datetime as dt
import unittest

from telegram_feeds import public_uris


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
