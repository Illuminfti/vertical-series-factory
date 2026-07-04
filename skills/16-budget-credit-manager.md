# 16 — Budget & Credit Manager

Trigger: SIGNOFF (estimate); PRODUCE (live enforcement).

## Track (in SIGNOFF_PACKET + production-ledger rows)

planned clips (true count after recut discipline — replayed masters generate
once) · cost per clip from LIVE `generate cost` preflight, never memory ·
available credits (live account status) · approved spend (Gate A scope) · actual
spend as observed · retry budget (30–50% headroom on volume, dedicated reroll
reserve on hero clips) · stop thresholds.

## Hard rules

- **No batch starts that cannot complete inside approved budget** — chunk to a
  smaller approved batch instead. Half-generated batches are pure waste.
- Tier split (P10): hero clips (act peaks, reveal masters) std/1080p with retry
  headroom; volume clips fast/720p; named fallback model for outages.
- Insufficient credits mid-batch = HARD STOP + exact shortfall report; never
  silently downgrade tier to squeeze inside a budget (that's a quality decision
  = owner's).
- Retries beyond the ladder (3×) are not free money — an asset burning >3
  attempts escalates with its retake history instead of retry #4.
- Cost `unknown` at signoff is allowed ONLY with the exact reason (auth dead,
  price table not live) and a binding cap the owner approves against.

## Report shape

Every PRODUCE batch ends with: planned N / generated N / retried N / rejected N ·
credits before → after · cost per accepted clip · projection for remaining season
at observed rates (feeds the next signoff or a re-chunk decision).
