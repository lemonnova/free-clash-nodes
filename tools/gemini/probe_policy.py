"""Offline decisions for web checks and a bounded last prescreen pass."""

from collections.abc import Mapping
from datetime import datetime, timedelta
from urllib.parse import urlsplit


STAGES = ("rtt", "tunnel", "identity", "google", "business", "web", "gstatic",
          "speed", "keepalive", "final_web")
CHALLENGES = (b"unusual traffic", b"<title>just a moment", b'id="captcha-form"',
              b"our systems have detected", b"<title>before you continue", b"google.com/sorry/index")


def _verification_redirect(location):
    if not isinstance(location, str) or not location:
        return False
    try:
        target = urlsplit(location)
        if target.scheme not in ('', 'http', 'https') or target.username is not None:
            return False
        if target.port not in (None, 80, 443):
            return False
    except ValueError:
        return False
    if target.hostname == 'consent.google.com':
        return True
    relative = not target.scheme and not target.netloc and not location.startswith('//')
    if not relative and target.hostname not in ('google.com', 'www.google.com', 'gemini.google.com'):
        return False
    path = target.path.lower()
    return path == '/sorry' or path.startswith('/sorry/')


def classify_web_response(status, body=b"", location=""):
    """Classify a GET response without retaining its content or redirect URL."""
    page = body[:65536].lower()
    redirect = 300 <= status < 400
    if _verification_redirect(location) or any(marker in page for marker in CHALLENGES):
        reason = "challenge"
    elif redirect:
        reason = "redirect"
    elif status != 200:
        reason = f"http_{status}" if status else "unreachable"
    elif b"<html" not in page or b"gemini" not in page:
        reason = "not_app"
    else:
        reason = ""
    return {"ok": not reason, "status": status, "reason": reason}


def should_retry_web_probe(result, attempt, max_attempts=2):
    """Allow at most one more GET. The caller also enforces the time budget."""
    if not isinstance(result, Mapping) or attempt != 1 or max_attempts < 2:
        return False
    status = result.get("status")
    return (result.get("ok") is False and type(status) is int
            and status in (0, 502, 503, 504) and result.get("reason") != "challenge")


def _matches(node, identity):
    if not isinstance(node, Mapping) or not isinstance(node.get("proxy"), Mapping):
        return False
    ident = node.get("id")
    return isinstance(ident, str) and bool(ident) and identity(node["proxy"]) == ident


def _confirmed(row):
    if not isinstance(row, Mapping) or row.get("verdict") not in ("S", "A"):
        return False
    if any(isinstance(row.get(k), Mapping) and row[k].get("skipped") for k in STAGES):
        return False
    return all(isinstance(row.get(k), Mapping) and row[k].get("ok") is True
               for k in ("web", "final_web"))


def select_late_retry_candidates(nodes, dead, history, protected_ids, *, now, identity, limit=4):
    """Return candidates for full verification, newest successful report first.

    Each history item is a (datetime, records) pair. Use one time zone for all
    timestamps. Supply the same configuration identity function used at intake.
    """
    protected = set(protected_ids)
    wanted = {n["id"]: n for n in nodes if _matches(n, identity) and n["id"] in protected
              and dead.get(n["id"]) == "prescreen_failed_twice"}
    if not wanted or limit <= 0:
        return []
    recent = [(at, rows) for at, rows in history if isinstance(at, datetime)
              and now - timedelta(hours=24) <= at < now and isinstance(rows, (list, tuple))]
    selected = []
    for _, rows in sorted(recent, key=lambda pair: pair[0], reverse=True):
        for row in rows:
            if not _confirmed(row):
                continue
            ident = row.get("id")
            if isinstance(ident, str) and ident in wanted:
                selected.append(wanted.pop(ident))
                if len(selected) >= min(limit, 4) or not wanted:
                    return selected
    return selected


def confirmed_invalid_ids(nodes, recent_invalid, protected_ids, *, identity, is_invalid):
    """Confirm individual parse errors from the two latest reliable batches.

    Pass only the invalid IDs from each batch. Missing or ambiguous evidence
    leaves the configuration in the normal validation path.
    """
    if len(recent_invalid) != 2 or not all(isinstance(batch, (set, frozenset))
                                           for batch in recent_invalid):
        return set()
    suspects = (recent_invalid[0] & recent_invalid[1]).difference(protected_ids)
    matches = [n for n in nodes if _matches(n, identity) and n["id"] in suspects]
    if not matches or len(matches) == len(nodes):
        return set()
    confirmed = set()
    for node in matches:
        try:
            verdict = is_invalid(node["proxy"])
        except Exception:
            break  # A validator failure says nothing about the other entries.
        if verdict is True:
            confirmed.add(node["id"])
    return confirmed
