---
kind: Workflow
status: Code review
checked: 2026-12-21
days: 30
tech: Mirli, MCP
tags: mirli soundbox local offline AI audio generation sound effects SFX music game sounds WAV model licence license commercial use TTS NPC speech voices variations seed
---
# Generate a single game sound with Mirli MCP

Use Mirli to prepare audio files during development. Ship approved assets through the game’s existing build. If the current sound already communicates the event, keep it.

## Check the tool and model

1. Start with the [event list](sound-pass.md). Check the running desktop app’s Agents page. Its default HTTP endpoint is `http://127.0.0.1:17494/mcp`. The [reviewed stdio bridge](https://github.com/mirli-ai/soundbox/blob/6f5e0f93debad73c66fd0b8e68ad74861dbe50ac/docs/MCP-CONNECT.md) exposes fewer tools and omits some metadata. Inspect the connected client’s tool names.
2. Search `mirli.list_sounds` by tag or name. For new sounds, call `mirli.list_models`. Pick an installed or loaded local model by explicit ID. Check task, intended use, maximum duration and supported controls. Check whether it bills per render before naming a model. Local inference requires downloaded weights.
3. For `gen`, distinguish effects from music. Candidates in the reviewed catalogue include MiDashengLM-Gen for effects and Stable Audio 3.0 Small Music for instrumentals. For NPC speech use a `tts` model and `mirli.speak`. Keep acting instructions out of spoken text and get permission for any voice likeness.
4. Check the publisher’s terms for the exact model and inputs. Treat `commercial_use` as a filter. Resolve conditional or unknown terms before release. The app’s MIT licence covers its code.

## Pilot an effect

Describe one material, movement, distance and space. Example arguments for `mirli.generate` after substituting the model ID.

```json
{
  "model": "<verified local SFX model ID>",
  "prompt": "A steel latch snaps shut beside the pilot, crisp strike with a short muted rattle inside a padded cockpit.",
  "duration_s": 0.7,
  "variations": 3,
  "tags": ["cockpit", "latch_close"]
}
```

The reviewed input accepts 0.5–300 seconds within the model limit and 1–4 takes. For a shorter click, trim a longer render. Send one event at a time. For controlled edits, use a seed-capable model, one take and a fixed seed. Change only one prompt detail.

## Accept a take

Check [quality and retries](audio-qa.md). Compare the attack and decay in play. Save the selected WAV, actual duration, sample rate, sound ID, settings, seed and rights record. The returned path belongs to the server machine. Package a project copy, then test with Mirli closed.

## Evidence

The [post](https://x.com/Maxdkhye/status/2134639995927548055) led to [MCP inputs](https://github.com/mirli-ai/soundbox/blob/6f5e0f93debad73c66fd0b8e68ad74861dbe50ac/docs/MCP-SOUNDS.md), [model choices](https://github.com/mirli-ai/soundbox/blob/6f5e0f93debad73c66fd0b8e68ad74861dbe50ac/docs/MODELS-BY-TASK.md), [licence guidance](https://github.com/mirli-ai/soundbox/blob/6f5e0f93debad73c66fd0b8e68ad74861dbe50ac/docs/MODELS-LICENCES.md) and [server code](https://github.com/mirli-ai/soundbox/blob/6f5e0f93debad73c66fd0b8e68ad74861dbe50ac/server/src/mcp/server.ts#L1440-L1518). No model was run.
