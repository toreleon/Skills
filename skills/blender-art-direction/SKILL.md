---
name: blender-art-direction
description: Design a coherent Blender look for a game or film. Use for 2.5D illustration, painted materials, stylized 3D, palette matching and unwanted differences between gameplay art and cinematics.
---

# Blender Art Direction

## Translate references into decisions

Inspect a representative gameplay image and the closest shot. Keep one authority for silhouette, another for surface treatment if necessary. Record camera height, light direction, the darkest visible value, skin tone, a saturated accent and the screen size at which the player recognizes the object. If no approved art exists, mark the first treatment provisional.

1. Stage a neutral gray blockout. At thumbnail size, check that the hand and handle separate from the background. Reserve the highest local contrast for the point of interaction.
2. Choose the representation per layer. Paint distant cards for locked views. Use geometry for rotating edges and openings. Use Grease Pencil strokes for authored lines when they must track a drawing or a particular view. Check stroke width after the final camera move.
3. Lock the scene view transform, exposure and display target before comparing swatches. Treat color textures as sRGB and masks as non-color data. Render one fixed frame per variation. Vary a single feature at a time.
4. Review the neutral, action and end poses beside the original artwork. Reduce procedural noise if it crawls in motion. Preserve wide value groups when removing detail for mobile.

## Painted shader example

In Blender's Python environment add this skill's scripts directory to sys.path. [ink.py](scripts/ink.py) creates an editable emission material with world-space directional shading and object-relative noise. Run this on a copy of the mesh with an empty material slot list.

```python
from ink import paint
bronze = paint("Bronze", [(0, "081b23"), (.52, "41635c"), (1, "f7c876")])
obj.data.materials.append(bronze)
```

Use axis="Z" for a vertical gradient on a sky card. Use grain=0 for flat proofs. The emission treatment does not respond to scene lights. For relighting or real-time use, prepare a separate Principled material or bake the approved appearance into textures and compare in the destination renderer.

Deliver the look reference, palette values, material names, view settings and matched camera proofs. Flag intentional differences in the runtime version.
