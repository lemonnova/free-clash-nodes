# Public feed pool helpers

This directory keeps a small, portable reference implementation for public-feed intake checks.

The code validates feed URLs, canonicalizes public IP literals, rejects local or malformed hosts, removes duplicate source URLs, and fetches sources concurrently with one bounded retry for transient failures. It does not store or publish node configurations.

The catalog includes nine raw GitHub files and four public Telegram previews. For channel previews the parser reads standalone proxy links from posts dated within the last 72 hours. It ignores external subscription links, private invitations and older messages. A preview with no recent links is reported as empty.

Treat the returned rows as candidates. The published daily pool requires a 204 response from `https://www.google.com/generate_204` and an accessible Google homepage through each node. It excludes failed or untested rows before generating the regional selectors and all URI formats. Gemini has additional page and stability checks.

## Run the offline tests

    python -m unittest discover -s tools/pool -v

The tests use synthetic responses and reserved example domains. No feed is contacted.
