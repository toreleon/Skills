---
name: blender-game-export
description: Prepare Blender assets and clips for Godot, Three.js or another glTF 2.0 runtime. Use for GLB export, root transforms, animation drift, material portability, draw calls and engine checks.
---

# Blender Game Export

## Plan the runtime asset

Define the named root, world units, axes, collision requirements, clip names, attachment points, origins the game queries and target size budget. Keep the cinematic source and runtime asset separate. Decide between sprite strips for a fixed viewpoint and live geometry when the viewpoint, lighting or grip changes.

1. Isolate the export collection. Include every necessary parent, control dependency and skin. Exclude reference meshes and helpers that gameplay never uses. Check normals, nonuniform scale, UVs and bone weights before baking.
2. Prefer portable Principled materials or baked textures. Treat procedural ramps and geometry nodes as authoring data. Validate color space, normal maps and transparency in the runtime.
3. For one continuous action, export a single sampled scene clip with the first sample at zero. Preserve distinct clips for other actions by exporting them separately or using a named action workflow. Check events with seconds = (frame - first) / fps.
4. Test the raw file first. Measure triangles, material slots, draw calls and load time. Merge only static children that never need separate transforms or identifiers. Compress only after checking decoder support. Re-run the same tests after optimization.

## Single clip exporter

[export_glb.py](scripts/export_glb.py) uses Blender 4.3's bundled glTF exporter in a fresh background process. Open a saved source and supply a visible self-contained collection and new output file.

```sh
blender -b Ferry.blend --python-exit-code 1 -P scripts/export_glb.py -- Bell Bell.glb
```

The helper converts static curves and exports the scene range. It does not save changes to the source. Optional --palette replaces material nodes in memory with viewport colors for a geometry preview. Optional --join-static joins eligible sibling meshes under an empty and discards their individual names. Avoid it for sockets, collision proxies and independently addressed meshes. The helper does not create collisions, LODs, textures or production shader equivalents.

Import the GLB into the target engine. Check the node hierarchy and clip count. Play the clip, seek to rest, first contact and settle, then compare a named attachment in consistent coordinates. Check collisions and shadows separately. Report exact runtime version, measured errors and remaining visual or performance checks.
