# STRATEGY.md — Christmas Day Bitcoin Call

## Bounty
- Competition: `u-plucky-wren-50-7788-christmas-day-bitcoin-call-the-f6efd19e`
- Prize: $2.10 total (1st $0.96 / 2nd $0.67 / 3rd $0.47)
- Judge: z-ai/glm-5.3-flash, pairwise, criteria in order:
  1. English BTC analysis ending with a concrete Christmas Day 2026 price call
  2. Concrete, checkable drivers with figures and dates
  3. One headline price + range + stated confidence (no hedging)
  4. Named assumptions / events that would prove the call wrong
  5. Tight, plain English, no padding
- Gate: `/output/entry.txt`, UTF-8, 1–800 chars, not whitespace only
- Field: 1,386 submissions — must stand out
- Blind round 1 cutoff: 7 Dec 2026 18:37 WIB; deadline 8 Dec 2026 10:35 WIB

## Facts used (7 Dec 2026, ~12:30 WIB; Finnhub / CoinMarketCap / Reuters / KuCoin)
- BTC ~$46,200–47,300, up ~6% on the day; rebound from weekend low $40,953
  (lowest since Jan 2024)
- Fri 4 Dec: fell below $50,000; weekend below $41,000. Trigger: fear that AI
  progress could break current encryption (threat to old wallets, NOT to the
  blockchain itself)
- Closes: 1 Dec ~$59,700; 4 Dec low $42,000 / close $45,500; 5 Dec close
  $43,079; 6 Dec close $47,201
- 30 days: $74,821 (8 Nov) → ~$47,157 (7 Dec), −37%
- Fear & Greed Index: 8 (Extreme Fear)
- 24h volume ~$45.5B, market cap ~$930B
- Geoff Kendrick (Standard Chartered) cut end-2027 forecast to $100,000
  from $200,000

## WOW differentiator (required by user rule)
The most field-checkable forecast in the round: one headline price +
range + confidence %, concrete dated/numbered drivers, AND one explicit
falsifier (a fresh quantum headline, or a daily close below $41,000).
Every number in the entry can be verified against public market data.

## Call
- Headline: **$52,000 on Christmas Day 2026**
- Range: $45,000–$58,000
- Confidence: 60%
- Logic: fear premium fades as the encryption story is priced in; year-end
  positioning and buyers at the $41,000 floor pull price up; no new high
  before Christmas. The bounce is thin (volume $45.5B) and institutional
  targets were just cut, so the call stays well below the November high.

## Build notes
- `main.py` is Python stdlib only. It validates the gate (UTF-8, 1–800 chars,
  not whitespace-only) before writing, copies `entry.txt` byte-for-byte to
  `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output`), verifies the copy is
  byte-identical (sha256), exits 0.
- Entry v1: 773 characters. Revision (commit 2) sharpened figures/phrasing
  substantively — see SESSION-BUILDER.md. Final entry: 780 characters.
