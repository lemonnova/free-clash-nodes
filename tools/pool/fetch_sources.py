"""Bounded concurrent fetch helpers for the public source catalog."""

from concurrent.futures import ThreadPoolExecutor
from dataclasses import dataclass, field
from functools import partial
from http.client import HTTPException, IncompleteRead
from threading import Lock
from time import monotonic, sleep
from urllib.error import HTTPError
from urllib.request import HTTPRedirectHandler, Request, build_opener

from feed_policy import public_channel, should_retry_status, unique_sources
from telegram_feeds import parse_preview


DEFAULT_TIMEOUT = 12
DEFAULT_MAX_BYTES = 32 * 1024 * 1024
MAX_WORKERS = 6
PREVIEW_LIMIT = 4 * 1024 * 1024
HEADERS = {"User-Agent": "free-clash-nodes-feed-check/1.0"}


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
    body: bytes = field(default=b"", repr=False)
    error: str | None = None
    documents: tuple[bytes, ...] = field(default=(), repr=False)
    documents_failed: bool = False

    @property
    def ok(self):
        return self.status == 200 and self.error is None


def _read_body(response, limit, deadline):
    """Read at most one extra byte, rejecting premature EOF and slow trickles."""
    if hasattr(response, "read1"):
        body = bytearray()
        while len(body) <= limit and not response.isclosed():
            remaining = deadline - monotonic()
            if remaining <= 0:
                raise TimeoutError
            sock = getattr(getattr(getattr(response, "fp", None), "raw", None), "_sock", None)
            if sock is not None:
                sock.settimeout(remaining)
            chunk = response.read1(min(65536, limit + 1 - len(body)))
            if not chunk:
                break
            body.extend(chunk)
    else:
        body = response.read(limit + 1)
    if monotonic() > deadline:
        raise TimeoutError
    missing = getattr(response, "length", None)
    if len(body) <= limit and type(missing) is int and missing > 0:
        raise IncompleteRead(b"", missing)
    return bytes(body)


def _read_document(url, opener, timeout, max_bytes):
    """Return bytes for a completed read (including expired links), None on failure."""
    limit = min(max_bytes, PREVIEW_LIMIT)
    try:
        timeout = min(timeout, 10)
        deadline = monotonic() + timeout
        with opener(Request(url, headers=HEADERS), timeout=timeout) as response:
            if response.status == 410:
                return b""
            if response.status == 200:
                data = _read_body(response, limit, deadline)
                if len(data) <= limit and not data.lstrip().startswith(b"<"):
                    return data
    except HTTPError as error:
        error.close()
        if error.code == 410:
            return b""
    except (HTTPException, OSError):
        pass
    return None


def _fetch_entry(source, *, opener, timeout, max_bytes, max_attempts, backoff, sleep_fn, documents):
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
        max_bytes = min(max_bytes, PREVIEW_LIMIT)
    last_status = None
    last_error = "network_error"
    for attempt in range(1, max_attempts + 1):
        request = Request(entry["url"], headers=HEADERS)
        try:
            deadline = monotonic() + timeout
            with opener(request, timeout=timeout) as response:
                status = getattr(response, "status", None)
                if type(status) is not int:
                    status = response.getcode()
                last_status = status
                if status == 200:
                    body = _read_body(response, max_bytes, deadline)
                    if len(body) > max_bytes:
                        return FetchResult(entry["label"], entry["url"], status,
                                           attempt, error="body_too_large")
                    linked = ()
                    documents_failed = False
                    if channel:
                        preview = parse_preview(body, channel)
                        body = preview.direct
                        linked, documents_failed = documents(preview.subscriptions)
                        if not body and not linked:
                            reason = "document_error" if documents_failed else "no_recent_nodes"
                            return FetchResult(entry["label"], entry["url"], status, attempt,
                                               error=reason, documents_failed=documents_failed)
                    return FetchResult(entry["label"], entry["url"], status,
                                       attempt, body=body, documents=linked, documents_failed=documents_failed)
                last_error = f"http_{status}" if type(status) is int else "http_error"
        except HTTPError as error:
            last_status = error.code
            last_error = f"http_{error.code}"
            error.close()
        except (HTTPException, OSError):
            last_status = None
            last_error = "network_error"

        if not should_retry_status(last_status, attempt, max_attempts):
            break
        sleep_fn(backoff)

    return FetchResult(entry["label"], entry["url"], last_status,
                       min(attempt, max_attempts), error=last_error)


def fetch_one(source, *, opener=_OPEN, timeout=DEFAULT_TIMEOUT,
              max_bytes=DEFAULT_MAX_BYTES, max_attempts=2, backoff=0.25,
              sleep_fn=sleep):
    """Read a single catalog entry including public documents from its latest posts."""
    return fetch_many([source], opener=opener, workers=1, timeout=timeout, max_bytes=max_bytes,
                      max_attempts=max_attempts, backoff=backoff, sleep_fn=sleep_fn)[0]


def fetch_many(sources=None, *, opener=_OPEN, workers=MAX_WORKERS,
               timeout=DEFAULT_TIMEOUT, max_bytes=DEFAULT_MAX_BYTES,
               max_attempts=2, backoff=0.25, sleep_fn=sleep):
    """Fetch unique sources in parallel, preserving catalog order."""
    entries = load_sources() if sources is None else unique_sources(sources)
    if not entries:
        return []
    if type(workers) is not int or workers < 1:
        raise ValueError("workers must be a positive integer")
    pending = {}
    lock = Lock()
    with ThreadPoolExecutor(max_workers=min(workers, 2)) as linked:
        def documents(urls):
            with lock:
                for url in urls:
                    if url not in pending:
                        pending[url] = linked.submit(_read_document, url, opener, timeout, max_bytes)
                jobs = [pending[url] for url in urls]
            results = [job.result() for job in jobs]
            return tuple(data for data in results if data), None in results

        run = partial(_fetch_entry, opener=opener, timeout=timeout, max_bytes=max_bytes,
                      max_attempts=max_attempts, backoff=backoff, sleep_fn=sleep_fn, documents=documents)
        with ThreadPoolExecutor(max_workers=min(workers, MAX_WORKERS, len(entries))) as pool:
            return list(pool.map(run, entries))


def load_sources():
    """Return the validated checked-in catalog."""
    from feed_policy import load_feed_catalog
    return load_feed_catalog()
