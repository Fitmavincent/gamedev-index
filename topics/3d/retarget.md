---
kind: Workflow
status: Source review
checked: 2026-12-20
days: 60
tech: Godot
tags: 3d skeletal animation rig rigging retarget retargeting skeleton humanoid biped mocap bones pose hands twisted walk cycle
---
# Retarget one humanoid walk in Godot 4

Matching bone names can still leave a wrist twisted. Check bone hierarchy and rest transforms before editing the clip or repainting skin weights.

## Isolate the failure

1. Play the original clip on its source skeleton. Save reference frames at left and right foot contact. If the source already fails, fix the clip first.
2. In Advanced Import Settings, select each Skeleton3D. Under Retarget, configure its BoneMap against the same SkeletonProfileHumanoid. Check hips, spine and left/right limb mappings. Use a suitable custom profile for a different body plan.
3. Compare rest poses and orientations. Review rest adjustments on a copy before reimporting. Keep the original import settings so the change can be reversed.
4. Play one cycle on the target. Compare elbows, wrists and planted feet at both contacts. If the bones move correctly but the mesh pinches, inspect weights. For whole-body drift, check whether both the clip and controller translate the character.

Record the two rig revisions, profile, engine version and a failing frame before processing more clips. This is a proposed test based on [Godot’s skeleton retargeting guide](https://docs.godotengine.org/en/stable/tutorials/assets_pipeline/retargeting_3d_skeletons.html).
