---
kind: Test
status: Reproduced
checked: 2026-12-20
days: 90
tech: Python, NB3
tags: test sprite sheet import animation metadata assembler topdown4 64px mirror benchmark verify
---
# Reproduce a known four-direction sheet

A good first test for a new importer or assembler is a sheet whose pixels are already known. This isolates packing and pivot problems from image generation.

## What passed locally

At [character revision 519beae](https://github.com/cayden970207/nb3-pixel-character-craft/tree/519beae0b306bdc26e19b371b8ad16fd8456d641), the six supplied half-strips produced a 512×256 sheet. It matched the [published sample](https://github.com/cayden970207/nb3-pixel-character-craft/blob/519beae0b306bdc26e19b371b8ad16fd8456d641/samples/topdown4/cn_wuxia_studio_64_walk_4dir.png) byte for byte after RGBA decoding. All eight W cells matched horizontal flips of the corresponding E cells. Metadata reported 64×64 cells, S/E/N/W rows, 100 ms per frame, zero clipped or empty frames and no floating-foot alerts.

## Repeat from a reviewed copy of that revision

Test environment used Python 3.13.14, Pillow 13.0.0 and NumPy 2.5.5. The command writes to a new output path. Keep existing work elsewhere.

```sh
uv run --no-project --with pillow==13.0.0 --with numpy==2.5.5 python3 tools/assemble_sheet.py --perspective topdown4 --archetype studio_64 --input-dir samples/topdown4 --prefix cn_wuxia_studio_64 --output out/check.png --emit-meta
```

Run this comparison in the same environment.

```python
from PIL import Image
a = Image.open("out/check.png").convert("RGBA")
b = Image.open("samples/topdown4/cn_wuxia_studio_64_walk_4dir.png").convert("RGBA")
assert a.size == b.size == (512, 256)
assert a.tobytes() == b.tobytes()
for x in range(0, 512, 64):
    east = a.crop((x, 64, x + 64, 128))
    west = a.crop((x, 192, x + 64, 256))
    assert east.transpose(Image.Transpose.FLIP_LEFT_RIGHT).tobytes() == west.tobytes()
```

This tests [assembly](https://github.com/cayden970207/nb3-pixel-character-craft/blob/519beae0b306bdc26e19b371b8ad16fd8456d641/tools/assemble_sheet.py) with supplied strips. Art generation, extraction from raw output, the single-card route, aesthetics and in-engine playback remain separate tests.
