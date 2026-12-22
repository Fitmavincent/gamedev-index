---
kind: Prompt
status: Draft
checked: 2026-12-21
days: 90
tech: -
tags: game feel impact and feedback impact feedback game juice combat tuning playtest heavy hit prompt polish weightless floaty sluggish 打击感 手感 反馈
---
# Tune game feel, impact and feedback

Pick a symptom and replay one action before tuning. The [ten reference cards](https://x.com/noahduck283/status/2134521137015173603) supply starting values. They give no named game builds, measurement method or reference resolution.

## Route by symptom

- A hit feels weightless or the next swing misses — [telegraphs, hitstop and knockback](combat-timing.md), cards 1, 5 and 6.
- The game drops late jumps or early commands — [coyote time and input buffers](input-grace.md), cards 3 and 4.
- Contact is hard to see or the screen becomes busy — [camera shake, hit flash and particles](../rendering/hit-vfx.md), cards 2, 7 and 9.
- Landings look stiff or a cannon feels loose — [squash, stretch and recoil](../rendering/motion-weight.md), cards 8 and 10.
- A miss sounds like a hit — [sound and VFX timing](../rendering/impact-sync.md).

## Copy into a project agent

```text
Investigate [symptom] on [one action]. Record the existing timing, units, camera scale and trigger conditions. Identify the first cue the player can perceive and the next legal input. Read only the relevant game-feel note.

Replay a miss, a normal result and a fast repeat under identical conditions. Change one variable. Compare the baseline and trial at 30, 60 and 120 Hz where supported. Log contact, feedback onset, recovery, accepted inputs and duplicate events. Keep animation, damage and input rules unchanged unless they are the variable under test.

Check readability with sound muted and with shake and flashes disabled. Report whether the outcome is easier to identify, any cost to aim or control, and how to undo the change. Keep the baseline when the trial provides no clear benefit.
```
