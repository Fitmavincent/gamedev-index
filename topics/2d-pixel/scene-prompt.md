---
kind: Prompt
status: Draft
checked: 2026-12-20
days: 30
tech: NB3
tags: prompt pixel isometric scene tile C0 greybox map art pilot
---
# Paint just the first scene tile

Use an approved blockout and a character at the intended game scale. This draft adapts the isometric scene workflow.

## Copy into a project agent

```text
Prepare a single style trial for [room] using [layout file] and [sprite file]. Mark the door, counter edge and floor line. Check that the actor fits. List the actual masks and interaction points available, and flag anything that still needs authoring.

Choose one 256×144 logical crop containing a wall, floor and doorway. Make a 1344×756 guide. Preserve the projected edges and openings. Use [palette and lighting], restrained floor contrast and clear structural outlines. Leave removable furniture, actors, text and animated effects out of the base.

Return the crop at 1× and 3× with an optional actor overlay. Compare the marked coordinates to the layout and list any shifts. Save the source, crop origin, settings and output separately. Do not expand the map until this trial passes scale, style and alignment review.
```

Before adopting a new model, compare exactly the same crop. Count repairs and elapsed time per accepted tile. See [scene workflow](scenes.md) and [Cayden’s source prompts](https://github.com/cayden970207/nb3-pixel-scene-craft/blob/c5da87229702036492d5e3a6bd94b1c096e97d93/references/mode-greybox-prompts.md).
