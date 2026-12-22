---
kind: Architecture
status: Proposed
checked: 2026-12-20
days: 90
tech: -
tags: gameplay finite state machine fsm interaction sitting chair actor cancel transition npc reservation animation seat race
---
# Keep a seat interaction interruptible

Use one state per actor and one owner per seat when two actors can compete for a chair. A single scripted cutscene can use a simpler sequence.

## Transitions for the café example

1. Free → approaching. Claim an available seat by prop ID before walking to its [anchor](../2.5d/layers.md). Reject the second claim if another actor already owns it.
2. Approaching → seated. At arrival, recheck the claim and current anchor. If the chair moved, recalculate the route. If it disappeared, cancel.
3. Seated → leaving. Choose an unblocked standing point. Hold the claim until the actor clears the chair.
4. Leaving → free. Release the claim and restore movement. Cancellation and actor removal use the same cleanup. Only release a claim that still belongs to this interaction.

## Test the failure path

Start two actors on the same tick. Remove the chair during approach, then create a new chair and deliver the old arrival event late. The stale event must have no effect. Both actors should be able to move and the new chair should be available.

This is a proposed design for the [café pilot](../2.5d/cafe.md). An interaction ID distinguishes retries by the same actor.
