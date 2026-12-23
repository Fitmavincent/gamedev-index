---
kind: Prompt
status: Draft
checked: 2026-12-23
days: 90
tech: OpenGame GUI
tags: browser game UI polish console feel game menu onboarding title loading screen loadout HUD focus hover button interaction sound effects SFX tactile prompt
---
# Carry a loadout choice from menu to HUD

Test whether players can tell which item they are previewing, which one is equipped and what changed when play starts. The [quoted demo](https://x.com/0xRishi/status/2128541923648622679) shows a loadout grid around 12 s, attachment editing around 25 s and a combat HUD around 44 s.

## Copy into a project agent

```text
Review [game] from launch through the first playable action. Choose a real player decision and trace it across the loading screen, menu and HUD. Start with the existing build. If references help, inspect at most two OpenGame previews and record one useful layout idea from each.

Use an original backdrop from the game world. Keep text readable over movement and provide a still fallback. Show actual loading progress when available. Make the primary action clear with a visible focus shape, a pressed state and a distinct confirmation. Play one quiet cue per focus change and a different cue on commit. Respect mute.

For an equipment choice, visually distinguish preview from equipped. Show the changed stat beside the preview. Back must restore the previous selection. Carry the equipped icon and label into gameplay while leaving the aiming area clear.

Test keyboard, controller and pointer where supported. Confirm once, cancel once, reopen and start play. Check for double sounds, lost focus and menu input firing the weapon. Repeat muted and at the smallest supported resolution. Report the first failed step and the smallest fix.
```

## Example for project-ac

The [Refinery Boost Assault set](https://opengame.io/gui?set=refinery-boost-assault) groups status at lower left and weapons at lower right. Its saved-build view separates a list from a detail panel. For a Xenovalt trial, compare the existing boost and rail readiness cues during a crowded fight. Ask the player to identify which system is unavailable without losing the target. The mockups alone cannot establish usability.

See [reference search](opengame.md), [focus recovery](menu-focus.md) and [sound audit](../audio/sound-pass.md).
