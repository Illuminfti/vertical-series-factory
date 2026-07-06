# Adapter — Seedance 2.0 (generation model)

Authoritative dossier: `~/infinite-idol-series/research/seedance2.md` (PROMPTING
SPEC v1) + `research/seedance2-field-notes.md` (practitioner @Elements/board/IPA
doctrine). This adapter is the factory-facing operational summary.

## Capabilities the factory exploits

- **Board-sheet conditioning (strategy B — Infinite Idol committed, owner
  ruling 2026-07-06)**: the per-clip 12-panel board sheet rides as a @reference
  asset (`@board`), NEVER as first frame (annotations would enter the video);
  the prompt quotes the 12 beats keyed to panel numbers; char ref pack + location
  board fill the remaining image slots. Slot budget per call: 1 board + ≤4
  identity/location refs leaves headroom inside the 9-image cap.
- **i2v first-frame lock** — storyboard start-frame becomes the clip's frame 0
  (conditioning strategy A — archived for II, available to new series). **FLF2V**
  first+last frame anchors — the P4/P5 contact-and-hands dodge: anchor both
  ends, model synthesizes the between.
- **Reference assets**: up to 9 images + 3 videos + 3 audio clips per generation,
  tagged in-prompt with `@` syntax — character sheets + location board + masters;
  name the order in the prompt ("Image 1 = …").
- **Multi-shot in one clip**: ~5 labeled shot blocks max with natural cuts —
  the factory standard is ≤3 (skill 08). Board-sheet beats are finer-grained
  than shot blocks; whether Seedance honors 12-beat density is unproven — the
  ep01 shakedown measures it.
- **Native audio**: lip-synced dialogue (IPA per line), SFX on cue. II ruling
  2026-07-06: dialogue clips attach ElevenLabs voice-locked line audio as refs
  with native audio ON (lip-sync is unfixable in post); non-dialogue clips keep
  `--generate_audio false`, music/SFX deterministic in post. BLOCKED upstream:
  voice casting not run (`voice-locks.json` voice_ids all null).
- Duration 4–15s (grid = 15s), 9:16, 720p bulk / 1080p hero.

## Prompting contract (skill 09 has the full structure)

Style lock first · @refs for every identity · action chain with "then" · one
camera move per shot block · avoid-list · verbatim no-text terminator.
60–120 word core. Dialogue adds Line/Pronunciation(IPA)/Facial performance block.

## Observed failure classes (retake-ledger taxonomy)

- Moderation: injury/scar/violence language → refusal. Dodge: clean plate + P8
  post overlay (proven: ep15-c05).
- Identity drift on photoreal > anime; strengthen @refs, split shots, FLF anchor.
- "fast"/speed wording → motion smear (P9: singles intercut, speed-ramps in post).
- Off-spec aspect returns — verify numerically every clip (`vsf qc-probe --expect 9:16`).
