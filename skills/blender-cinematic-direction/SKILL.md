---
name: blender-cinematic-direction
description: Direct and verify Blender camera shots, framing, pacing and screen direction for game cutscenes and video. Use for storyboards, lens decisions, camera markers and action continuity.
---

# Blender Cinematic Direction

## Stage for the audience

Record the viewer's location, what they must see and when control returns. Start with a locked camera. Decide whether a move reveals something that the still misses. Set the render aspect, pixel aspect, sensor fit and lens before blocking.

| Beat | Example coverage | What to check |
| --- | --- | --- |
| Setup | Medium view showing hand, rope and bell | Spatial relationship and approach direction |
| Load | Push toward the gripping fingers | Fingers close before the load moves |
| Strike | Hold or cut on contact | Visible cause, readable motion arc, matching sound onset |
| Return | Settle on the new state | Final composition aligns with the playable scene |

Use a perspective lens for depth cues or an orthographic view to match a flat plate. Preserve eyelines and action direction across cuts. Bind cameras to named timeline markers for shot changes. Keep the camera still across a precise contact unless a move improves its readability. Check the focus plane at the working distance. Use motion blur only after approval of silhouettes.

Write the viewer's discovery for each cut. Test two shot orders at the intended eye height. Compare projected grip displacement with the camera fixed and animated. Review deformed fingers and contact shadows on the rendered surface. An origin inside the safe area cannot establish a convincing grip.

## Evaluate the active camera

[framing.py](scripts/framing.py) prints projected coordinates at named origins. Run in this skill's directory.

```sh
blender -b Pier.blend --python-exit-code 1 -P scripts/framing.py -- 1,35,36,37,96 Pivot LineTop
```

Coordinates start at the top left. The default inset is five percent per side. Adjust sample(names, frames, margin) to match the delivery crop. The check covers depth clipping and origin bounds for standard orthographic and perspective views. Inspect rendered silhouettes, occlusion, subtitle space and lens effects separately. Check the actual output again after reframing for portrait.

Deliver a shot list with camera names, inclusive frame ranges, lens, reason for each cut, focus target and unsafe samples.
