# Adapter — Audio Generation (VO / music / SFX)

## VO — ElevenLabs (primary)

- Status 2026-07-04: **key pending** (imminent per II plan). Until live: produce
  line CSVs + casting map + file-path contract, mark `blocked`.
- Contract: one voice id per character locked in `voice-locks.json` (recasting is
  a continuity break = owner gate). Per line: text + IPA guidance where the tool
  supports it; output `vo/epNN/cN-<speaker>.wav`; sidecar with voice id, model,
  settings, sha256.
- Batch by episode; loudness-normalize stems to the mix plan, not at the tool.

## Music — Suno (subscription lane)

- Motif-driven: generate per cue id (MT/TEN/MYS taxonomy), not per episode —
  motifs are reused and recut; a per-episode one-off score breaks identity.
- Keep instrumental stems separable where possible (mix doctrine may ban a layer
  around specific characters). Provenance receipt per track (prompt, model,
  license note) — required before any public post.
- No verified API automation path yet → treat as operator-assisted generation;
  manifests first, browser lane second. Record whichever path actually ran.

## SFX

- Library-first (licensed packs / freesound-CC0 with license receipt); generate
  only what the library can't provide. Cue ids from sound-design-cues.json.

## Mix / verification (deterministic)

- ffmpeg: `-af loudnorm=I=-14:TP=-1` two-pass for the -14 LUFS / -1 dBTP target;
  `ebur128` measurement into the episode's final-receipt.json.
- Audio QC: dialogue above music, no clipping, sync vs IPA cue points, silence
  where the silence plan says silence.
- Never claim `generated` without the file + probe; tools down = `blocked` with
  the exact missing dependency named.
