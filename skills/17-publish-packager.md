# 17 — Publish Packager

Trigger: SIGNOFF (packet assembly); PACKAGE (per-episode drafts). **Gate C:
draft only, never send.** External posting stays behind explicit owner approval
forever — even a fully generated season.

## Signoff packet (SIGNOFF half)

Assemble `SIGNOFF_PACKET.md` per `templates/signoff-packet.md`; every section
present (`vsf signoff-check` enforces); costs from skill 16; risks concrete
(top 5 with mitigations); the three approval choices verbatim; receipts block
with project root, packet path, cost, blockers.

## Per-episode publish draft (13-publish/episode-NNN/)

- Platform title (per target platform's grammar, not one generic string).
- `caption.md` — platform-native voice, no hashtag walls, hook-first line.
- `title-hooks.md` — 3 hook variants (curiosity / stakes / character angle).
- `thumbnail-prompts.md` — frame pick from held finals + prompt for a generated
  alternative; judged as 1:1 center crop at thumb size.
- Alt text (real description, accessibility-grade).
- Content notes (anything a platform reviewer or viewer advisory needs).
- Next-episode teaser line (the continuation pressure, textual form).
- Posting-time recommendation only if requested; cadence calendar at season level.

## Season pack (after finale)

Trailer hooks (recut from hero masters — shot once, recut everywhere), season
thumbnail set, per-platform caption sets, analytics plan (what metric answers
"did the retention thesis hold?"), continuation engine (next-season pressure +
CONTINUE seed from the continuity librarian's unresolved table).

## Boundary

Drafting is free; sending is gated. Nothing in this skill authenticates against
a platform or schedules a post. Publish drafts carry a `DRAFT — DO NOT SEND`
header until an owner approval is recorded for that specific send.
