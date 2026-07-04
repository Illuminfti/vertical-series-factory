# Ep 01 — Storyboard

Conditioning strategy: **A (single start-frame per clip, i2v)** — pending the
pilot A/B (Gate G2) which will test clip 3 both ways (start-frame vs 12-panel
annotated board sheet) before any season batch.

## CLIP 1 — cascade night

- **Start frame:** `episode-001/c01-start-v1.png` — prompt in panel-prompts.md §c01
- **End-frame intent:** held medium on Marcus's amber-lit face at the glass, jaw set
- **Camera:** locked-axis slow push-in along desk rows
- **Subject motion:** Marcus turns from glass, one step, hand drags down mouth
- **Lighting recipe:** dusk steel-blue floor, single amber corner lamp on his face
- **P-rule load:** P1, P2, P3, P6, P9
- **QC status:** pending (designed)

## CLIP 2 — the ritual

- **Start frame:** `episode-001/c02-start-v1.png` — §c02
- **End-frame intent:** Noa center-framed in stall, green-lit, ritual calm
- **Camera:** floor beat handheld-trace; stall beat LOCKED center frame (liturgy)
- **Subject motion:** wipe → stand → exit; then card slide → wake → single tap
- **Lighting recipe:** steel-blue servility; stall = cold downlight + green screen-glow (comped light only)
- **P-rule load:** P1, P2, P3, P5, P6
- **QC status:** pending (designed)

## CLIP 3 — unison buzz (HERO)

- **Start frame:** `episode-001/c03-start-v1.png` — §c03
- **End-frame intent:** two-layer hold — her hands on the cloth sharp, worship bokeh behind
- **Camera:** ONE tracking move with her against the celebration current
- **Subject motion:** exit corridor → the buzz event (crowd, not her) → walk → kneel → wipe
- **Lighting recipe:** dusk floor + phone-candle bokeh + rolling green wash (post overlay)
- **P-rule load:** P1, P2, P3, P6, P8, P10 (hero 1080p, recut master)
- **QC status:** pending (designed)

## CLIP 4 — the leash

- **Start frame:** `episode-001/c04-start-v1.png` — §c04
- **End-frame intent:** frozen insert — thumb paused on grey badge, one beat, cut
- **Camera:** locked symmetrical creep-in on Vera; hard cut to static insert
- **Subject motion:** Vera's 5° tilt and rail hand only; insert is stillness
- **Lighting recipe:** amber/steel split across Vera's face; insert steel-blue
- **P-rule load:** P1, P2, P3, P5, P6
- **QC status:** pending (designed)

## Shot-list contract

`shot-list.json` in this directory drives the image batcher; panel prompts are
image-gen-ready in `panel-prompts.md`. Start frames generate at 1024×1536 via
`adapters/image-generation.md`, brutal QC per skill 14 before any @Element
registration.
