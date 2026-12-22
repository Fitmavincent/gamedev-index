---
kind: Architecture
status: Code review
checked: 2026-12-20
days: 30
tech: Godot
tags: occlusion counter behind table chair seats 2.5D architecture layers water pixel water shader Godot depth collision navigation walking walkability stairs canopy
---
# Let an actor walk behind a counter

Use one coordinate system for appearance, collision, depth and interaction. For a simple room try a separate foreground sprite and a floor collider first. Use per-pixel depth when the player can pass under or around complex shapes.

## Four maps and an anchor list

- Clean base — keep the empty floor under swappable props. The water example also removes static foam where the shader will animate it.
- Water — mark the wet area and water type. Drive ripples and foam inside it. Cayden’s stepped 7 or 9 fps examples are starting points. Keep movement and input smooth independently.
- Walk — mark traversable ground, elevation and footstep material. Test the player’s foot area. A signed distance field stores distance from the boundary, which helps the player slide along walls.
- Depth — store which pixels can cover an actor and their sorting depth. Compare with the actor’s foot position plus elevation. Sample data maps at nearest resolution without colour conversions.
- Anchors — store the seat position, facing and interaction offset by prop ID. Move them with the chair. A seated animation may contain a cup. The room owns the chair.

## Check depth encoding before combining the repositories

The [V6.2 scene guide](https://github.com/cayden970207/nb3-pixel-scene-craft/blob/c5da87229702036492d5e3a6bd94b1c096e97d93/references/v62-studio-production-gates.md#L119-L123) uses byte values `D = 256 × R + B`. The [Godot shader](https://github.com/cayden970207/pixel-water-and-25d-layers/blob/d6106a27308fcb06f6b93765408a9f91769f115f/shaders/actor_depth_occlude.gdshader) and [QA script](https://github.com/cayden970207/pixel-water-and-25d-layers/blob/d6106a27308fcb06f6b93765408a9f91769f115f/scripts/qa_walk_depth.py#L120-L125) use `D = 2 × R + (B > 127 ? 1 : 0)` for V2 byte data. The shader uses normalized inputs.

For depth 300 the first format stores R=1, B=44. The second reads that pair as 2. Its own expected pair is R=150, B=0. Decide which format the runtime consumes. Verify depth units, origin, alpha mask, material tags and the reserved foreground value. Reject values outside the supported range. Changing the file name cannot convert the data.

## A five-minute integration test

1. Walk from the door to the chair. The counter blocks movement through it.
2. Walk behind and in front. A counter edge should cover the actor only from behind. Test the exact boundary too.
3. Sit, stand, move the chair and sit again. Remove it and confirm the interaction disappears.
4. If water is present, cross a bridge. The actor stays visible on the deck and the dry bank stays dry.

The data mismatch is a source-level finding. This integration has not been run in Godot. See [Cayden’s layer project](https://github.com/cayden970207/pixel-water-and-25d-layers/tree/d6106a27308fcb06f6b93765408a9f91769f115f).
