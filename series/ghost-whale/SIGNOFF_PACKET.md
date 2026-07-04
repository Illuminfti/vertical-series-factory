# GHOST WHALE — SIGNOFF PACKET (Gate A)

No credit-spending media generation has started. This packet is the complete
paper season; approving it authorizes only the scope named in §Approval.

## Normalized input

8 eps × 60s (4×15s clips, 32 clips true count), 9:16, photoreal neon-noir,
crypto revenge / hidden-identity drama, English, low dialogue density, peak at
ep 4, approval mode "series-signoff then produce all". Full contract:
`00-brief/normalized-input.yaml`. **Premise was delegated — every inference and
why: `00-brief/assumptions.md` (8 labeled assumptions; this packet is the veto).**

## Series bible summary

Engine: the intern a crypto empire humiliates by day is the anonymous whale it
prays to by night — audience knows from minute one, nobody in-world does.
Addiction loop: every episode guarantees a "Ghost moves, world reacts" beat +
one identity near-miss. Loss engine: Vera Halcyon, polite and procedurally
correct; sticking wound = red badge (eps 3–7) + confiscated brother's watch
(returns ep 7). Season question: burn Halcyon and free Ruben before the hunt
unmasks Ghost — without liquidating 40,000 locked depositors. NOT: jargon porn,
girlboss quips, real-world exposé, crypto ad. Full: `01-bible/series-bible.md`.

## Style bible summary

Style lock: cinematic photoreal, anamorphic shallow DOF, obsidian/steel-blue/
terminal-green on near-black, ONE amber practical per scene, faces lit like
money. Framing tell: Noa off-center as staff, center-framed only as Ghost; the
GHOST 5-note motif is the matching audio tell. All screens generated BLANK,
numbers comped (P1). Forbidden copies: real firms/tickers/figures, show-clone
sets. Content ceiling locked at bible time (no gore/sexualization; menace =
politeness + money). Full: `01-bible/style-bible.md`.

## Characters

- **Noa Reyes** — folded-blade silhouette; hair tied office / loose ritual;
  grey→red badge; power lines ≤6 words. Refs: 4 sheets prompted.
- **Vera Halcyon** — black column tailoring, platinum cuff, smile-not-eyes,
  owns the amber light until ep 8. Refs prompted.
- **Eli Chen** — the only warm-toned body on the floor; prints what matters;
  the clock with a conscience. Refs prompted.
- **Marcus Halcyon** — keynote messiah, HAL-EXEC-01 rot. Refs prompted.
- **The Architect** — never shown (P7 absolute); blank message plates only.
  Profiles + sheet prompts: `03-characters/*/`. Hero sheet approval = the cast gate.

## Episode slate

| Ep  | Title                   | Hook                       | Button                                          |
| --- | ----------------------- | -------------------------- | ----------------------------------------------- |
| 1   | The Intern Who Owns You | hidden power/wealth flex   | "We owe you a leash."                           |
| 2   | Whale Hunt              | ticking-clock stakes       | "The Whale badges in like the rest of us."      |
| 3   | Red Badge               | false accusation           | "You'll get it back when we trust you."         |
| 4   | The Prism File — PEAK   | secret-villain tell        | Vera closes the file (audience-only)            |
| 5   | Margin Call             | will-it-work               | "Almost like they know your schedule."          |
| 6   | The Offer               | noble sacrifice            | "It's me. I'm the one you're looking for."      |
| 7   | Liquidation Night       | breaking-news interruption | "Halcyon's whale just declared war on Halcyon." |
| 8   | I'm the Whale — FINALE  | identity reveal (stacked)  | "Finally. Your move."                           |

Mechanical check: `check_beat_sheet.py --episodes 8 --breaks 4` → **PASS: 8
episodes, hook chain clean, peaks at [4]**. Full grid: `06-writing/season-beat-sheet.md`.

## Episode 1

- Full script: `06-writing/episode-001/script.md` — `check_script.py --clips 4`
  → **PASS: 4 clips, format locked, dialogue within budget**; episode.json
  validates against the episode schema.
- Storyboard + shot list: `07-storyboards/episode-001/` (strategy A, G2 pilot
  A/B reserved on the c03 hero master).
- Audio: plan + 4-line VO CSV (IPA/FACS) + 15-cue timecoded SFX map.
- Sample start-frame prompt (c03 hero): see script CLIP 3 — style lock, [REF]
  tags, blank screens, unison-buzz composition.
- Sample motion prompt (c02 ritual): locked center-frame liturgy, card slide →
  single tap, 2-note motif ON the tap, verbatim no-text terminator.

## Production cost

**unknown — exact reason:** Higgsfield CLI v0.1.40 is below required v0.2.1 and
unauthenticated (`higgsfield account status` → "Not authenticated", probed
2026-07-04); last known balance 2.68 credits; token day ~2026-07-16. No live
`generate cost` is possible until CLI upgrade + `! higgsfield auth login`.
**Planning envelope** (II observed rates, 720p std ≈90 cr / fast ≈51 cr per 15s
clip): 32 clips ≈ 2,880 cr std / 1,632 cr fast base; with 30–50% retry headroom
≈ **2,100–4,300 cr (~$105–215 at $0.05/cr)** + 3 hero clips at 1080p reserve.
Proposed cap: **$300** for the full season, hero reroll reserve included.
Images/VO/music: $0-to-subscription lanes (gpt-image-2 codex; ElevenLabs key
pending; Suno sub). Binding numbers land at PRODUCE preflight before any spend.

## Risks

1. **Photoreal identity drift** (top risk) — locked hero sheets as @Elements,
   FLF anchors on contact/hands, split shots on drift, 3-version ceiling.
2. **Moderation refusals** (finance-panic, "collapse" language is safe; contact
   beats) — P4 impact frames + P8 post overlays; reframe + retake-ledger.
3. **Credit overrun** — chunked batches, cost preflight per batch, $300 cap,
   hard stop on shortfall (skill 16).
4. **Continuity drift across 32 clips** — continuity-ledger enforced at script
   QC; badge/watch/framing tells are mechanical QC lines.
5. **Style slop (generic finance-thriller mush)** — the mid bar is an instant
   reject; amber-practical singularity and framing tells are per-frame checks.

## Approval

Approve one:

1. Approve full production run (all 8 episodes after G2 pilot A/B)
2. Approve episode 1 only
3. Revise the bible/style/scripts first

Record with: `bin/vsf gate ghost-whale A --approve --scope "<choice>"`.

Receipts:

- Project root: `/home/ubuntu/vertical-series-factory/series/ghost-whale/`
- Signoff packet: this file
- Estimated generation cost: unknown (auth-blocked); planning envelope $105–215, cap proposal $300
- Known blockers: Higgsfield CLI upgrade + auth (token day ~2026-07-16); ElevenLabs key pending
