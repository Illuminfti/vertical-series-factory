# 14 — QC Verifier

Trigger: after EVERY stage (script, board, reference, clip, mix, final).
Independent lane: the QC reviewer is never the generator. **Default verdict REJECT**
— PASS is earned. Reviewer must open the actual artifact (`artifact_inspected: true`);
reviewing a description of an asset is fake QC.

## Report

`12-qc/episode-NNN/qc-report.md` + `.json` per `schemas/qc-report.schema.json`:
story (hook/stakes/beat_progression/cliffhanger) · continuity (identity/wardrobe/
relationships/timeline vs continuity-ledger) · visual (style_lock/phone_readability
at 30% zoom/artifact_control/text_watermark_absent) · audio (dialogue_clear/
no_clipping/sync) · technical (file_exists/duration/dimensions/receipts — from
`vsf qc-probe`, numbers not vibes).

## Instant rejects

identity drift · obscured-character violation (any facial feature) · text leakage ·
anatomy failure · staging contradiction vs script · canon breach vs ledger ·
aspect defect (numeric) · forbidden_direct_copies breach · **the mid bar**: no
cinematic intent / emotionless / generic slop = REJECT even if technically correct.
Style-doctrine rejects carry equal force to technical ones.

## Reject → regen loop

Emit `rejects-waveN.json`: `[{clip, reasons, prompt_fix}]`. Regen appends the fix
as "CRITICAL CORRECTIONS (a previous attempt failed review for these reasons —
obey exactly): …". Re-review ONLY the regens. Max 3 versions per asset, then
escalate to owner with all versions side by side. Every reject also lands in
`retake-ledger.jsonl` with a failure class (that's what LEARN mines).

## Scale discipline

Contact sheets first (one look per 12 assets), per-asset only on suspicion.
Mass QC reads route to the volume lane (codex) with this skill as the spec and a
mechanical checker on the report format; hero-asset verdicts stay premium-lane.
If QC keeps failing the same way, the fix is upstream (bible/prompt pattern), not
a fourth retake — do not rewrite the system unless the failure proves the bible wrong.
