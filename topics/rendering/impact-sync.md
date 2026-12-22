---
kind: Workflow
status: Code review
checked: 2026-12-21
days: 90
tech: Three.js, Web Audio
tags: audio visual sync impact feedback combat VFX sound effects SFX gunfire recoil muzzle flash sparks damage explosion stacking overlap hitscan melee project-ac xenovalt
---
# Sync weapon sounds and VFX to confirmed events

Separate the trigger pull, discharge, contact and destruction. A player should be able to tell that a shot fired, struck cover or destroyed a target even when several effects overlap.

## Trace one attack

- Charge starts — begin a rising tone and show the weapon lifting. End the tone if the charge is interrupted. A cancelled charge gets no blast.
- Shot committed — play the weapon attack once with muzzle flash and recoil. A miss still fires. For projectiles, wait for collision before playing the impact.
- Contact resolved — place sparks and the surface sound at the contact point. A wall strike can play debris. Reserve enemy confirmation for accepted damage.
- Target destroyed — prioritise the break sound and larger burst. Use one destruction cue per target. Decide explicitly whether direct damage and splash share a presentation event.

## Xenovalt example

In `project-ac/xenovalt/game/main.ts`, the 350 ms rail charge starts a rising tone. `shoot()` already calls `sound.fire(rail)` alongside the flash. `damage()` branches between a surviving drone and destruction. In `fx.ts`, each firing sound already layers two pitch sweeps and filtered noise. Compare a new WAV against this existing mix before layering it on top.

The rifle cooldown is 116 ms. A proposed 500 ms sample can overlap itself five times at that cadence. Try a short attack and quieter tail. Cap voices per emitter and fade the oldest tail when necessary. Preserve the current mute control and offline packaging.

## Verify a change

Record a miss, a blocked shot, a surviving hit, a kill and a sustained burst. Log shot ID, target ID, outcome, audio starts and visual spawns. Only count duplicate cues for the same intended event. Check the rail's direct and splash paths on a surviving target. Keep gameplay damage unchanged during a presentation test.

Compare at matched volume with music on, then mute audio and disable camera shake. Confirm the outcome remains legible. Source inspection only. See [sound audit](../audio/sound-pass.md), [hit effects](hit-vfx.md) and [combat timing](../gameplay/combat-timing.md).
