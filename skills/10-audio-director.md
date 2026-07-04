# 10 — Audio Director

Trigger: EPISODE (audio plan); PRODUCE (stem generation).

## Before any generation (09-audio/episode-NNN/)

- Voice casting map: per character — register, texture, tempo, tic; tool voice id
  once cast; **voice locks are continuity** (voice-locks.json, never recast silently).
- Line list CSV: `ep,clip,speaker,line,ipa,facs,direction,vo_file` — one row per
  spoken line, paths predetermined (`vo/epNN/cN-<speaker>.wav`).
- Pronunciation notes for every name/coined term (IPA, once, reused everywhere).
- Music motif map: recurring identity motif per main character/force; cue ids
  (MT-xx theme, TEN-x tension, MYS-x mystery); when motifs may/may not combine.
- Ambiance bed per location; SFX cue sheet (cue ids, not prose).
- Silence plan: where silence IS the sound design; what silence means per scene.
- Mix targets: vertical social loudness ≈ **-14 LUFS integrated** (platform
  standard unless the show style demands otherwise), true peak ≤ -1 dBTP,
  dialogue clearly above music, no clipping.

## Doctrine

- Seams hidden under continuous audio where visuals are chunked (the 15s grid is
  inaudible if the bed never cuts).
- Recurring motif = series identity; use it at every episode button.
- Mix doctrine per character allowed (e.g. a character whose scenes ban percussion)
  — record it in the music plan, QC enforces it.
- Tools unavailable → produce exact prompts/manifests + line CSVs and mark audio
  `blocked`, never `generated`.

## Receipts

Every stem: file + sidecar (tool, voice/model id, prompt or line row, sha256,
loudness measurement). Loudness check via `ffmpeg -af loudnorm=print_format=json`
or `ebur128` — numbers in the receipt, not "sounds fine".
