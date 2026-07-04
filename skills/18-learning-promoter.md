# 18 — Learning Promoter

Trigger: LEARN — after every episode locks and at season end.

## Mine (inputs)

`retake-ledger.jsonl` (failure classes + what fix finally passed) ·
`production-ledger.jsonl` (cost/attempt rates per prompt pattern) · QC reports
(recurring reject reasons) · the episode's accepted prompts (what worked first try).

## Promote a lesson ONLY if it changes one of

1. a future prompt (pattern into skill 09/05/08),
2. a QC rule (new instant-reject or check into skill 14 / qc schema),
3. a tool command (adapter update from observed live behavior),
4. an acceptance gate (new mechanical check into checks/).

Everything else is a vibe. Vibes are not promoted.

## Where lessons land

- Product-level (applies to every future series): edit the skill file in
  `skills/` directly + one dated line in `ledgers/learning-ledger.md` with the
  evidence pointer (ledger row / QC report path).
- Series-level (this world only): `series/<slug>/14-learning/retrospective.md`
  - instance skill override in `02-skills/` if it must bind writers.
- Style bible updates ONLY if an accepted output proves a better rule — the
  bible follows evidence, never the reverse.

## Also write

- `continuation-prompts.md`: the exact prompt seeds CONTINUE will use (voice of
  the series, proven prompt patterns, current ledger state summary).
- `do_not_repeat` list: failure classes with ≥2 occurrences, phrased as bans a
  writer/prompt-engineer can obey mechanically.

## Hygiene

A lesson without an evidence pointer is deleted on sight. Contradicting lessons
resolve by recency of evidence, and the loser is struck through, not erased —
the history of being wrong is itself a lesson.
