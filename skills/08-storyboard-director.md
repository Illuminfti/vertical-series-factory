# 08 — Storyboard Director

Trigger: EPISODE <n> after script passes checks; REVISE on board-stage fails.

## Outputs per episode (07-storyboards/episode-NNN/)

- `storyboard.md` per template — per clip: start frame, end-frame intent, ONE
  camera move, subject motion, ONE lighting recipe, P-rule load, QC status.
- `shot-list.json` — machine-readable, drives the image batcher directly.
- `panel-prompts.md` — image-gen-ready prompt per panel/start-frame.
- Opening frame prompt (the thumb-stopper) + ending frame prompt (the held pose).
- 6-panel board-sheet prompt per 15s clip, generated as ONE portrait image:
  3x2 grid of 9:16 panels, ZERO text or markings (no numbers, arrows, tags —
  verified 2026-07-06: any text in Seedance reference images leaks into the
  video as subtitles; portrait output leaks worst). Panel order = reading
  order; ALL direction lives in the prompt's numbered shot-blocks. ~6
  beats/15s is the officially demonstrated ceiling — denser boards (12-panel)
  have no verified adherence (the one success report was refuted 0-3).

## Conditioning strategy A/B (decide at pilot, Gate G2)

A: single start-frame per clip (i2v, frame-0 lock). B: 6-panel text-free board
sheet attached as a @reference asset (NEVER as first frame — any in-image text
leaks into the video) + headshot/full-body char refs, numbered shot-blocks in
the prompt. Run the pilot both ways
on ONE episode before committing the season — skipping this A/B means learning
your conditioning strategy after burning the season's credits (observed risk).
An owner ruling may waive the pilot (Infinite Idol: B committed 2026-07-06,
pilot waived, deviation logged; ep01 batch doubles as the shakedown — promote
its result into this skill when it lands).

## Shot rules (binding)

- One camera move per shot block; separate subject motion from camera motion.
- One lighting recipe per clip.
- Max 3 shot blocks per 15s clip unless the style bible deliberately uses montage.
- End on a held pose or readable final frame (the model needs a landing).
- Contact = impact frames (solo FLF → drawn still → static aftermath), never
  continuous choreography (P4). Hands slow/deliberate or FLF-anchored (P5).
  Races/speed as singles intercut — never the word "fast" in a prompt (P9).

## Generation loop

Batch per `adapters/image-generation.md`; contact sheet per episode; brutal QC
(skill 14) with default REJECT; reject→regen with CRITICAL CORRECTIONS; max 3
versions then owner escalation. Verify aspect numerically on every asset.
