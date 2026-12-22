---
kind: Guide
status: Proposed
checked: 2026-12-20
days: 90
tech: Python, Markdown
tags: update refresh architecture knowledge base maintenance review watch new technology libraries prompt versions agent workflow
---
# Keep the library current

Keep one short answer per task, with links to dated evidence. A new release earns a comparison. A successful comparison earns a change to the recommendation.

## When you save something

Use the [capture prompt](capture.md) with a link, excerpt or local file. Record the proposed change in INBOX.md. Deduplicate by canonical URL, then by task. Link a translation to the existing claim. Retain differing details from earlier versions. Keep project-specific decisions in that project.

## Review a change

1. Run `python3 kb.py review` for overdue entries and open items. Add `--online` to check watched GitHub branches. Inspect the diff before acting. A network error leaves freshness unknown.
2. Compare the candidate against the current answer. Record the result, limitations and rollback. If a change is deferred or rejected, keep the reason.
3. Update dates only for claims checked. Advance a watched commit after resolving its impact. Keep old test links pinned.

## Reusable weekly review prompt

```text
Review this library for [active project or problem]. Run python3 kb.py review --online from the library. Read the inbox and inspect relevant upstream changes. Look beyond watched repos for one promising new tool, prompt or technique using primary sources from the last seven days. Do not assume that a search result is new.

Return up to three items. For each, give the current recommendation, new evidence with a dated link, likely impact, affected note and one comparison test. Put genuinely new candidates in INBOX.md. Keep existing guidance unless there is a verified reason to revise it. Report inaccessible sources explicitly. If nothing merits a change, say so.
```

## Decide with a repeatable test

- New technology or library — run the same fixture on the project’s pinned runtime. Compare correctness, integration work and time. Use the [known sheet](../2d-pixel/sample.md) for a sprite importer.
- New model or prompt — hold the reference images, model settings and budget fixed except for the variable being tested. Log accepted outputs, retries, cost and manual repairs. Keep the winning prompt with its input requirements and a failure case.
- New architecture — write the constraint, alternatives, trade-off and rollback. A single counter may need only a foreground layer. Try a bridge or overlapping floors before adopting per-pixel depth. Test old saves and old maps when formats change.

## Editing the library

- Copy a short note into `topics/<topic>/<task>.md`. The filename stem is its globally unique ID. Use lowercase letters, numbers and hyphens. For a new topic, add its folder name and display label to `TOPICS` in kb.py.
- Keep the header. Use a comma-separated `tech` list matching TECH.md or a dash for none. Put symptoms and synonyms in `tags`. Use an ISO date for `checked` and the review interval in `days`.
- Choose Workflow, Architecture, Prompt, Reading, Test or Guide. Use Draft for untried prompts, Proposed for designs, Source review for documentation, Code review for inspected code and Reproduced for a specific passing test.
- Write a title, a short summary and the steps with blank lines between them. Link evidence and give one failure check. For prompts, put the copyable text in one fenced block labelled `text`.
- For a lead, append a row to the topic’s `resources.md` under a level-two heading. Follow the existing columns. The title generates the ID. Use a dash for unknown HTTP status. For Via, add a Markdown reference definition for the discovery source or use a dash for a direct find.
- To watch a repository, add its public GitHub name, branch, reviewed commit and affected IDs to watch.json. Run `python3 kb.py build` and try a realistic lookup. INDEX.md, TECH.md and Field-guide.html are generated.

No background schedule is active. The reader is a snapshot. The watch command checks only named public repositories. New tools, posts and model behaviour require discovery and review.
