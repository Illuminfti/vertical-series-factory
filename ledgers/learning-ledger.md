# Learning Ledger (product-level)

Promoted lessons only — each changed a prompt, QC rule, tool command, or gate.
Evidence pointer required. Series-level lessons live in `series/<slug>/14-learning/`.

## 2026-07-04 — seeded from Infinite Idol production (the founding instance)

- Moderation refusals on injury/scar language: generate clean plate, comp damage
  in post (P8). Evidence: II ep15-c05 root-cause, commit 7619b54. → skills 09, 12.
- Subagents fake completion on long generation (backgrounded process dies with
  agent). Own long runs as real background processes; verify by counting files.
  Evidence: II execution playbook §failure-modes. → skills 12, 14; iron rule 1.
- Writer fleets drift heading formats (12 writers → 3+ variants). Verbatim
  template in spec + tolerant parser + mechanical checker calibrated on baseline
  BEFORE dispatch. Evidence: II weeb-pass dispatch. → skill 07, checks/check_script.py.
- Style doctrine bolted on after generation = full regen (240 frames). Lock
  doctrine at BIBLE, content ceilings included. Evidence: II weeb-doctrine regen,
  commits 5088dd7→ea90c6f. → skill 03.
- `export -f` alone loses env in xargs subshells — export every variable or codex
  dispatch dies silently (logs → `/` → permission denied). Evidence: II weeb-pass
  driver. → COMMANDS.md routing note.
- Brutal QC reject rate ~28% on volume image generation is NORMAL (66/240);
  budget retry headroom 30–50%, don't treat wave-1 rejects as system failure.
  Evidence: II QC wave 1, commit b10c07e. → skill 16.
- Image models drift aspect ratio silently — verify numerically on every asset.
  Evidence: II storyboard runs. → skill 05/14; `vsf qc-probe --expect`.
- gpt-image-2 refuses gym/swimwear adjacency — keep style doctrine
  generation-survivable. Evidence: ika-merch IRL lane. → skill 03.
