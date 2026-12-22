---
kind: Prompt
status: Draft
checked: 2026-12-21
days: 90
tech: Mirli, MCP
tags: game audio audit missing sounds sound pass sfx sound effects prompt sound design mix events combat pickups UI ambience dialogue NPC voice manifest WAV
---
# Audit missing game sounds before making assets

Start with a short playable sequence. A game with no WAV files may already produce its sounds in code. Trace one action from input to result and listen for the information the player is missing.

## Copy into a project agent

```text
Review [scene or interaction] for [game and platform]. First make an event list without changing the game or generating assets. Inspect gameplay transitions, animation markers, VFX and the existing mixer, including synthesized sounds.

For each cue give its ID, code location, exact trigger and stop condition, purpose, current sound, linked visual, duration, mixer group, gain, loop or one-shot, and overlap rule. Mark keep, retune, replace, missing or intentionally silent. Identify the most important cue masked by other sounds.

Propose one small comparison against the current build. If asset production is in scope, reuse a suitable cleared file first. Otherwise use an available approved source such as local Mirli MCP. Write one physical description per effect, keep the scene's acoustic character consistent and audition alternatives at matched volume before expanding the set.

Use the existing playback path. Preserve mute and volume settings. Check rapid repeats, a missed attack, a confirmed hit, scene re-entry and pause/resume. Report observed results separately from proposed tests. Return changed paths, asset provenance, unresolved rights and how to restore the previous cue.
```

## Choose the playback rule

- Pickup or upgrade — fire once when the reward is committed. Ignore repeated overlap callbacks. Give a cancelled transaction a separate response.
- Repeated contacts — choose one variant per event, avoid immediate repeats and cap simultaneous tails. See [footsteps](footsteps.md) and [combat feedback](../rendering/impact-sync.md).
- Machinery or rain — keep one loop per active emitter. Start on entry, fade on exit and release on restart. Keep occasional clanks or thunder separate.
- Music — mark which game state owns the track. Test the [loop and transition](music-loops.md) with a warning playing over the busiest passage.
- Dialogue — keep one line per ID with its subtitle and speaker. Lower music during speech and restore it on completion or interruption. Use authorised voices.

## Keep a record

Example only. The gain is a starting value in decibels. For a [generated effect](mirli.md), save the actual model revision, terms URL, review date, prompt and seed per selected take.

```json
{"id":"pickup.cell","event":"inventory.added","file":"sfx/cell.wav","bus":"sfx","gain_db":-9,"loop":false,"max_voices":2,"on_limit":"fade_oldest"}
```

Adapted from the [original post](https://x.com/Maxdkhye/status/2134639995927548055) and [Mirli’s event workflow](https://github.com/mirli-ai/soundbox/blob/6f5e0f93debad73c66fd0b8e68ad74861dbe50ac/docs/AGENTS-SOUND-PASS.md). The prompt and playback rules are proposals.
