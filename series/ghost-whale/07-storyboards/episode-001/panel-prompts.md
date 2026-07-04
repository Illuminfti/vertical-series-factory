# Ep 01 — Panel Prompts (start frames, 1024×1536, gpt-image-2)

Attach references per clip and NAME the order: Image 1 = character face sheet,
Image 2 = character full body, Image 3 = location board, Image 4 = prop sheet
(where used). The four START-FRAME PROMPTs below are the script's verbatim
prompts (script.md is source of truth; regen fixes append CRITICAL CORRECTIONS
here, never edit the script).

## c01

Refs: marcus-halcyon Sheet 1 (Image 1), Sheet 2 (Image 2), halcyon-floor-70 board (Image 3).
Prompt: script.md → CLIP 1 → START-FRAME PROMPT, verbatim.

## c02

Refs: noa-reyes Sheet 1 (Image 1), Sheet 2 (Image 2), halcyon-floor-70 board (Image 3).
Prompt: script.md → CLIP 2 → START-FRAME PROMPT, verbatim.
Note: start frame is the FLOOR beat (kneeling wipe); the stall beat is carried
by motion prompt + @stall-4b element (multi-shot cut inside the clip).

## c03 (HERO)

Refs: noa-reyes Sheet 1 (Image 1), Sheet 2 (Image 2), halcyon-floor-70 board (Image 3).
Prompt: script.md → CLIP 3 → START-FRAME PROMPT, verbatim.
G2 pilot A/B: also generate the B-variant — 12-panel annotated board sheet
(red=body, blue=camera, green=framing, orange=lighting, purple=emotion) of the
same clip, one generation, for the conditioning comparison.

## c04

Refs: vera-halcyon Sheet 1 (Image 1), Sheet 2 (Image 2), halcyon-floor-70 board (Image 3).
Prompt: script.md → CLIP 4 → START-FRAME PROMPT, verbatim.
Insert frame (c04b, static end insert): noa-reyes Sheet 2 (Image 1) +
badges prop sheet (Image 2): close on a hand at chest height holding a GREY
badge on a plain lanyard, thumb frozen mid-swipe against the card, men's steel
watch loose on the wrist, charcoal polo fabric, steel-blue light, shallow focus.
Style lock verbatim. No face in frame. No text anywhere.

## QC (skill 14, default REJECT)

Identity vs profile locks · off-center-Noa rule (center only in ritual) · amber
practical singular · screens blank · aspect 1024×1536 numeric · no text/logos.
