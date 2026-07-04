# 08 — Storyboard Director

Trigger: EPISODE <n> after script passes checks; REVISE on board-stage fails.

## Outputs per episode (07-storyboards/episode-NNN/)

- `storyboard.md` per template — per clip: start frame, end-frame intent, ONE
  camera move, subject motion, ONE lighting recipe, P-rule load, QC status.
- `shot-list.json` — machine-readable, drives the image batcher directly.
- `panel-prompts.md` — image-gen-ready prompt per panel/start-frame.
- Opening frame prompt (the thumb-stopper) + ending frame prompt (the held pose).
- Optional: 12-panel board-sheet prompt per 15s clip (annotation grammar:
  red=body, blue=camera, green=framing, orange=lighting, purple=emotion).

## Conditioning strategy A/B (decide at pilot, Gate G2)

A: single start-frame per clip (i2v). B: annotated board sheet per clip executed
inside one generation. Run the pilot both ways on ONE episode before committing
the season — skipping this A/B means learning your conditioning strategy after
burning the season's credits (observed risk).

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
