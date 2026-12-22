---
kind: Workflow
status: Source review
checked: 2026-12-21
days: 90
tech: -
tags: coyote time jump buffer input buffering input queue missed jump swallowed controls platformer ledge landing combo parry latency responsiveness game feel 土狼时间 输入缓冲 手感
---
# Catch late jumps and early button presses

Coyote time remembers permission after leaving a ledge. An input buffer remembers a request before permission returns. Keep the timers independent and consume a request once.

## Starting windows

- Ledge grace — compare 60, 100 and 150 ms. Check whether the last setting allows an implausible mid-air takeoff. The illustration’s 120 ms jump is outside the middle preset.
- Early input — try 100 ms for jump, 150 ms for a follow-up attack and 80 ms for parry. The source also suggests a 120 ms jump trial. Watch for old commands firing unexpectedly as the buffer approaches 200 ms.
- BREAKWATER already sets 95 ms of grace and 140 ms of jump buffering in `project-ac/game.ts`. Its jump also checks energy and heat. Compare those constraints before extending either window.

## Consume exactly once

Record the press edge, including one arriving between physics ticks. On an unintentional departure from supported ground, start the grace timer. On each simulation step, resolve support and action permissions before testing the buffered request. Use the same time base for both timers.

```text
if jumpPending and now <= pressExpiry and jumpAllowed:
    if grounded or (graceActive and now <= graceExpiry):
        consume request and grace
        spend jump cost once
        launch and clear grounded
```

An intentional launch must not re-arm grace. Clear stale requests on death, scene change and menu entry. Define whether buffered actions age during [hitstop](combat-timing.md). Holding a key should only auto-repeat by design.

## Boundary test

With 100 ms windows, test a press 80 ms before landing and 80 ms after walking off. Each should launch once. Repeat at 120 ms on both sides with no other jump available. Expect neither to fire. Log simulation timestamps and repeat with different display rates. Verify that a buffered parry still obeys its recovery rules.

[Cards 3 and 4](https://x.com/noahduck283/status/2134521137015173603) supply tuning ideas. The pseudocode and boundary tests are proposed.
