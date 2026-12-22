---
kind: Workflow
status: Source review
checked: 2026-12-21
days: 60
tech: Mirli, Web Audio
tags: game music BGM soundtrack combat music background music battle exploration looping audio loop seam gap click tempo BPM ambience ambient rain stems transitions crossfade
---
# Make game music and ambience loop cleanly

Choose the transition first. A short victory cue plays once, a room tone runs until exit, and a combat track may have to return to exploration at any bar. Test the exported asset inside the game.

## Brief the music

Use an instrumental model for a score. Name one style, the instruments, how they play, the tempo, key and production. Example trial for an arena game.

```text
Industrial electronic instrumental, 120 BPM, 4/4, D minor. Muted bass pulses and clipped metallic percussion under a sparse repeating synth figure. Steady eight-bar groove, dry mix, room for radio warnings. No build-up or final crash.
```

With [Mirli](mirli.md), confirm the selected model can cover the phrase plus editing room. Check the actual beat spacing. A prompt cannot guarantee tempo or a seamless return.

## Cut a musical loop

1. Mark a clean downbeat and the next matching phrase boundary. For a constant quarter-note tempo, seconds = bars × quarter beats per bar × 60 / BPM. Eight bars of 4/4 at 120 BPM span 16 s, or 768,000 sample frames at 48 kHz.
2. Cut up to the next downbeat, excluding its attack. Preserve reverb by blending the tail into the start on a copy. Recheck the beat. A long crossfade can double the drum attack.
3. For matched intensity layers, align stems from one arrangement and change their gains on a shared beat. For unrelated tracks, use a transition cue or fade at a phrase boundary. Check the terms of any separator model as well.

## Ambience and playback

- For a machine room, try a steady low fan hum at a fixed listening distance. Trigger occasional vent releases separately so one distinctive hiss never announces every wrap.
- In Web Audio, reuse the decoded buffer. Set `loop = true` and specify `loopStart` and `loopEnd` in seconds. Schedule matching layers at the same audio-clock time. Make a new source node after stopping one.
- Listen through five wraps in the packaged build. Check for a gap, repeated beat or volume jump. Enter and exit combat twice, pause, mute and restart. Listen for orphaned layers and check that a warning remains audible during the loudest passage.

## Evidence

[Mirli music controls](https://github.com/mirli-ai/soundbox/blob/6f5e0f93debad73c66fd0b8e68ad74861dbe50ac/docs/GENERATING-MUSIC.md) and [Web Audio buffer playback](https://developer.mozilla.org/en-US/docs/Web/API/AudioBufferSourceNode) describe the tools. The prompt and listening test are proposed.
