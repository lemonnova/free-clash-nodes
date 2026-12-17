# Public feed pool helpers

This directory keeps a small, portable reference implementation for public-feed intake checks.

The code validates feed URLs, canonicalizes public IP literals, rejects local or malformed hosts, removes duplicate source URLs, and fetches sources concurrently with one bounded retry for transient failures. It does not store or publish node configurations.

The catalog contains eight additional public feed URLs checked on 2026-12-17. Upstream content, availability, and terms can change. Review each source before use. Repositories with an explicit personal-education-only notice are omitted.

These helpers check host syntax and IP scope. They do not establish DNS reachability, node availability, or service quality. A caller must still parse each feed, test candidates, and apply its own publication checks.

## Run the offline tests

    python -m unittest discover -s tools/pool -v

The tests use synthetic responses and reserved example domains. No feed is contacted.
