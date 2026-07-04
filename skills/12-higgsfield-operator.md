# 12 — Higgsfield Operator

Trigger: PRODUCE. Sub-skill of record: `media-higgsfield-video-generation`
(mirrored at `~/.hermes/skills/media/higgsfield-video-generation/`); CLI surface
reference: `adapters/higgsfield-cli.md`. MCP only if it proves stronger job
control than the CLI on live inspection (`adapters/higgsfield-mcp.md`).

## Preflight (all seven before ANY paid call)

1. `higgsfield version` + `higgsfield auth` live (account status --json).
2. `higgsfield workspace status --json`.
3. `higgsfield model get seedance_2_0 --json` — build commands from the LIVE
   schema, not memory.
4. Upload references; cache upload IDs by **path + sha256, never filename**
   (`08-assets/uploads.json`). Register @Elements (Cinema Studio) before any clip.
5. `higgsfield generate cost` for the full approved batch.
6. Confirm credits cover the batch. A batch that can't finish inside approved
   budget doesn't start — chunk it down to one that can (skill 16).
7. Gate A/B approval recorded in the series manifest (`vsf gate ... --approve`).

## Job loop (per clip)

```bash
higgsfield upload create <ref.png> --json
higgsfield generate cost seedance_2_0 --prompt "..." --image <upload_id> --duration 15 --aspect_ratio 9:16 --resolution 720p --json
higgsfield generate create seedance_2_0 --prompt "..." --image <upload_id> --duration 15 --aspect_ratio 9:16 --resolution 720p --mode std --generate_audio false --json
higgsfield generate wait <job_id> --timeout 30m --interval 5s --json
vsf qc-probe <clip.mp4> --expect 9:16 --min-duration 14
```

Submit async, poll, **download immediately** (results expire), probe, sidecar
receipt (prompt hash, ref hashes, model, params, job id, result path, duration,
dimensions, cost) → `vsf ledger` row per event. Long runs are owned background
processes, never an agent's "running in background" claim (they die with the agent).

## Retry ladder

- 5xx / timeout / empty / tiny download → retry ≤3.
- unknown parameter → refresh from live `model get`, retry once.
- insufficient credits → HARD STOP, report exact shortfall.
- policy refusal → reframe to allowed original alternative (P8 clean-plate dodge),
  record in retake ledger.
- identity drift → strengthen refs / re-register @Element; bad motion → reduce
  shot complexity (fewer beats, simpler camera). Both are retake-ledger classes.
- Tier discipline (P10): hero clips std/1080p with retry headroom; volume clips
  fast/720p; named fallback model recorded in the adapter.
