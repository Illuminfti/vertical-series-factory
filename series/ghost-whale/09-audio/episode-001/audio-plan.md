# Ep 01 — Audio Plan

Status: **designed** (VO blocked: ElevenLabs key pending; music blocked: Suno
lane operator-assisted). All manifests generation-ready.

## Voice casting map (locks into voice-locks.json at first generation)

- NOA — low, flat, economical; softens fake-bright for service lines; ep 01 has
  no Noa lines (her silence is the design — first spoken line lands ep 2).
- VERA — velvet, unhurried, never raised; smile audible; endearment-as-weapon.
- MARCUS — big warm quotable keynote voice, cracking to hollow under panic.
- TRADER / FLOOR LEAD — two distinct floor voices (panic tenor; relief baritone).

## Cue map

- MT-PULSE — sub-heavy pulse bed, enters late (c1 0:08), never above dialogue.
- GHOST-MOTIF — 5 notes, sub + glass chime. Law: plays ONLY when Ghost acts.
  Ep 01 usage: 2-note tease on the tap (c2), full 5-note premiere on the buzz
  (c3), 2-note detuned ghost-note on the badge insert (c4). Never for Noa-as-Noa.
- Silence plan: c2 stall = room tone + tap only; c4 line plays over total floor
  silence (the scariest sound in the show is one calm voice).

## SFX signatures

sfx-unison-buzz (DESIGNED SIGNATURE: layered phone buzz swell, built once,
reused all season) · sfx-card-slide · sfx-single-tap · sfx-floor-panic-bed ·
sfx-crowd-relief-roar · sfx-allhands-silence-bed. Cue details + timecodes in
sound-design-cues.json.

## Mix targets

-14 LUFS integrated, TP ≤ -1 dBTP, dialogue ≥ -18 LUFS short-term above bed;
seams between the 4 generated clips hidden under continuous beds (panic bed
c1→c2 wall-muffled; roar c3 decays under c4 silence — the cut IS audible by
design exactly once: into the stall).

## Blocked → unblock

VO: ElevenLabs key (imminent per II plan) → cast 4 voices → batch
`dialogue-lines.csv` → stems to `stems/`. Music: Suno operator lane → MT-PULSE

- GHOST-MOTIF from motif brief. Both then loudnorm receipts per adapter.
