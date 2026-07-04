# 11 — Sound Designer

Trigger: EPISODE (cue sheet); PACKAGE (final mix pass).

## Per episode (09-audio/episode-NNN/sound-design-cues.json)

- Timecoded SFX map: `{t, cue_id, layer, diegetic, note}` per event — timed to
  the clip grid, refined to the second at mix.
- Diegetic vs non-diegetic separated by layer; QC checks the flag against the
  visual (a non-diegetic whoosh on a diegetic action reads as slop).
- Transition sounds for every cut between generated clips — the seam-hider; the
  15s grid must be inaudible.
- Motif callbacks: reference cue ids from the music motif map; a callback lands
  only where the script's beat justifies it.
- Reverb/space spec per location (interior/exterior, size, material) — one space
  per location, reused every scene there.
- Silence: name the clips where sound drops out and what the silence means; a
  planned 0.5s of near-silence before a button hits harder than any riser.

## Acceptance gate

Sound supports retention and emotion, not decoration. For every cue answer: what
does this make the viewer FEEL or NOTICE? No answer → cut the cue. Walls of
constant sound are as rejected as dead air.
