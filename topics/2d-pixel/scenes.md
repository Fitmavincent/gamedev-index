---
kind: Workflow
status: Source review
checked: 2026-12-20
days: 30
tech: Three.js, NB3
tags: isometric pixel art scene map greybox blockout seams blur tiles C0 environment furniture prop patch Three.js
---
# Build an isometric room you can edit

Make the character fit the doorway before painting the room. Save one empty background, then put the furniture and gameplay information in their own layers.

## Choose the smallest job

- New space — make a simple orthographic blockout. For a 2:1 grid, the reference camera uses a 45° heading and 30° elevation. Check both floor axes against the grid.
- Existing 2D layout — preserve the footprint, entrances and walk paths. Repaint the surface treatment in overlapping sections.
- Replace one prop — lock the clean background. Generate or paint only the changed region. Composite a hard-edged sprite and compare outside its mask. Update the footprint, anchor and occlusion if its shape changes.

## Prove one corner

1. Try a 640×360 logical canvas. Place the actual sprite beside a door and a counter. Mark one walk route, one blocked point, a seat and a foreground edge.
2. Pick a 256×144 region containing floor, wall and prop boundaries. Cayden calls the first tile C0. A 1344×756 guide gives 5.25 source pixels per logical pixel. Squeezing the entire starter map onto that guide gives only 2.1. Benchmark that setting again when you switch image models.
3. Use the [tile brief](scene-prompt.md). Reduce to logical size and inspect at 1× and 3× next to the actor. Rework the first tile if contrast, scale or outlines clash.
4. Keep the approved tile as style reference. Work outward in overlapping crops. The starter plan has nine tiles including C0. Check for displaced walls, colour drift and ruler-straight joins even with correct coordinates. Prefer a low-difference cut through an overlap, then patch only the remaining seam.
5. Save the approved empty background and its checksum. Add furniture on transparent layers. Remove and restore one table. The original floor should return exactly. Walk both sides using the [runtime checks](../2.5d/layers.md).

## Important limitation in the published template

At [scene revision c5da872](https://github.com/cayden970207/nb3-pixel-scene-craft/blob/c5da87229702036492d5e3a6bd94b1c096e97d93/scripts/threejs_7pass_template.html#L122-L144), selecting a pass changes button styling and renders the same scene. Export logs metadata. The template alone does not produce the distinct navigation, depth and water images described in the article. Use the camera math as a starting point and author or implement the masks separately. Check actual files before budgeting an automated export.

## Sources

See [Cayden’s scene article](https://x.com/Cayden970207/status/2134287726900072742), [tile planner](https://github.com/cayden970207/nb3-pixel-scene-craft/blob/c5da87229702036492d5e3a6bd94b1c096e97d93/scripts/domino_v52.py#L39-L64) and [prop extraction notes](https://github.com/cayden970207/nb3-pixel-scene-craft/blob/c5da87229702036492d5e3a6bd94b1c096e97d93/references/lossless-525x-reforge-and-extract.md).
