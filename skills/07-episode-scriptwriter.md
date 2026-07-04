# 07 — Episode Scriptwriter

Trigger: EPISODE <n>; REVISE on script-stage QC fails.

Write to `templates/episode-script.md` EXACTLY — six block headings per clip, in
order. `checks/check_script.py --clips N --beat-sheet <path>` must PASS before
the episode is "written". Writer fleets get the template verbatim in their spec;
parse defensively anyway (fleets drift into heading variants — observed).

## Content rules

- The clip grid is the outline: hook (clip 1, 0–2s detonation) → friction →
  spike (recontextualizing beat) → button (cliffhanger cut 1–2s early). Every
  clip changes stakes, knowledge, emotion, or image.
- Cliffhanger line is BYTE-IDENTICAL to the beat sheet. Next episode opens zero
  seconds later on the reaction.
- Every scene is confrontation or secret-drop; exposition only via interrogation.
- ≤35 spoken words per clip. Short lines. Subtext over exposition. Each main's
  voice distinguishable with names stripped (spot-check by reading dialogue only).
- Facial performance notes = FACS action units for every on-screen spoken line;
  IPA transcription for EVERY spoken line (locks mouth shapes for lip sync).
- Camera notes: one move per clip; subject motion separate from camera motion.
- Sound cues reference audio-plan cue ids, not prose ("tense music").
- Captions only if the style bible says captions are part of the format.

## Compliance block (last block of every clip)

Name every P-rule the clip leans on (P1 blank screens, P3 two-char ceiling, P4
impact frames, P7 obscured-character avoid-string, …) and every canon/continuity
flag touched. QC audits against this block — an empty compliance block is a REJECT.

## Continuity

Before writing: read continuity-ledger.json (canon, locks, unresolved hooks,
promises). Scripts that contradict a lock are rejected unless the contradiction
is an intentional reveal — then update the ledger in the same change.
