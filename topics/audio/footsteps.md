---
kind: Workflow
status: Source review
checked: 2026-12-20
days: 60
tech: Godot
tags: double sound effect footstep sfx walk cycle animation events contact foley wet stone wood silent audio
---
# Trigger footsteps once per contact

When the animation already controls stride timing, give each planted foot one event. A separate timer can drift or play the same step twice.

1. In Godot, place one key per foot contact on a [Call Method Track](https://docs.godotengine.org/en/stable/tutorials/animation/animation_track_types.html#call-method-track). Pass the foot identity to the callback. Test in a running scene because editor animation preview skips these calls.
2. In the callback, check ground contact and sample the surface under the foot. Route that material to an existing sound bank. Use a known fallback for an unknown surface.
3. Log actor, foot, time and surface. For a loop with two contacts, three full cycles should produce six distinct events. Watch the loop boundary and transitions between walk and run.
4. Cross from wood to stone, stop, then jump. Check that surface changes follow the contact point and airborne frames stay silent.

This is a proposed test. For a layered room, use the material on the [walk map](../2.5d/layers.md).
