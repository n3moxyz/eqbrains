# Public-Safety Contract

This repository is a build blueprint, not an export of a private agent runtime.

## Never commit

- API keys, bearer tokens, cookies, OAuth refresh tokens, private keys, or session IDs.
- Local absolute paths, machine usernames, chat IDs, phone numbers, private group names, or delivery routing.
- Personal portfolio holdings, P&L, allocations, or private watchlists tied to a named person.
- Private deal pipeline data, confidential decks, screenshots, transcripts, or message exports.
- Internal production bot configuration.

## Use placeholders

Use `{{MARKET_DATA_PROVIDER}}`, `{{DELIVERY_CHANNEL_ID}}`, `{{X_API_KEY}}`, `{{PRIVATE_CONTEXT}}`, and `[REDACTED]` for private deployment details.

## Pre-push check

```bash
python3 scripts/validate_public_safe.py .
```
