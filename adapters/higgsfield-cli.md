# Adapter — Higgsfield CLI (primary video surface)

Authoritative reference (full command surface, captured from `--help`):
`~/infinite-idol-series/research/higgsfield-surface.md` · operating skill:
`~/.hermes/skills/media/higgsfield-video-generation/SKILL.md` (+ references/cli-surface.md).
This adapter records only the operational contract + observed state deltas.

## Observed state (2026-07-04 — re-verify before every PRODUCE)

- Binary `~/.local/bin/higgsfield` v0.1.40; update.json says minimum supported is
  **v0.2.1, severity: required** → **upgrade the CLI before any authenticated work**
  (`curl -fsSL https://raw.githubusercontent.com/higgsfield-ai/cli/main/install.sh | sh`).
- **Not authenticated** (`credentials.json` absent). `higgsfield auth login` is a
  browser device flow — needs Illumi (`! higgsfield auth login` in-session).
- Last known account (2026-06-22): creator plan, **2.68 credits** — empty.
  Token day ~2026-07-16. Any cost estimate before then is `unknown` + this reason.
- Tokens are short-lived; re-auth is a recurring event. Preflight auth at the top
  of EVERY batch, not once per season.

## Contract (what the factory relies on)

- `--json` on every call; parse, never scrape text output.
- Uploads: `higgsfield upload create <file> --json` → cache id by path+sha256 in
  `08-assets/uploads.json`; re-upload only on hash miss.
- @Elements (Cinema Studio) registered before any clip generation — identity
  drift-killer; register from APPROVED reference sheets only.
- Cost: `generate cost seedance_2_0 ...` per batch BEFORE `generate create`.
- Jobs: `generate create ... --json` (async) → `generate wait <job_id> --timeout 30m
--interval 5s --json` → download IMMEDIATELY → `vsf qc-probe` → ledger row.
- Params from LIVE `model get seedance_2_0 --json`, never from memory — unknown-
  parameter failures mean the schema moved; refresh and retry once.

## Escalation

Credits empty → HARD STOP (skill 16). Auth expired mid-batch → stop, checkpoint
manifest, report; do not queue blind. CLI below minimum version → upgrade first.
