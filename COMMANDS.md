# Command Contract

Two layers. **`bin/vsf`** is deterministic (state, gates, validation, probes,
ledgers) and always safe to run. **Stage commands** are LLM work: an operator
(Fable / codex / Hermes) executes the named skill against the series instance,
then records the result via `vsf`. `vsf next` always answers: next command,
what it changes, what proof shows it worked, how to roll it back.

Rollback for every stage command below: the factory git-commits at each stage
boundary — `git -C <factory> revert` / `git checkout -- series/<slug>/<stage-dir>`
restores the prior state. Media rollback = delete listed output files (paths are
in `production-ledger.jsonl` receipts). Nothing external is ever mutated.

## Stage commands

### INIT <series_request>

- Skill: `skills/01-showrunner.md` (intake half) · Writes: `series/<slug>/00-brief/` (user-request.md, normalized-input.yaml, assumptions.md), `series-manifest.json`, series-index entry.
- Gate in: none. Proof: `vsf validate <slug>` passes schema on normalized-input; state → `briefed`.
- Short prompts: operator fills the full contract and labels every inference in assumptions.md.

### BIBLE

- Skills: 01-showrunner, 02-vertical-platform-strategist, 03-genre-style-adapter · Writes: `01-bible/series-bible.md`, `style-bible.md`, `continuity-ledger.json` (seeded).
- Proof: bible answers the showrunner acceptance gate (why ep2 must exist; ≥8 eps no filler; concrete return reason); style map has forbidden_direct_copies. State → `bibled`.

### CAST

- Skills: 04-character-designer, 05-reference-image-art-director · Writes: `03-characters/<slug>/profile.md` + `reference-prompts.md`, `04-locations/`, `05-props/`.
- Gate out: **owner approves hero character sheets** before they become @Element anchors. State → `cast_locked`.

### SEASON

- Skill: 06-beat-sheet-architect (+ judge panel) · Writes: `06-writing/season-beat-sheet.md`, payoff/reveal schedule inside it, continuity-ledger hooks.
- Proof: `checks/check_beat_sheet.py` — episode count, no consecutive hook-type repeats, peaks at monetization breaks, verbatim cliffhanger per ep. **Owner gate (G1).** State → `slated`.

### EPISODE <n>

- Skills: 07-episode-scriptwriter, 08-storyboard-director, 09-seedance-prompt-engineer, 10-audio-director, 11-sound-designer · Writes: `06-writing/episode-NNN/`, `07-storyboards/episode-NNN/`, `09-audio/episode-NNN/`.
- Proof: `checks/check_script.py` (block structure, clip count, ≤35 words/clip, IPA+FACS per spoken line, P-rule compliance lines, no-text clause). State → `scripted`/`boarded`.

### SIGNOFF

- Skill: 17-publish-packager (packet half) + 16-budget-credit-manager · Writes: `SIGNOFF_PACKET.md` per template; live cost probe if tool authed, else `unknown` + reason.
- Proof: `vsf signoff-check <slug>` (all packet sections present, ep1 script+board attached, cost field non-empty). **HARD STOP. No credit spend past this point without recorded approval** (`vsf gate <slug> A --approve`). State → `signed_off` on approval.

### PRODUCE <n|range|all>

- Skills: 12-higgsfield-operator, 10-audio-director · Writes: `08-assets/uploads.json`, `10-video/episode-NNN/{jobs.json,clips/,receipts/}`, `09-audio/.../stems/`, production-ledger rows.
- Gate in: Gate A approved, auth live, cost preflight ≤ approved budget. Proof: every clip downloaded + `vsf qc-probe` sidecar receipt. Hard-stops: auth expired, insufficient credits, 3× QC fail, tool outage. State → `generated`.

### QC <n|range|all>

- Skill: 14-qc-verifier · Writes: `12-qc/episode-NNN/qc-report.md` (+ .json per schema), contact-sheet.jpg.
- Default verdict REJECT. Fails route to REVISE with `rejects-waveN.json`. State → `qc_passed` only on full pass.

### REVISE <target>

- Skill: whichever stage failed + 14-qc-verifier · Bounded: max 3 versions per asset, then escalate to owner with all versions. Retakes append to `retake-ledger.jsonl` with failure class + prompt fix.

### PACKAGE <n|season>

- Skills: 13-video-editor, 17-publish-packager · Writes: `11-edits/episode-NNN/final.mp4` + final-receipt.json, `13-publish/episode-NNN/` (caption, hooks, thumbnail prompts, alt text, teaser).
- Proof: final MP4 ffprobe'd (duration, WxH, audio stream), contact sheet, publish packet drafted-not-sent. State → `packaged`.

### CONTINUE

- Skills: 15-continuity-librarian, 06-beat-sheet-architect · Extends the slate using continuity-ledger.json (canon, locks, unresolved hooks, promises) + learning-ledger. Never contradicts a lock without an intentional, recorded reveal.

### LEARN

- Skill: 18-learning-promoter · Promotes run lessons into `skills/*` and `ledgers/learning-ledger.md`. Only rules that change a future prompt, QC rule, tool command, or acceptance gate. No vibes.

## Series instance layout

`series/<slug>/`: `00-brief/` `01-bible/` `02-skills/` (instance overrides only —
product skills are canonical) `03-characters/` `04-locations/` `05-props/`
`06-writing/` `07-storyboards/` `08-assets/` `09-audio/` `10-video/` `11-edits/`
`12-qc/` `13-publish/` `14-learning/` + `series-manifest.json`, `SIGNOFF_PACKET.md`,
`RUN_REPORT.md`. Adopted instances (pre-factory roots) keep their native layout;
`bridge.md` maps native paths/state onto this contract.

## Execution routing (arbitrage — binding)

- Premium (Fable): grilling, bibles, beat sheets, judge synthesis, hero-asset verdicts, owner comms.
- codex free quota: volume rewrites, mass QC reads, lint (`codex exec --cd <dir> --sandbox workspace-write "<goal>"`, spec file in repo, 4-way xargs, export every env var).
- Plain python: generation batching, parsing, manifests, contact sheets, checkers.
