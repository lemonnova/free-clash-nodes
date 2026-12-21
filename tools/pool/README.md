# Public feed pool helpers

This directory keeps a small, portable reference implementation for public-feed intake checks.

The code validates feed URLs, canonicalizes public IP literals, rejects local or malformed hosts, and fetches catalog entries concurrently with one bounded retry for transient failures. Each batch keeps its payloads in memory.

The catalog includes nine raw GitHub files and thirteen public Telegram channels. The parser reads each preview once and accepts posts from the past 72 hours. `FetchResult.body` holds the raw GitHub file or the standalone share lines from a channel. `FetchResult.documents` holds the linked subscription files as separate byte strings. Parse each file independently because their formats can differ.

Channel names match case-insensitively. The parser accepts up to 16 public subscription paths per preview on nodebuf.com, zhuhai.uk and pastee.dev. It rejects query strings and redirects. Two workers fetch linked files of up to 4 MiB each. Reposts and client variants of one Nodebuf share use a single download per batch.

To look for additional channels, pass the display names of distinct public nodes to `telegram_feeds.suggest_channels(labels, excluded=known_channels)`. The function ranks repeated channel credits and returns up to 16 candidates for preview checks. Each suggestion needs at least three mentions.

For rotating checks, `telegram_feeds.discovery_page(labels, known_channels, last_checked=history)` returns channel names and the total number of pages. The history maps lowercase channel names to positive day numbers from `date.toordinal()`. Check new names first, then the least recently checked names. Supply `page=2` to inspect the next batch using the same history. The caller stores the dates of completed checks.

Treat the returned rows as candidates. The published daily pool requires a 204 response from `https://www.google.com/generate_204` and an accessible Google homepage through each node. It excludes failed or untested rows before generating the regional selectors and all URI formats. Gemini has additional page and stability checks.

## Run the offline tests

    python -m unittest discover -s tools/pool -v

The tests use synthetic responses and reserved example domains. No feed is contacted.
