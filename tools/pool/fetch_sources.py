"""Bounded concurrent fetch helpers for the public source catalog."""

from concurrent.futures import ThreadPoolExecutor
from dataclasses import dataclass
from functools import partial
from time import sleep
from urllib.error import HTTPError, URLError
from urllib.request import HTTPRedirectHandler, Request, build_opener
import socket

from feed_policy import public_channel, should_retry_status, unique_sources
from telegram_feeds import public_uris


DEFAULT_TIMEOUT = 12
DEFAULT_MAX_BYTES = 32 * 1024 * 1024
MAX_WORKERS = 6


class _NoRedirect(HTTPRedirectHandler):
    def redirect_request(self, request, file_pointer, code, message, headers, new_url):
        return None


_OPEN = build_opener(_NoRedirect()).open


@dataclass(frozen=True)
class FetchResult:
    label: str
    url: str
    status: int | None
    attempts: int
    body: bytes = b""
    error: str | None = None

    @property
    def ok(self):
        return self.status == 200 and self.error is None


def fetch_one(source, *, opener=_OPEN, timeout=DEFAULT_TIMEOUT,
              max_bytes=DEFAULT_MAX_BYTES, max_attempts=2, backoff=0.25,
              sleep_fn=sleep):
    """Fetch one catalog entry without following redirects or retaining errors.

    At most two attempts are allowed. The returned body stays in memory for the
    caller to parse. Error details and response bodies are never logged here.
    """
    entries = unique_sources((source,))
    if len(entries) != 1:
        raise ValueError("source is invalid")
    if type(timeout) not in (int, float) or not 0 < timeout <= 120:
        raise ValueError("timeout is out of range")
    if type(max_bytes) is not int or not 1 <= max_bytes <= DEFAULT_MAX_BYTES:
        raise ValueError("max_bytes is out of range")
    if type(max_attempts) is not int or max_attempts not in (1, 2):
        raise ValueError("max_attempts must be one or two")
    if type(backoff) not in (int, float) or not 0 <= backoff <= 5:
        raise ValueError("backoff is out of range")

    entry = entries[0]
    channel = public_channel(entry["url"])
    if channel:
        max_bytes = min(max_bytes, 4 * 1024 * 1024)
    last_status = None
    last_error = "network_error"
    for attempt in range(1, max_attempts + 1):
        request = Request(entry["url"], headers={"User-Agent": "free-clash-nodes-feed-check/1.0"})
        try:
            with opener(request, timeout=timeout) as response:
                status = getattr(response, "status", None)
                if type(status) is not int:
                    status = response.getcode()
                last_status = status
                if status == 200:
                    body = response.read(max_bytes + 1)
                    if len(body) > max_bytes:
                        return FetchResult(entry["label"], entry["url"], status,
                                           attempt, error="body_too_large")
                    if channel:
                        body = public_uris(body, channel)
                        if not body:
                            return FetchResult(entry["label"], entry["url"], status,
                                               attempt, error="no_recent_nodes")
                    return FetchResult(entry["label"], entry["url"], status,
                                       attempt, body=body)
                last_error = f"http_{status}" if type(status) is int else "http_error"
        except HTTPError as error:
            last_status = error.code
            last_error = f"http_{error.code}"
            error.close()
        except (URLError, socket.timeout, TimeoutError, OSError):
            last_status = None
            last_error = "network_error"

        if not should_retry_status(last_status, attempt, max_attempts):
            break
        sleep_fn(backoff)

    return FetchResult(entry["label"], entry["url"], last_status,
                       min(attempt, max_attempts), error=last_error)


def fetch_many(sources=None, *, opener=_OPEN, workers=MAX_WORKERS,
               timeout=DEFAULT_TIMEOUT, max_bytes=DEFAULT_MAX_BYTES,
               max_attempts=2, backoff=0.25, sleep_fn=sleep):
    """Fetch unique sources in parallel, preserving catalog order."""
    entries = load_sources() if sources is None else unique_sources(sources)
    if not entries:
        return []
    if type(workers) is not int or workers < 1:
        raise ValueError("workers must be a positive integer")
    run = partial(fetch_one, opener=opener, timeout=timeout, max_bytes=max_bytes,
                  max_attempts=max_attempts, backoff=backoff, sleep_fn=sleep_fn)
    with ThreadPoolExecutor(max_workers=min(workers, MAX_WORKERS, len(entries))) as pool:
        return list(pool.map(run, entries))


def load_sources():
    """Return the validated checked-in catalog."""
    from feed_policy import load_feed_catalog
    return load_feed_catalog()
