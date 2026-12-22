---
kind: Workflow
status: Code review
checked: 2026-12-20
days: 90
tech: Blender, Three.js
tags: mecha mech robot rigid parts hierarchy weapon mount shoulder cannon recoil pivot muzzle rail joint detaches xenovalt frame.gz
---
# Keep a rigid weapon attached to a moving chassis

Keep independently moving parts on separate pivots. Batch armour that moves together. Check the exported hierarchy before adjusting the animation.

## Export and load

In the Xenovalt example, `export.py` stores each joint’s bind origin in game space and mesh vertices relative to that origin. The loader in `model.ts` attaches each group to its parent. Here the bind axes are aligned, so its local offset is the child origin minus the parent origin. For rotated or scaled parent frames, transform into parent space first.

## Recoil and attachment

1. Check the parent chain. In `project-ac/xenovalt/game`, the twin rail and its hydraulic carriage share the dorsal module’s coordinate space. The rifle belongs to the right hand.
2. In `model.ts`, start from the rail’s bind offset each frame. Apply lift and recoil, then aim and stretch the carriage from its fixed anchor to the updated rail position. A fixed-length support can leave a gap.
3. In `main.ts`, check that shots start at the moving muzzle’s world position. In practice mode, compare rest, charge and peak recoil from the side. Check both the mount and the shot origin.

## Evidence

Inspected `project-ac/xenovalt/game/{export.py,model.ts,main.ts}` and decoded the local `frame.gz` header. All 29 parent chains terminate. `Twin rail` belongs to `Dorsal module` and `Rifle` to `Hand.R`. This verifies the stored hierarchy only. The motion check above is a separate test.
