# Game development knowledge base

Browse [by topic](INDEX.md) or [by technology](TECH.md). The [offline field guide](Field-guide.html) combines both filters and lets you copy a note, prompt or resource. Open it in a browser without a server.

## One question, one note

From this folder, use Python 3.10+ with no additional packages. Search prints up to three short matches. Fetch just the entry or section you need.

```sh
python3 kb.py find "walking sprite"
python3 kb.py get characters --section motion
python3 kb.py find "rigging" --topic 3d --limit 1
python3 kb.py find "depth" --tech Godot --json
python3 kb.py get sprite-prompt --prompt
```

Search reads the editable Markdown directly. Each note has one home, a unique ID and zero or more technology tags. A Godot query can find both 3D retargeting and 2.5D occlusion. Authors appear in the evidence.

## Using it from project-ac

Keep one shared copy of `gamedev-index` beside `project-ac`. For a single task, paste this into a chat opened at the game project root.

> In xenovalt/game, review how the shoulder cannon stays attached during recoil. Use ../gamedev-index/kb.py to find the closest Three.js note. Compare it with export.py and model.ts. Explain what to check before changing the recoil distance. Leave the game unchanged.

The agent can run these commands from `project-ac/`.

```sh
python3 ../gamedev-index/kb.py find "shoulder cannon recoil" --tech Three.js --limit 1
python3 ../gamedev-index/kb.py get rigid-mounts --section recoil
```

For repeated use, put the following block in the game project's root `AGENTS.md`. Adjust the path if the folders move. An absolute path also works when starting inside a nested game folder.

```md
## Shared game development references

For game development tasks, run `python3 ../gamedev-index/kb.py find "task or symptom" --limit 2` from the project root when useful.
Read the best match with `python3 ../gamedev-index/kb.py get ID`. Use `--section KEYWORD` for a single section.
Prefer this project's code, formats and pinned versions. Skip unrelated results and the full HTML reader.
```

For Xenovalt, the [rigid mount note](topics/3d/rigid-mounts.md) applies to its custom frame format. The [GLB guide](topics/3d/asset-import.md) applies when importing a separate glTF asset.

## Reading the evidence

A lead is a resource to investigate. Drafts and proposals still need trials. Source and code reviews describe what was read or inspected. A reproduced result covers the stated fixture only. For example, the [sprite sheet test](topics/2d-pixel/sample.md) checked assembly from supplied strips. Image generation and engine playback still need separate checks.

## Updating the library

1. Use the [capture prompt](topics/agents/capture.md) to compare new information with the existing answer. Keep unresolved changes in [INBOX.md](INBOX.md), outside normal search.
2. Follow the [editing guide](topics/agents/maintain.md). Edit the source under `topics/`. Run `python3 kb.py build` to refresh both indexes and the reader. Use `python3 kb.py build --check` to check them without rewriting. Run `python3 -m unittest` to test ranking, filters, partial reads and reader links.
3. Run `python3 kb.py review` for overdue entries and open questions. Add `--online` to check the public GitHub branches in [watch.json](watch.json) against reviewed commits. The check only reports changes. No background schedule is active.
