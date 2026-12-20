"""Parse plain share links from recent, public channel previews."""
import datetime as dt
from html.parser import HTMLParser


class PublicPosts(HTMLParser):
    """Only collect message text. Never follow outgoing links or read page scripts."""
    def __init__(self, channel):
        super().__init__()
        self.channel = channel.casefold()
        self.posts = []
        self.post = None
        self.depth = 0

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if 'data-post' in attrs:
            self.depth = 0
            self.post = None
            channel, _, number = (attrs.get('data-post') or '').partition('/')
            if channel.casefold() == self.channel and number.isdecimal():
                self.post = {'text': [], 'date': None}
                self.posts.append(self.post)
        if self.post is None:
            return
        if tag == 'time' and attrs.get('datetime'):
            try:
                self.post['date'] = dt.datetime.fromisoformat(attrs['datetime'])
            except ValueError:
                pass
        if tag == 'div' and (self.depth or 'tgme_widget_message_text' in (attrs.get('class') or '').split()):
            self.depth += 1
        if self.depth and tag in ('br', 'pre', 'code'):
            self.post['text'].append('\n')

    def handle_endtag(self, tag):
        if self.depth and tag in ('pre', 'code'):
            self.post['text'].append('\n')
        if self.depth and tag == 'div':
            self.depth -= 1

    def handle_data(self, data):
        if self.depth:
            self.post['text'].append(data)


def public_uris(data, channel, now=None):
    now = now or dt.datetime.now(dt.timezone.utc)
    page = PublicPosts(channel)
    page.feed(data.decode('utf-8', 'replace'))
    page.close()
    schemes = ('ss://', 'trojan://', 'vmess://', 'vless://', 'ssr://', 'hysteria2://', 'hy2://', 'tuic://')
    links = {}
    for post in reversed(page.posts):
        when = post['date']
        if not when or not when.tzinfo or not dt.timedelta() <= now - when <= dt.timedelta(days=3):
            continue
        for line in ''.join(post['text']).splitlines():
            uri = line.strip()
            if len(uri) <= 8192 and uri.startswith(schemes):
                links[uri] = None
                if len(links) >= 300:
                    break
        if len(links) >= 300:
            break
    return '\n'.join(links).encode('utf-8')
