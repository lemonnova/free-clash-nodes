# Public feed pool helpers

This directory keeps a small, portable reference implementation for public-feed intake checks.

The code validates feed URLs, canonicalizes public IP literals, rejects local or malformed hosts, and fetches catalog entries concurrently with one bounded retry for transient failures. Each batch keeps its payloads in memory.

The catalog includes 17 raw GitHub files and 14 public Telegram channels. Two catalog entries read only Hysteria2 or AnyTLS to complement the rest of the pool. The parser reads each preview once and accepts posts from the past 72 hours. `FetchResult.body` holds the raw GitHub file or the standalone share lines from a channel. `FetchResult.documents` holds the linked subscription files as separate byte strings. Parse each file independently because their formats can differ.

Channel names match case-insensitively. The parser accepts up to 16 public subscription paths per preview on nodebuf.com, zhuhai.uk and pastee.dev. It rejects query strings and redirects. Two workers fetch linked files of up to 4 MiB each. Reposts and client variants of one Nodebuf share use a single download per batch.

To look for additional channels, pass the display names of distinct public nodes to `telegram_feeds.suggest_channels(labels, excluded=known_channels)`. The function ranks repeated channel credits and returns up to 16 candidates for preview checks. Each suggestion needs at least three mentions.

For rotating checks, `telegram_feeds.discovery_page(labels, known_channels, last_checked=history)` returns channel names and the total number of pages. The history maps lowercase channel names to positive day numbers from `date.toordinal()`. Check new names first, then the least recently checked names. Supply `page=2` to inspect the next batch using the same history. The caller stores the dates of completed checks.

Treat the returned rows as candidates. The published daily pool requires a 204 response from `https://www.google.com/generate_204` and an accessible Google homepage through each node. It excludes failed or untested rows before generating the regional selectors and all URI formats. Gemini has additional page and stability checks.

## Telegram quick scan

Run from the repository root with Python 3.10 or later and PyYAML.

    python -m pip install PyYAML
    python tools/pool/telegram_quick_scan.py
    python tools/pool/telegram_quick_scan.py --discover --fresh

The default scan reads the catalog's public Telegram channels. Pass space-separated channel names to select a subset. The command prints JSON counts and caches the summary for three minutes in `~/.cache/free-clash-nodes/`. Use `--fresh` for a new scan.

The baseline is the checked-out `clash.yaml`. With `--discover`, the scanner also reads the public GitHub feeds in the catalog, adds them to the baseline, and checks up to 16 additional channels identified from repeated credits. Use `--discover --page 2` when `discovery_pages` shows another batch.

- `all_unique_endpoints` counts distinct Telegram candidates across the selected and discovered channels.
- `new_vs_baseline` counts candidates missing from the baseline. Check `catalog_feeds_failed` for partial coverage.
- `new_from_discovery_only` also excludes candidates already in the selected channels. Each new endpoint is credited to its first discovered channel.

The command reads public posts and subscription documents. Connection, Google, and speed checks run separately during publication.

## Run the offline tests

    python -m unittest discover -s tools/pool -v

The tests use synthetic responses and reserved example domains. No feed is contacted.
