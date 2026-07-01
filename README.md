# EqBrains

EqBrains is a public-equity research agent blueprint. It turns a ticker, thesis, event, or pair-trade idea into a structured investment decision: **ENTER / WAIT / PASS**.

It is public-safe: no private portfolio, credentials, chat IDs, local paths, or runtime configuration.

## Core question

> What has to happen to numbers, multiples, flows, or catalysts for this stock to move?

## How this improves decisions

EqBrains is designed to stop an agent from producing generic stock commentary. It forces every public-equity idea through evidence -> structure -> judgement -> action/invalidation.

The workflow helps the user make better decisions by forcing the memo to answer:

- **Is this a good stock setup, not just a good company?** Business quality is separated from valuation, expectations, and timing.
- **What is priced in?** The valuation lens checks whether the thesis is already reflected in multiples or expectations.
- **What changes the numbers?** Earnings revisions, guidance, margins, and estimates are treated as movement drivers, not background colour.
- **What is the catalyst path?** The output must identify what can make the market care now.
- **Who is on the other side?** Positioning, flows, ownership, and market structure are checked so the user does not ignore crowdedness or liquidity.
- **What would prove the idea wrong?** Every verdict needs risk, invalidation, and trade construction.

A useful EqBrains output should leave the user with a clear **ENTER / WAIT / PASS** view, the evidence behind it, the level or event that changes the view, and the reason not to act if the setup is not ready.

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
