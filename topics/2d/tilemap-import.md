---
kind: Workflow
status: Source review
checked: 2026-12-20
days: 60
tech: Tiled, LDtk
tags: tilemap tile map editor object layer collision spawn import json entities door offset alignment pivot
---
# Catch a tilemap import offset

Test a tiny map with a spawn, wall and door. Draw the imported markers over the game view to distinguish art offsets from collision or interaction errors.

## Build one fixture

Use an orthogonal grid of 16 px tiles. Place a 16×16 wall rectangle with top left at (32, 16), a spawn at (8, 24) and a door with a custom destination field. Save the source, export and importer version.

- Tiled — use an object layer. Rectangles start at the top left. With unspecified alignment on this grid, tile objects start at the bottom left. To cover that wall with a same-sized tile object, place it at (32, 32). Check tileset alignment before applying any correction. Isometric maps have a different default.
- LDtk — inspect the project's JSON version and layer instances. Check the door entity and destination field in the export before debugging runtime code. If using separate levels, check the level file too.

## Pass criteria

The actor spawns at the marker, stops at the wall and triggers the expected destination exactly once. Move the door one tile east and reimport. Its trigger must shift by 16 px and disappear from the old location.

This fixture is proposed. See [Tiled object placement](https://doc.mapeditor.org/en/stable/manual/objects/) and [LDtk JSON layout](https://ldtk.io/docs/game-dev/json-overview/).
