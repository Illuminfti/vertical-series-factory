# 05 — Reference Image Art Director

Trigger: CAST (after profiles lock); before any storyboard generation.

## Required prompt pack (reference-prompts.md per character/location)

- Hero face close-up · hero full body (turnaround) · expression sheet ·
  wardrobe sheet (per variant) · location 3/4 establishing view (depth for camera
  moves, ZERO characters, all in-world screens BLANK) · prop sheet with scale
  reference + material callouts · optional 12-panel storyboard board sheet.

## Every image prompt contains, in order

1. Style lock sentence (verbatim from style bible).
2. Exact subject with [REF: slug] identity tags.
3. Composition (framing, angle, where the subject sits in 9:16 or sheet layout).
4. Lighting (one recipe).
5. Background (neutral grey for character sheets; in-world for locations).
6. Negative constraints phrased as "avoid …" only if the tool honors them.
7. No-text clause: no text, watermarks, labels, annotations — unless diegetic
   and required (then specify exactly what text and where).

## Generation + inspection loop

- Batch via the image adapter (`adapters/image-generation.md`): idempotent outputs
  (skip existing), meta sidecar per asset (sha256, refs used, qc field), run-report
  JSON, versioned filenames (-v1, -v2 …).
- Inspect via contact sheet first (one look per 12 assets), then per-asset.
- REJECT on: identity drift vs profile locks · extra limbs / anatomy failure ·
  illegible or wrong-scale props · text slop · style mismatch vs the locked base
  sheet · wrong aspect (verify numerically, models drift).
- Rejected refs regen with CRITICAL CORRECTIONS block; max 3 versions then
  escalate to owner with all versions side by side.
