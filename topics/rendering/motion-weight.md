---
kind: Workflow
status: Source review
checked: 2026-12-21
days: 90
tech: -
tags: game feel impact feedback squash and stretch ease easing spring jump landing animation recoil kickback weapon recoil cannon parry damping mecha 后坐力 回弹 缓动
---
# Give landings and recoil a sense of weight

Choose what can move. A soft sprite can change shape. For a rigid mecha, compress the leg joints or slide a weapon carriage while keeping armour proportions and collision stable.

## Squash and stretch

[Card 8](https://x.com/noahduck283/status/2134521137015173603) suggests a compressed pose at contact, extension near 90 ms and settling by 210 ms. Its example scale factors of 0.75, 1.3 and 1.08 describe compression, extension and overshoot. Treat them as separate trials. A simpler landing starts at (1.25, 0.8) and eases back with a small overshoot over 140 ms.

Anchor the feet. For a 2D visual, animate positive vertical scale `y` and derive horizontal scale `1/y` at each sample to preserve area. For a 3D volume with equal lateral scaling use `1/sqrt(y)` on each lateral axis. Keep the gameplay collider independent. At native pixel resolution check for a shifting foot or uneven outline.

## Recoil direction and recovery

[Card 10](https://x.com/noahduck283/status/2134521137015173603) proposes 4 reference pixels for a light weapon, 16 for a heavy cannon and 24 for a parry. Begin on discharge, inspect the kick near 60 ms and settle by 180 ms. A parry follows contact and uses the opposing force direction.

For a gun, apply `offset = -normalize(shotDirection) × positiveDistance`. Negating both direction and distance pushes forward. Transform into the mount’s local space. Offset from the current animated pose and cap repeated impulses. See [rigid weapon mounts](../3d/rigid-mounts.md).

## Replay test

Compare one shot, a held burst and a cancelled charge. Check that the barrel moves back, the muzzle stays attached and the pose returns without drift. For purely cosmetic recoil, the aim solution and damage must match the baseline. Keep intentional gameplay recoil as a separate change.
