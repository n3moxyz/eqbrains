# EqBrains

EqBrains is a public-equity research agent blueprint. It turns a ticker, thesis, event, or pair-trade idea into a structured investment decision: **ENTER / WAIT / PASS**.

It is public-safe: no private portfolio, credentials, chat IDs, local paths, or runtime configuration.

## Core question

> What has to happen to numbers, multiples, flows, or catalysts for this stock to move?

## Repository map

- `docs/IMPLEMENTATION_SPEC.md` — build blueprint.
- `docs/OUTPUT_CONTRACT.md` — required memo structure.
- `docs/DATA_SOURCES.md` — source hierarchy and data minimums.
- `docs/JUDGE_RUBRIC.md` — quality scoring loop.
- `templates/eqbrains_prompt.md` — reusable agent prompt.
- `examples/sample_output.md` — synthetic example.
- `scripts/validate_public_safe.py` — conservative safety scanner.

## Non-goals

- Not personalised financial advice.
- Not a portfolio allocator.
- Not a private data export.
