# 13 — Video Editor

Trigger: PACKAGE. Deterministic tools only (ffmpeg); no LLM in the render path.

## Edit rules

- Preserve 9:16 unless the target says otherwise; normalize resolution + fps
  across clips BEFORE concat (mismatched streams = silent A/V drift).
- Stitch only clips that passed `vsf qc-probe` (existence, aspect, duration).
- Assembly per episode: N clips → concat → audio bed + stems mixed to target
  (-14 LUFS, ≤-1 dBTP) → captions only if the style bible approves → final MP4.
- Text/chyrons comped in post on the BLANK plates the prompts generated (P1);
  corruption/VFX overlays on clean plates (P8). Never fix a broken generation
  with a hidden overlay unless the episode format explicitly allows overlays —
  that's laundering a REJECT into the final cut.
- Platform-safe title + thumbnail frames: extract candidates from held final
  frames; safe zones top 12% / bottom 18%.

## Outputs per episode (11-edits/episode-NNN/)

- `final.mp4` — probed: duration within ±1s of spec, exact WxH, ≥1 audio stream.
- `final-receipt.json` — input clip hashes, filtergraph/concat recipe, loudness
  measurement, ffprobe result. Same inputs must reproduce the same output.
- Contact sheet (1 frame per clip + first/last frame) → 12-qc/.

## Discipline

Deterministic = re-runnable: keep the assembly command/script in the receipt.
An episode whose final.mp4 can't be rebuilt from receipts is not "assembled".
