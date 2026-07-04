# Adapter — Image Generation (references, storyboards, thumbnails)

Primary: **gpt-image-2 via the codex-subscription responses API** — $0 on the
ChatGPT Pro OAuth token. Working prior art (auth pattern + batcher):
`~/infinite-idol-series/characters/reference-sheets/generate_cast_sheets.py` and
`~/infinite-idol-series/storyboards/generate_storyboards.py`; generator seed:
`~/ika-merch/gen.py`.

## Contract

- Auth: `~/.codex/auth.json` bearer + account-id header (pattern in the scripts
  above). Token dies ~10 days; self-heals via `~/.codex` import (bar-engine
  lesson) — probe before batch, re-import on 401.
- Sizes: 1536×1024 sheets, 1024×1536 vertical frames. jobs=4 parallel;
  ~70–200s/image. Verify returned dimensions numerically — aspect drift observed.
- Up to 4 reference images per generation; order them and NAME the order in the
  prompt ("Image 1 = the approved face sheet…").
- Idempotent batching: skip existing outputs; versioned filenames (-v1, -v2);
  meta sidecar per asset (sha256, refs used, qc field); run-report JSON per batch.
- Contact sheet per 12 assets before any per-asset review.
- Moderation: gym/swimwear/suggestive refusals observed on gpt-image-2 — keep
  doctrine generation-survivable (skill 03); reframe + record on refusal.

## Regen loop

`--regen` mode takes `rejects-waveN.json` and appends CRITICAL CORRECTIONS to the
original prompt (exact grammar in skill 14). Max 3 versions then owner escalation.

## Fallback

Higgsfield image models (same CLI, costs credits) or `baoyu-imagine` backends —
only if the codex lane is dead AND the batch is signoff-approved for spend.
