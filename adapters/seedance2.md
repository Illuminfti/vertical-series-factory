# Adapter — Seedance 2.0 (generation model)

Authoritative dossier: `~/infinite-idol-series/research/seedance2.md` (PROMPTING
SPEC v1) + `research/seedance2-field-notes.md` (practitioner @Elements/board/IPA
doctrine). This adapter is the factory-facing operational summary.

## Capabilities the factory exploits

- **Board-sheet conditioning (strategy B — Infinite Idol committed, owner
  ruling 2026-07-06)**: the per-clip 6-panel text-free board sheet rides as a
  @reference asset (`@board`) with its role stated in-prompt ("storyboard for
  shot order only — present all frame compositions in strict predefined
  order", per ByteDance's documented multi-panel pattern), NEVER as first
  frame. The prompt carries numbered Shot 1..6 blocks (camera + action +
  spatial change + audio; NO per-shot timing — officially unstable). Asset
  budget per call (official rec 4-5, NOT the 9-slot max): @board + headshot +
  full-body of the lead + audio. Multi-view character sheets are
  CONTRAINDICATED as refs (model reads views as multiple subjects → twins/ID
  drift; verified 2026-07-06) — build per-character headshot+full-body crop
  packs for video calls; keep >4 reference people out of any single call.
- **i2v first-frame lock** — storyboard start-frame becomes the clip's frame 0
  (conditioning strategy A — archived for II, available to new series). **FLF2V**
  first+last frame anchors — the P4/P5 contact-and-hands dodge: anchor both
  ends, model synthesizes the between.
- **Reference assets**: up to 9 images + 3 videos + 3 audio clips per generation,
  tagged in-prompt with `@` syntax — character sheets + location board + masters;
  name the order in the prompt ("Image 1 = …").
- **Multi-shot in one clip**: numbered shot blocks; official worked examples
  top out at ~6 shots per 15s (verified 2026-07-06) — treat 6 as the ceiling,
  3-6 as the working band. Board panels map 1:1 to shot blocks.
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
