---
kind: Test
status: Reproduced
checked: 2026-12-21
days: 60
tech: Mirli, MCP
tags: audio QA quality WAV silence silent clipping distortion too loud true peak retry retried LUFS clicks stereo phase samples short UI sounds
---
# Diagnose silent, clipped or loud Mirli takes

Inspect the raw render and the delivered sound separately. A retry may fix a defective render. Excess gain after rendering needs a mix adjustment. Only the isolated meter results below were reproduced.

## Decide whether to regenerate

- Inspect each returned sound’s `quality.verdict`, `reasons`, `true_peak_db`, `lufs` and `retried` when available. Missing quality data means unchecked. Listen to warnings. Hold failed takes out of the build until investigated.
- The reviewed generation service retries an empty, silent or repeatedly flat-topped raw take **once** with a fresh seed. Supplying a seed pins the first variation and skips that automatic retry for it. Subsequent variations use new seeds. A second attempt can still fail.
- If the raw sound is good and the processed file is too loud, review normalisation and gain. If individual files pass but a burst distorts, check simultaneous voices and meter the combined output. Keep the attack audible under music. A pass says nothing about timing or a clean loop.

## Seven synthetic checks

Node 22.14.0, 48 kHz, Float32 samples. Called `modelFaults(raw, 48000)` and `analyseRender(raw, final, 48000)` on isolated source functions. Baseline was a one-second mono 440 Hz sine with peak amplitude 0.2. Final equals raw unless specified.

- Baseline passed at −17.7 LUFS and −14 dBTP.
- At 200 ms it passed with null LUFS. This meter skips integrated loudness below 400 ms.
- At 40 ms it reported silence despite a −14 dBTP peak. The detector needs a complete 50 ms block. Check a very short UI tick by ear.
- Zeroed raw samples with a clean final still failed for silence.
- Raw baseline multiplied by five and clamped to ±0.45 with a clean final failed for clipping.
- Clean raw with final amplitude 0.99 failed at −0.1 dBTP and −3.8 LUFS. No raw fault was flagged.
- Stereo with one channel inverted failed for silence. Check channels separately and in mono before discarding a wide effect.

## Scope and sources

The inputs test edge cases, including buffers shorter than a normal generation request. These results describe [QA version 1](https://github.com/mirli-ai/soundbox/blob/6f5e0f93debad73c66fd0b8e68ad74861dbe50ac/server/src/audio/qa.ts#L124-L237) with the [meter functions](https://github.com/mirli-ai/soundbox/blob/6f5e0f93debad73c66fd0b8e68ad74861dbe50ac/server/src/audio/dsp.ts#L424-L625). The [retry path](https://github.com/mirli-ai/soundbox/blob/6f5e0f93debad73c66fd0b8e68ad74861dbe50ac/server/src/service.ts#L899-L959) was inspected only. No inference, playback or game mix was tested.
