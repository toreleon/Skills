---
name: blender-environment-design
description: Build and audit reusable Blender environments for interactive scenes or cinematic shots. Use for set layout, depth layers, anchor placement, prop variants, scale and parallax.
---

# Blender Environment Design

## Lay out the set

1. Inventory the playable camera, walkable area, foreground occluders and all objects that change. Work in a new scene or a copy. Declare units and a world origin. Use a known doorway or character height to establish scale.
2. Separate the permanent set, state variants, interaction controls, collision proxies and atmosphere into collections. Name attachment empties by role. Put the rotation origin on the actual hinge. Keep a second anchor where the hand makes contact.
3. Block near, middle and distant planes. At each camera extreme, check exposed card edges, floating feet and foreground tangents. A reverse shot may require a modeled back surface. Give props that cross a silhouette real depth.
4. Make a clean plate before installing a removable item. Share a transform between its empty, installed and spent variants. Give the foreground lip of a socket its own geometry so a key can pass behind it. Keep only one visible owner for each prop.
5. Inspect occlusion and shadows in every state. Keep click regions in projected scene coordinates, accounting for viewport fit and cropping.

## Verify anchors

[layout.py](scripts/layout.py) reads evaluated scene origins. From the skill directory run the following with Blender 4.3 or a compatible build.

```sh
blender -b Pier.blend --python-exit-code 1 -P scripts/layout.py -- Support Pivot BellRoot
```

For regression checks, call inspect_layout(names) before and after a state change. Pass the reports to compare(current, baseline, tolerance=.001) for a list of moved or missing anchors. Distances are in scene units. Compare the same unit scale and frame. Include fixed anchors only in a drift check. For animated parts, compare travel against the design range.

Return a set map, attachment names, variant visibility table and a list of any camera exceptions. A passing origin check does not prove that geometry is free of intersections.
