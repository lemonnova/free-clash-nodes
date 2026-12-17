# Public feed pool helpers

This directory keeps a small, portable reference implementation for public-feed intake checks.

The code validates feed URLs, canonicalizes public IP literals, rejects local or malformed hosts, removes duplicate source URLs, and describes when a transient HTTP request may be retried. It makes no network requests and does not store or publish node configurations.

The catalog contains eight additional public feed URLs checked on 2026-12-17. Upstream content, availability, and terms can change. Review each source before use. Repositories with an explicit personal-education-only notice are omitted.

These helpers check host syntax and IP scope. They do not establish DNS reachability, node availability, or service quality. A caller must still parse each feed, test candidates, and apply its own publication checks.

## Run the offline tests

    python -m unittest discover -s tools/pool -v

The tests use only synthetic values and reserved example domains. No feed is contacted.
