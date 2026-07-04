# Ep NN — "<TITLE>"

## META

- **Hook type:** <#N name from taxonomy>
- **Cliffhanger (verbatim, beat sheet):** <SPEAKER (direction): "line" — must match season-beat-sheet.md byte-for-byte>
- **Sets:** <location slugs in order>
- **Cast:** <who appears, with variant + clip ranges; V.O.-only listed as such>
- **@elements:** <@element → clip ranges; hero assets flagged with tier + reuse plan>

---

## CLIP N (M:SS–M:SS) — <RETENTION FUNCTION>: <beat name>

**STAGING:** <Blocking, camera intent, which P-rules are load-bearing, what is NOT shown. One camera move. Max 2 characters in generated frame (P3). Contact = impact frames only (P4).>

**START-FRAME PROMPT:**
<Image-gen-ready. Style lock sentence first; [REF: slug] tags for every identity; composition; lighting recipe (one per clip); background; screens/banners BLANK (P1); ends with a no-text clause.>

**MOTION PROMPT:**
<@elements on @location. Action chain with FLF anchors where contact/hands are involved; one camera move; native audio description; ends verbatim: "No text, no annotations, no timestamps, no watermark.">

**DIALOGUE:**

- SPEAKER (direction) "line" | FACS: <AUs for on-screen faces; n/a (V.O.) otherwise> | IPA: /.../

**AUDIO:** Music: <cue ids>. SFX: <cue ids>. VO: `vo/epNN/cN-<speaker>.wav`.

**COMPLIANCE:** <P-rules and canon flags touched, e.g. P1, P4, P7 + avoid-string, R-flags.>

---

<repeat CLIP block ×N; last clip's motion ends on a held/readable final frame; cliffhanger line lands 1–2s before cut>

Format rules (binding for writer fleets): exactly these six block headings per clip,
in this order; ≤35 spoken words per clip; every spoken line has IPA; every on-screen
spoken line has FACS AUs; parse is checked by `checks/check_script.py` — run it
before claiming the episode is written.
