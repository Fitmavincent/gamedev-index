---
kind: Prompt
status: Draft
checked: 2026-12-20
days: 30
tech: NB3
tags: sprite character prompt NPC walk cycle walking pose mannequin pilot
---
# Test one sprite direction

Use with an approved original character image and a matching pose guide. This draft targets a humanoid top-down walk. Replace the brackets before use.

## Copy into a project agent

```text
Prepare a one-direction pilot for [original character]. The first reference [file] fixes face, palette, clothing and silhouette. The second [file] fixes pose, contacts, direction and frame order. List any missing inputs before generation.

Use topdown4, 64×64 final cells, east-facing walk, eight frames in two rows of four. Follow the pose guide exactly. Keep one scale and identical lighting. Keep the hands readable against the body. Use a flat #FF00FF key only if absent from the design. Exclude cast shadows, text, furniture and effects.

Recover the pixel grid, remove the key, and show a native-size loop and a nearest-neighbour enlarged contact sheet. Mark foot contacts. Flag clipping, stray background colour, identity drift, head shimmer and one-sided details that would break mirroring. Report model version, prompt revision, calls and retries. Stop after this direction for review.
```

Compare two prompts using the same design and pose sheet. Count usable frames before retouching. Record the failed attempt as well as the winner. See [character workflow](characters.md) and [the source templates](https://github.com/cayden970207/nb3-pixel-character-craft/blob/519beae0b306bdc26e19b371b8ad16fd8456d641/references/prompt-templates.md).
