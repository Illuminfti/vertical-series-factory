# Infinite Idol — Adoption Bridge

Adopted root: `/home/ubuntu/infinite-idol-series/` (native layout preserved; NO
files moved — the production is mid-flight and its scripts are proven). This
bridge maps the native pipeline onto the factory contract. The factory is the
operating surface going forward (owner ruling 2026-07-04): PRODUCE/QC/PACKAGE
run through factory commands, which drive the native scripts below.

## State mapping

| Factory concept               | Native source of truth                                                                                                                                                                                                                                          |
| ----------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| series manifest / clip states | `pipeline/episodes.json` via `pipeline/manifest.py` (flock single-writer — keep using it; do NOT double-write)                                                                                                                                                  |
| continuity ledger             | `research/adaptation-bible.md` + `characters/DESIGN-CANON.md` (owner fiat log)                                                                                                                                                                                  |
| series bible / style bible    | `season/beat-sheet.md` (structure = law) + `WEEB-DOCTRINE.md`                                                                                                                                                                                                   |
| season slate                  | `season/beat-sheet.md` (48 eps, G1 APPROVED 2026-07-03)                                                                                                                                                                                                         |
| scripts                       | `scripts/epNN.md` (48/48, linted, weeb-passed)                                                                                                                                                                                                                  |
| storyboards                   | `storyboards/epNN/` — strategy B (owner ruling 2026-07-06): per-clip 12-panel board sheets (`*-board-v*.png`) rendered from `BOARD PROMPT` script blocks by `generate_boardsheets.py`; strategy-A start frames archived under `storyboards/archive/strategy-a/` |
| QC standard                   | `storyboards/QC-STANDARD.md` + `QC-DISPATCH-SPEC.md`                                                                                                                                                                                                            |
| production plan / budget      | `pipeline/PLAN.md` §9 (P10 tiers; budget cap $1700; live price table supersedes on token day)                                                                                                                                                                   |
| audio                         | `audio/voice-casting.md`, `voice-locks.json`, `music-plan.md`                                                                                                                                                                                                   |

## Command mapping (factory → native)

- `vsf status/next --series infinite-idol` → reads `pipeline/episodes.json` summary (wired, live).
- **PRODUCE** → per `pipeline/PLAN.md`: CLI upgrade → auth → @Element registration
  (Cinema Studio) → batch clip gen conditioned on board sheets + char ref packs
  (+ dialogue audio refs once voices are cast) via skill 12 +
  `adapters/higgsfield-cli.md`. The G2 A/B pilot was WAIVED by owner ruling
  2026-07-06 (strategy B committed; deviation logged) — first batch is ep01 and
  doubles as the B-conditioning shakedown. State transitions recorded via
  `manifest.py set-state` (native) — factory production-ledger rows appended in
  parallel for cross-series learning.
- **QC** → `storyboards/run_qc.sh` pattern + skill 14; rejects-waveN.json grammar
  is identical (the factory inherited it from here).
- **PACKAGE** → skill 13 (ffmpeg assembly per PLAN stages) + skill 17 drafts.
- **LEARN** → II lessons promote into the PRODUCT skills — this instance is the
  factory's teacher; its field notes seeded skills 08/09/12/14.

## Gates

- Gate A: **approved pre-factory** (G1 2026-07-03 — beat sheet + design canon +
  cast sheets; evidence: `characters/DESIGN-CANON.md` gate log).
- Gate B: **blocked** — CLI v0.1.40 < required v0.2.1; unauthenticated; ~2.68
  credits. Unblocks token day ~2026-07-16: upgrade CLI → `! higgsfield auth login`
  → live cost preflight vs PLAN §9 tiers → ep01 strategy-B shakedown → batch.
- Gate C: draft-only, as everywhere.

## Do-not rules

- Never bypass `manifest.py` for clip state (single-writer invariant).
- `season/beat-sheet.md` structure is law post-G1; changes are owner gates.
- DESIGN-CANON rulings override the adaptation bible (seifuku lock, LN look
  BANNED from generation, operatives/Bea voice-first pending R2).
