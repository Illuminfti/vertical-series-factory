# 15 — Continuity Librarian

Trigger: after EVERY episode locks; consulted before EVERY script/CONTINUE.

## The ledger (01-bible/continuity-ledger.json — single source of canon)

```json
{
  "canon_events": [{ "ep": 1, "fact": "", "immutable": true }],
  "character_state": {
    "<slug>": { "emotional": "", "knows": [], "wants": "", "last_seen_ep": 1 }
  },
  "revealed_secrets": [{ "ep": 1, "secret": "", "who_knows": [] }],
  "unresolved_hooks": [
    { "planted_ep": 1, "hook": "", "echo_line": "", "pays_off_ep": null }
  ],
  "visual_locks": { "<slug>": ["face/hair/wardrobe lock sentences"] },
  "prop_state": {
    "<prop>": { "state": "", "since_ep": 1, "visible_wound_until_ep": null }
  },
  "location_state": { "<slug>": "" },
  "promises": [{ "ep": 1, "promise": "", "deadline_ep": null }]
}
```

## After every locked episode, update

canon events · character emotional state + who-knows-what · revealed secrets ·
unresolved hooks (close paid-off ones, add new) · visual locks touched · prop
state (the loss-engine prop especially — its wound has a tracked heal episode) ·
location changes · promises to pay off.

## Enforcement

- REJECT any script contradicting the ledger — unless the contradiction is an
  intentional twist, in which case the ledger updates in the same change and the
  reveal is logged as a canon event.
- Who-knows-what is the most-violated table: a character acting on information
  they don't have is a continuity REJECT even if the scene is good.
- Owner fiat overrides everything; record it (DESIGN-CANON pattern) with a date,
  or future agents will "fix" it back to source canon (observed).
- CONTINUE reads this ledger + promises as its outline seed: unresolved hooks
  and unfired guns are the next arc's raw material.
