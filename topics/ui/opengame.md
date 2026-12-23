---
kind: Workflow
status: Source review
checked: 2026-12-23
days: 60
tech: OpenGame GUI, MCP
tags: game UI reference database search opengame GUI interface inspiration HUD inventory screens loadout mecha garage hangar screenshots API CLI gameplay clips
---
# Find game UI references with OpenGame GUI

Search for one design decision, such as where to show boost heat while aiming. Compare two small previews. Keep the set ID, screen ID, page link and one observation. The screens and clips are generated concepts. Use actual game footage or a playable build to verify behaviour and timing.

## Public search

The [gallery](https://opengame.io/gui) and read-only search worked without an API key. This example needs curl and jq. It prints only IDs and preview URLs, and rejects ignored filters.

```sh
curl -fsS 'https://gui.opengame.io/v1/search?type=hud,loadout&q=armored%20core&limit=2' |
  jq -er 'if (.not_understood | length) > 0 then error(.hint)
          else .results[] | [.set, .screen, .image_480] | @tsv end'
```

- Use `/v1/types` to choose filter keys. Try `type=inventory&style=pixel-art` or `type=hud&style=sci-fi&view=third%20person`. Broad text can match incidental words such as “mechanical”. Multiple screens can come from one set.
- For a consistent flow, take the selected set ID to `/v1/sets/{set}`. For alternatives, compare different set IDs. Use `image_960` only when checking detail. Save `page` for the project handoff.
- Check `video.from_screen` against `screen` before treating the set’s clip as a motion example. The small preview is silent. A set’s HUD clip cannot demonstrate its loadout navigation.

## Agent access

If connected to `https://gui.opengame.io/mcp`, use `list_types`, then `search_screens` or `search_sets`. Follow with `get_screen` or `get_set` for one candidate. Use `get_gameplay_video` only for motion. Personal saves via `get_my_library` require authentication. The documented CLI equivalent for a pixel inventory is `npx @opengamehq/cli gui search inventory --style pixel-art`. Neither client is required for the HTTP example.

## Verified on 2026-12-23

The query matched five screens in one set. The first two showed a combat HUD and saved builds. Only the HUD matched the clip. A deliberate `type=hudd` typo returned HTTP 200 with the filter dropped and 15,112 possible results. Check `not_understood` even on success. Only public HTTP lookup and preview inspection were tested.

The [announcement](https://x.com/0xrishi/status/2135016470954271008) describes unlimited use. The [API documentation](https://github.com/opengamehq/game-ui-database/blob/0c4c310a10236f15610d1aed2960c2b1ca4a3657/README.md#api) specifies 300 requests per minute per address. Review the [database licence](https://github.com/opengamehq/game-ui-database/blob/0c4c310a10236f15610d1aed2960c2b1ca4a3657/LICENSE.md) before redistributing anything. It restricts resale and grants no rights in the games named as inspiration.
