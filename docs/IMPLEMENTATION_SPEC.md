# EqBrains Implementation Spec

## Trigger classification

Accept: ticker-only, user thesis, event reaction, relative-value/pair trade, basket/theme request.

Classify prompt type, setup type, timeframe, instrument, exchange/listing, and whether the task is long, short, pair, or avoid.

## Required data before verdict

- ticker, exchange, listing currency, ADR/local mapping where relevant
- latest price and timestamp
- market cap / enterprise value where available
- 1D / 5D / 1M / YTD performance
- sector/index performance
- valuation anchor: NTM P/E, EV/EBITDA, EV/sales, FCF yield, P/B, or justified substitute
- latest earnings date and next expected earnings date
- latest guidance / management commentary
- estimate-revision direction where available
- recent material news/catalyst

If price, valuation, or listing identity is missing, confidence is capped and verdict cannot be ENTER.

## Seven dimensions

1. Macro & Factor Regime
2. Business Quality & Moat
3. Earnings Revision & Fundamental Momentum
4. Valuation & Expectations
5. Catalyst Path & Reflexivity
6. Ownership, Positioning & Market Structure
7. Risk, Invalidation & Trade Construction

Each dimension needs GREEN / AMBER / RED, evidence, implication, and what would change the view.

## Verdict logic

ENTER requires a clear thesis, underwritable upside/downside, defined invalidation, medium/high data confidence, and no fatal veto.
WAIT means the setup may work but needs a better trigger, entry, revision signal, or tighter invalidation.
PASS means valuation prices the thesis, downside is too wide, evidence is weak, or no near-term condition makes it actionable.

## Fatal ENTER vetoes

- unresolved ticker/listing/currency
- no current/latest price
- no valuation anchor
- no invalidation
- low data confidence
- no mechanism for stock movement
- unresolved accounting/solvency/fraud concern
- upside/downside cannot be roughly estimated
