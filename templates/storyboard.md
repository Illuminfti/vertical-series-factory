# Ep NN — Storyboard

Conditioning strategy: <A: single start-frame per clip | B: 12-panel annotated board sheet> (decided at pilot A/B — Gate G2).

## CLIP N — <beat name>

- **Start frame:** `episode-NNN/cNN-start-v1.png` — prompt in panel-prompts.md §cNN
- **End-frame intent:** <held pose / readable final frame description>
- **Camera:** <ONE move: push/pan/whip/locked+zoom-creep>
- **Subject motion:** <separate from camera motion, one action chain>
- **Lighting recipe:** <one per clip>
- **P-rule load:** <which staging rules constrain this clip>
- **QC status:** <pending | PASS vN | REJECT vN → reasons>

<repeat per clip>

## Shot-list contract

`shot-list.json`: array of clips, each `{clip, time, start_frame, elements, camera,
motion_summary, lighting, hero, dialogue_words, prompt_refs}` — parsed by the
storyboard batcher; drives image generation directly. Panel prompts live in
`panel-prompts.md`, one section per clip, image-gen-ready.
