---
name: blender-character-rigging
description: Build and diagnose Blender character rigs with inverse kinematics. Use when fingers slide off handles, elbows flip, feet drift, or an arm needs to reach a moving prop.
---

# Blender Character Rigging

## Define the control hierarchy

Inspect rest pose, applied scale, handedness and joint axes. Retain any existing production rig and actions. Test changes in a duplicate. Record rest, reach, contact, maximum force, release and recovery poses.

- Put the wrist socket in the palm's local frame. Let a single grip control drive both the prop contact and the wrist offset during the hold. Keep finger curl independent. Do not make the target depend on a bone it solves.
- For a full character, place a pole target in the bend plane and check the pole angle through extension. Give the elbow a preferred bend. Lock feet during weight transfer. Preserve knuckle lengths and the thumb's opposing grip.
- Use rigid parenting for hard cuffs, normalized deformation weights for skin and corrective shapes for collapsing joints. With a Child Of switch preserve the world pose by setting the inverse or baking visual transforms at the switch.
- Check elbow direction, palm roll, sleeve volume and fingertip clearance on the frames just before and after attachment. A small wrist error alone is insufficient.

## Quick reach rig

[arm.py](scripts/arm.py) builds a two-bone arm initially pointing along local +X with a bend in XZ. Use Blender's Python environment in Object mode. Import the module from this skill's scripts directory. Supply an existing external target object and world-space shoulder position.

```python
import arm
rig = arm.build("Reach", shoulder, target, lengths=(.32, .28))
misses = arm.check_reach(rig, target, range(1, 73), tolerance=.002)
if misses:
    raise ValueError(misses[:3])
```

For a planar shot keep the target in the initial plane. For full 3D movement add a pole and validate it. Check that shoulder-to-wrist distance stays between the difference and sum of the segment lengths. Move the torso or blocking for unreachable poses. Leave stretch off for this test.

Return the control names, reach errors, reviewed poses and any untested deformation or export concerns.
