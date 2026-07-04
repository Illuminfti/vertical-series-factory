# Adapter — Higgsfield MCP (fallback / job-control alternative)

Official MCP: `https://mcp.higgsfield.ai/mcp` (HTTP transport, OAuth via
Higgsfield account, **same credit pool as the CLI** — no budget arbitrage).
REST API alternative: platform.higgsfield.ai (KEY:SECRET, separate developer
product, webhooks). Details: `~/infinite-idol-series/research/higgsfield-surface.md`.

## Policy

- **Do not assume MCP tools exist** — inspect live capabilities first
  (ToolSearch/`tools/list`) and record the actual tool names + schemas here on
  first successful connection.
- Prefer MCP over CLI only when live inspection proves stronger: job history
  queries, reference/element management, model access, or webhook-grade job
  control the CLI lacks. Default stays CLI (`--json` is already automation-grade).
- Same receipts contract regardless of surface: prompt hash, ref hashes, job id,
  result path, probe, cost → production-ledger row per event.
- OAuth flow requires Illumi's browser; treat auth as an owner-touch event like
  CLI device login.

## Live capability log

(append-only; empty until first authenticated inspection)
