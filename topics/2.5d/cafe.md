---
kind: Prompt
status: Draft
checked: 2026-12-20
days: 60
tech: -
tags: start here cafe café courier pilot playable room pixel art example vertical slice
---
# Prototype one playable café corner

A courier walks in, passes behind the counter, sits down and takes a sip. This tiny interaction exposes more production problems than a polished screenshot.

## Copy into a project agent

```text
Plan one original isometric café corner for [engine and version]. Use existing project assets or labelled placeholders. First find the relevant local references. Name up to three and explain what each will decide.

Start with a single 640×360 test room, one courier at the intended game scale, one doorway, one removable chair and one counter. Keep the cup on the actor. Keep the floor, furniture, walkable area, occlusion and seat anchor independently editable.

Prove the courier can enter, walk behind and in front of the counter, sit, drink, and stand. Move the chair and verify the seat moves with it. Remove it and check that the floor returns intact. Show any failed step.

Before generating a batch, propose one walk direction and one art tile to review together. Give a cost estimate with assumptions. Do not call a paid service for this planning pass. Return file paths, observed results, missing inputs and the smallest next test.
```

## Where to look

Use [character](../2d-pixel/characters.md), [scene](../2d-pixel/scenes.md) and [runtime layer](layers.md) notes. For a pure top-down game, change the camera and layout first. The isometric settings belong to this example.
