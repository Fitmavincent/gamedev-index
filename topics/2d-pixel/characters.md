---
kind: Workflow
status: Source review
checked: 2026-12-20
days: 30
tech: NB3
tags: sprite sprites walk cycle walking animation sprite sheet spritesheet character NPC pixel art mannequin jitter floating feet foot slide sliding clipping pose hat side2 topdown4 iso8 pets
---
# Make a consistent walking sprite

Use a character reference to control appearance and a separate pose card to control movement. Test one direction at the final display size before paying for more.

## Choose the row layout

For a single action with an approved design, Cayden’s V2 estimates assume each direction fits on one card and mirrored details are acceptable.

- Top-down RPG, `topdown4` — eight frames each. Draw S, E and N. Mirror E for W. Budget three cards.
- Isometric, `iso8` — eight frames each. Draw S, SE, E, NE and N. Mirror the eastern views for the western ones. Budget five cards.
- Side view, `side2` — four frames facing right. Mirror left. Start with 180 ms per frame for this specific walk. Use the matching side-view body guide.
- Four-legged animal — use the [V3 animal guides](https://github.com/cayden970207/nb3-pixel-character-craft/blob/519beae0b306bdc26e19b371b8ad16fd8456d641/tools/build_quad_mannequins.py). Check paw contacts and tail clearance separately.

A badge, writing or a sword that must stay in the right hand can invalidate mirroring. Commission the other direction separately or composite that detail. The stock assembler mirrors automatically for these layouts.

## Run the pilot

1. Choose a camera, native cell size, action and output engine. Match the body proportions to the cell size. A 32 px face has a different detail budget from a 64 px face.
2. Lock palette, silhouette and identity. Match the pose card to this body. The card’s limb colours identify left and right. Keep furniture in the room and only handheld props on the actor.
3. Use the [single-direction prompt](sprite-prompt.md). Cayden targets large blocks, roughly ten or more source pixels per logical pixel for characters. The scene scale is different.
4. Recover the actual pixel spacing, key out the background and check alpha edges. If using magenta as the key, reserve it exclusively for the background. Export the sheet with the frame order, timings and foot pivot beside it.

## Inspect in motion

- Feet slide or float — compare planted frames against a fixed ground line. Check root speed, pivot and frame order before repainting.
- Hat flickers — inspect the silhouette enlarged. Try a rigid head pass only on a rigid design. Preserve the body bounce and check the neck.
- Sprite looks pasted on — compare outlines, shadows and contrast with a nearby scene crop at 1×. A style mismatch can survive perfect sheet assembly.

## Sources

See the [V2 article](https://x.com/Cayden970207/status/2133154348897010057), [prompt templates](https://github.com/cayden970207/nb3-pixel-character-craft/blob/519beae0b306bdc26e19b371b8ad16fd8456d641/references/prompt-templates.md), [engine import guide](https://github.com/cayden970207/nb3-pixel-character-craft/blob/519beae0b306bdc26e19b371b8ad16fd8456d641/references/engine-import-guide.md) and [tested sheet example](sample.md).
