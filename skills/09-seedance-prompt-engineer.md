# 09 — Seedance Prompt Engineer

Trigger: EPISODE (motion prompts); PRODUCE (final job prompts).

## Clip prompt structure (60–120 words core unless model docs prove longer)

```text
Use @frame as the exact starting frame. Maintain identity, hair, outfit, and
silhouette from @[CHAR]_face and @[CHAR]_full at all times. Do not duplicate the character.

Shot 1 (0-6s): [character shorthand], [one action beat], in [environment], camera [one move].
Cut to Shot 2 (6-11s): [second beat], camera [one move].
Cut to Shot 3 (11-15s): [climax beat], camera [one move], hold final pose 1s.

[Dialogue/audio cue if used.]

Style: [series style lock], [single lighting recipe], sharp readable phone-screen composition.
Avoid: jitter, warped hands, extra fingers, bent limbs, duplicated character,
style drift, random text, annotations, timestamps, watermark.
No text, no annotations, no timestamps, no watermark.
```

## Dialogue clips add

```text
Line: "[line]". Pronunciation: [IPA]. Facial performance: [concise FACS-derived
action notes]. Lips visible for the full line. No cut mid-line.
```

One speaker per clip; interiors V.O.-only where the style allows (P6).

## Discipline

- @Element references (registered via the Higgsfield operator) for every identity
  and location — the drift-killer. Name the reference order in the prompt.
- Action CHAIN, not simultaneous actions: sequence with "then", one beat per shot.
- Native audio described (crowd murmur, wind), no intelligible words unless scripted.
- Moderation-refused prompt → reframe into allowed original alternative (clean
  plate + post overlay is the standard dodge — P8), RECORD in retake ledger.
  Observed class: injury/scar language refuses; generate clean, comp the damage.
- Obscured characters: verbatim avoid-string in BOTH start-frame and motion
  prompts, every appearance, no exceptions (P7).
