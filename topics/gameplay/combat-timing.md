---
kind: Workflow
status: Source review
checked: 2026-12-21
days: 90
tech: -
tags: game feel impact combat feedback hitstop hit stop freeze hitlag hitstun stun stagger knockback pushback telegraph telegraphing windup anticipation dodge boss attacks melee combo guard break 打击感 顿帧 击退 硬直 前摇
---
# Tune telegraphs, hitstop and knockback independently

A telegraph gives time to decide. Hitstop holds the contact pose. Hitstun limits the victim’s response. Knockback changes spacing. Compare one variable per run. Values from [cards 1, 5 and 6](https://x.com/noahduck283/status/2134521137015173603) are trial settings without measured game provenance.

## Telegraph the threat

Try 250 ms for a quick enemy tell, 450 ms for a heavy attack or 750 ms for a boss move. One alternative shows windup at 0, an accent at 260 and a strike at 400 ms. That leaves only 140 ms after the accent. Make the early silhouette and rising sound readable. Align the damage window with visible contact. Cancel all warnings on interruption.

Measure from the first distinguishable cue to the last viable dodge, including dodge startup. Test a new player with sound off. The card's 200 ms caution is a design heuristic. Keep player input responsive when changing enemy tells.

## Hitstop on contact

Try 30 ms light, 65 ms heavy or 110 ms finisher. Compare light attacks against zero and watch for sluggish repeated hits near 40 ms. A time scale of 0.05 is near-freeze. End it using elapsed unscaled time. Prefer a local pose hold when other players or projectiles must keep moving.

Resolve damage once, capture the contact pose and play the [impact cue](../rendering/impact-sync.md) immediately. Keep reading inputs. Bound repeated holds and clear them on reset. In BREAKWATER, `project-ac/game.ts` already sets 34/66 ms for blade strikes and 81/106 ms for pile hits. Compare those first.

## Knockback and hitstun

Trial control locks are 120 ms light, 280 ms heavy and 500 ms guard break. Decide whether stun starts after the hold. Check follow-up reach and the earliest escape against a wall and in open space. Reduce displacement if the next swing whiffs. Limit repeated locks if the target cannot recover.

The example gives 320 px/s and a decay factor of 0.85 without a time unit. Assuming 0.85 per 60 Hz step, use `k = -60 × ln(0.85)`, `f = exp(-k × dt)`, then `x += v × (1-f) / k` before `v *= f`, with seconds for dt. Integrating exactly 280 ms without collisions gave 30.68 px at 30, 60, 120 and 144 Hz. Only the arithmetic was tested. Choose speed from actual weapon reach in project units.
