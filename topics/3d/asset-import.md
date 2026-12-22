---
kind: Workflow
status: Source review
checked: 2026-12-20
days: 60
tech: glTF, Blender, Godot, Three.js
tags: 3d asset model glb gltfloader scale pivot texture export missing material draco compression mesh props
---
# Check a GLB in the target engine

Start with one asymmetric prop at a known size. If it looks right in the editor and wrong in the game, isolate the export, loader and scene settings before processing the whole kit.

## A small import test

1. In Blender, use a one-metre door with a hinge pivot, an arrow on the front and two distinct materials. Save the editable source and export an uncompressed glTF 2.0 binary. Record the exporter version and settings.
2. In Godot, import the GLB into an empty scene. Compare with a one-metre reference. Use separate glTF, binary and texture files when reviewers need to inspect the scene description or edit textures independently.
3. For Three.js, import `GLTFLoader` from `three/addons/loaders/GLTFLoader.js`. Load the same file with `loadAsync` and add the result’s `scene` to a lit test scene. Inspect failed network requests before changing materials.
4. Check size, facing, hinge rotation and both surfaces. Move the model into a clean test folder with only its declared dependencies and repeat. A missing texture here exposes an accidental local dependency.

## Before optimising

Keep the passing baseline. Change one setting at a time. For Draco geometry in Three.js, configure the decoder via `setDRACOLoader`. Compare cold load time and visual errors on the target device alongside transfer size. Revert if decoding or missing support defeats the saving.

The fixture is proposed. Check the project's engine version against [Godot’s format guide](https://docs.godotengine.org/en/stable/tutorials/assets_pipeline/importing_3d_scenes/available_formats.html) or [Three.js GLTFLoader](https://threejs.org/docs/pages/GLTFLoader.html).
