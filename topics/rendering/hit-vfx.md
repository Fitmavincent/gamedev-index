---
kind: Workflow
status: Source review
checked: 2026-12-21
days: 90
tech: -
tags: impact feedback VFX game feel hit flash hitflash screen shake camera shake trauma particles spark burst debris shockwave afterimage dash trail crit shield break readability reduced motion 震屏 镜头震动 命中白闪 粒子
---
# Make hits readable with shake, flash and particles

Start with the contact point visible. Add one effect at a time and keep the smallest combination that communicates the result. The figures in [cards 2, 7 and 9](https://x.com/noahduck283/status/2134521137015173603) are proposed comparisons. Camera scale and display resolution matter.

## Camera shake

Try a peak of 2 reference pixels for a small jolt, 6 for a heavy hit and 14 for a rare blast. The first card also pairs a heavy hold with 4 px. Compare 4 and 6 independently. Inspect decay at 80 ms and settle by 180 ms.

One implementation adds bounded intensity on impact, then samples signed noise on each axis. Scale by `peak × intensity²` as intensity decays toward zero. Clear the offset at the deadline. Apply it to the current base camera each frame so it cannot accumulate drift. Keep the aim ray and HUD stable. In 3D measure projected displacement before converting pixels to camera movement.

## Hit flash and trails

The card lists 33 ms normal, 50 ms critical and 100 ms shield break. Its separate three-frame suggestion conflicts with 100 ms at 60 Hz, which spans six frames. Try a local tint or outline and let shield fragments carry the longer cue. Up to three fading dash silhouettes can show direction. Restore the original material on interruption and object reuse.

A frame count alone cannot establish flash safety. Evaluate overlapping effects during rapid fire. Reduce contrast, area and repetition. Offer reduced flashes and a zero-shake setting with a persistent shape cue. See [Xbox guidance on flashing](https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/118).

## Particle budget

Compare 8 sparks for light contact, 24 for heavy and 60 for a finisher. Start at contact, spread along the impact direction, check the silhouette at 120 ms and fade by about 350 ms. Add one expanding ring only if it clarifies the event. The suggested gravity of 600 has no defined world scale.

Test four simultaneous hits near a warning marker. Cap total live particles, reduce secondary debris first and verify the next attack remains visible. Compare [audio timing](impact-sync.md) before adding more particles.
