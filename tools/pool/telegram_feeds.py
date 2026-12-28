"""Extract public shares and channel references without opening a browser."""
from collections import Counter
from dataclasses import dataclass, field
import datetime as dt
from html.parser import HTMLParser
import re


MAX_SUBSCRIPTION_LINKS = 16
CHANNEL = re.compile(r'[A-Za-z][A-Za-z0-9_]{3,31}')
SCHEMES = ('ss://', 'trojan://', 'vmess://', 'vless://', 'ssr://', 'hysteria2://', 'hy2://', 'tuic://')
REFERENCE = re.compile(
    r'(?<![\w./%-])(?P<preview>(?:https?://)?t[.]me/(?:s/)?|@)'
    r'(?P<name>[a-z][a-z0-9_]{3,31})(?![a-z0-9_])', re.IGNORECASE | re.ASCII)
FEED_NAME = re.compile(r'v2|clash|vpn|jiedian|proxy|proxies|sub|vless|vmess|nodes|config|free|ray', re.I)


def suggest_channels(labels, excluded=(), limit=16):
    """Look for repeated channel credits in names of deduplicated public nodes."""
    known = {name.casefold() for name in excluded}
    mentions = Counter()
    for label in labels:
        names = set()
        for match in REFERENCE.finditer(str(label)[:512]):
            name = match['name'].lower()
            if name in known or name.endswith('bot') or name in ('joinchat', 'share', 'proxy', 'socks'):
                continue
            if match['preview'] != '@' or FEED_NAME.search(name):
                names.add(name)
        mentions.update(sorted(names))
    return [name for name, count in mentions.most_common(limit) if count >= 3]


def discovery_page(labels, excluded, limit=16, *, last_checked=None, page=1):
    """Choose new and least recently checked previews first, breaking ties by mentions."""
    if type(limit) is not int or limit <= 0:
        return [], 0
    size = min(limit, 16)
    names = suggest_channels(labels, excluded, limit=None)
    checked = last_checked if isinstance(last_checked, dict) else {}

    def last_day(name):
        value = checked.get(name)
        return value if type(value) is int and value > 0 else 0

    names.sort(key=last_day)
    count = (len(names) + size - 1) // size
    if not count and page == 1:
        return [], 0
    if type(page) is not int or not 1 <= page <= count:
        raise ValueError(f'choose a discovery page between 1 and {count}' if count else 'no discovery pages')
    start = (page - 1) * size
    return names[start:start+size], count


@dataclass(frozen=True)
class Preview:
    recent_posts: int
    direct: bytes = field(repr=False)
    subscriptions: tuple[str, ...] = field(repr=False)


class PublicPosts(HTMLParser):
    """Only collect message text. Never follow outgoing links or read page scripts."""
    def __init__(self, channel):
        super().__init__()
        self.channel = channel.casefold()
        self.posts = []
        self.post = None
        self.post_depth = 0
        self.depth = 0

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == 'div' and 'data-post' in attrs:
            self.depth = 0
            self.post_depth = 0
            self.post = None
            channel, _, number = (attrs.get('data-post') or '').partition('/')
            if channel.casefold() == self.channel and number.isdecimal():
                self.post = {'text': [], 'date': None, 'links': []}
                self.posts.append(self.post)
        if self.post is None:
            return
        if tag == 'div':
            self.post_depth += 1
        if tag == 'time' and attrs.get('datetime'):
            try:
                self.post['date'] = dt.datetime.fromisoformat(attrs['datetime'])
            except ValueError:
                pass
        if tag == 'div' and (self.depth or 'tgme_widget_message_text' in (attrs.get('class') or '').split()):
            self.depth += 1
        if self.depth and tag in ('br', 'pre', 'code'):
            self.post['text'].append('\n')
        if self.depth and tag == 'a' and (attrs.get('href') or '').startswith('https://'):
            self.post['links'].append(attrs['href'])

    def handle_endtag(self, tag):
        if self.depth and tag in ('pre', 'code'):
            self.post['text'].append('\n')
        if self.depth and tag == 'div':
            self.depth -= 1
        if tag == 'div' and self.post is not None:
            self.post_depth -= 1
            if self.post_depth == 0:
                self.post = None
                self.depth = 0

    def handle_data(self, data):
        if self.depth and not self.cdata_elem:
            self.post['text'].append(data)


def _subscription_url(address):
    """Only accept complete public document paths, without parameters or redirects."""
    share = re.fullmatch(r'https://nodebuf[.]com/node-sub/([0-9a-f]{64})/(?:mihomo|singbox|v2ray)', address)
    if share:
        return f'https://nodebuf.com/node-sub/{share[1]}/mihomo'
    public_file = re.fullmatch(
        r'https://zhuhai[.]uk/subs/TG-(?:@|%40)([A-Za-z0-9_-]{3,40}-[0-9a-f]{12})[.]txt', address)
    if public_file:
        return f'https://zhuhai.uk/subs/TG-%40{public_file[1]}.txt'
    if re.fullmatch(r'https://pastee[.]dev/r/[A-Za-z0-9_-]{8}/1', address):
        return address
    return ''


def parse_preview(data, channel, now=None):
    now = now or dt.datetime.now(dt.timezone.utc)
    page = PublicPosts(channel)
    page.feed(data.decode('utf-8', 'replace'))
    page.close()
    recent = [post for post in page.posts if post['date'] and post['date'].tzinfo
              and dt.timedelta() <= now - post['date'] <= dt.timedelta(hours=72)]
    links = {}
    subscriptions = {}
    for post in sorted(recent, key=lambda p: p['date'], reverse=True):
        for address in post['links']:
            if len(subscriptions) >= MAX_SUBSCRIPTION_LINKS:
                break
            safe = _subscription_url(address)
            if safe:
                subscriptions[safe] = None
        for line in ''.join(post['text']).splitlines():
            if len(links) >= 300:
                break
            uri = line.strip()
            if len(uri) <= 8192 and uri.startswith(SCHEMES):
                links[uri] = None
    return Preview(len(recent), '\n'.join(links).encode('utf-8'), tuple(subscriptions))


def public_uris(data, channel, now=None):
    return parse_preview(data, channel, now).direct


def public_subscriptions(data, channel, now=None):
    return sorted(parse_preview(data, channel, now).subscriptions)
