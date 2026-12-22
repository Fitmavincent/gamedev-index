---
kind: Reading
status: Source review
checked: 2026-12-20
days: 30
tech: NB3
tags: pixel barista nano banana nb3 versions budget calls x articles sprites scenes
---
# Pixel workflows from split strips to full cards

The reusable idea is to supply structure explicitly. Give a character a pose guide, a building a measured layout and the game separate interaction data. Let the image model handle appearance. Test a small result before making a batch.

## The reading trail

- [13 Dec · characters, Chinese](https://x.com/Cayden970207/status/2131992017899303320). The early method splits a direction into two four-frame strips. A pointed hat exposes a subtle failure. Even one pixel of shifting at the tip is obvious in motion. Stabilize that region only when the movement looks wrong.
- [16 Dec · characters V2, English](https://x.com/Cayden970207/status/2133154348897010057). One eight-frame card can cover a direction. A separate side-view body plan introduces a four-frame cycle. Testing the same identity on the same pose guide makes it possible to compare prompts.
- [17 Dec · isometric scenes, Chinese](https://x.com/Cayden970207/status/2133619534431232369). Fix scale and navigation early. Pick a consistent treatment for outlines, lighting and floors across the world. Preserve a clean room beneath replaceable furniture.
- [19 Dec · scenes, English](https://x.com/Cayden970207/status/2134287726900072742). The worked examples connect the first tile to overlap repair, prop replacement and connected streets. The author flags manual iteration on big maps and intricate overlaps. A [follow-up](https://x.com/Cayden970207/status/2134440628008505542) acknowledges that readers still struggle to reproduce the finish.

Dates are UTC. These are four publications covering two related workflows. The two scene editions share much of their material.

## A real example of updating knowledge

The early top-down example calls for three directions times two strips, or six image generations. V2 fits both halves into one card, so the same three directions can take three generations. Both counts assume a settled design and a mirrorable fourth direction. Retries, the initial design and additional actions cost extra.

The [V3 repository](https://github.com/cayden970207/nb3-pixel-character-craft/tree/519beae0b306bdc26e19b371b8ad16fd8456d641) adds four-legged pets. Its [assembler](https://github.com/cayden970207/nb3-pixel-character-craft/blob/519beae0b306bdc26e19b371b8ad16fd8456d641/tools/assemble_sheet.py#L253-L296) accepts both input layouts. Keep the older procedure for existing strips. Our [local test](sample.md) exercised exactly that fallback.

## What to trust for each job

Use [Pixel Barista](https://github.com/cayden970207/pixel-barista) to discover the projects. Check individual versions for actual capabilities. The [scene notes](scenes.md) flag an incomplete exporter and the [runtime guide](../2.5d/layers.md) flags incompatible depth formats. Treat quality scores and generation budgets in the posts as author reports until reproduced on your material.
