---
kind: Workflow
status: Source review
checked: 2026-12-20
days: 30
tech: WebGL2, WebGPU, WGSL
tags: shader shaders water ocean 3d sea shallow waves foam caustics reflections refraction gpu performance
---
# Choose a 3D water reference

Pick the shot first. A shallow pond seen from above and a boat on the open sea need different visual cues.

- Shallow bed visible through water — inspect [Clearwater](https://github.com/Aureliengmz/clearwater). Its single WebGL2 example lets you isolate seabed distortion and moving light patterns.
- Open ocean, shoreline and wakes — inspect [Tidewater](https://github.com/dgreenheck/tidewater). It combines a WebGPU ocean with near-shore simulation. Check WebGPU availability and cold shader compilation time before adopting parts of that design.
- Pixel art with bridges or dry banks — start with the [water mask and depth checks](../2.5d/layers.md).

## Small comparison

Lock the camera, resolution and hardware. Frame one submerged rock and a dry bank. Record the flat-water baseline, then enable one effect at a time. Check the shoreline for colour bleeding, the rock for discontinuities and a slow pan for shimmer. Compare cold start separately from warmed frame times.

These are reference projects. No local GPU benchmark has been run.
