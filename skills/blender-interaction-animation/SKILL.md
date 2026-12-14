---
name: blender-interaction-animation
description: Animate physical item interactions in Blender and map them to game input. Use for a rope through an eyelet, bell pull, turning key, snapped latch, release physics or contact audio.
---

# Blender Interaction Animation

## Establish who drives each phase

1. Write the input, precondition, visible change and saved outcome. Define cancellable phases and the exact frame that commits the action. Keep gameplay state in the game. Replays and skipped clips must not grant a second reward.
2. Separate rigid parts from flexible parts. Use a hinge at the pivot and a child empty at the attachment point. Model the near strand, far strand and occluding ring. For threading, move the tip along a curve through the opening, then tighten the loop while preserving the entry point. For pulling an attached rope, keep its upper end on the ring throughout.
3. Block anticipation, contact, load, impact, release and rest. Until release, drive the wrist and item with the same control. Delay secondary motion such as cloth and knot tails. Check that the contact normal opposes the motion.
4. Compare both sides of the contact at full resolution. Test a partial pull, a cancellation, repeated input, a full stroke and a replay. If simulations are involved, bake them for random access.
5. Use a single timing origin for audio and export. With one-based Blender frames the sample at frame f is round((f - first) * sample_rate / fps).

## Hinge helper

[swing.py](scripts/swing.py) runs under standard Python and Blender. Run python3 scripts/swing.py for a JSON example. For a round striker swinging inside a bell, start with the pivot-to-ball distance L and horizontal clearance C to the stop. Use asin(C/L) if 0 < C < L. Check the actual inside profile at the ball's new height.

Call Swing.angle(frame) for an authored pull, drive(fraction) while dragging, then settle(seconds, released_fraction) after releasing from rest. The oscillator assumes zero initial velocity. For a moving release include the measured velocity in the sine coefficient. Use damping and frequency in seconds. This is an analytic pose driver, not a rope simulation.

Deliver a frame table, trigger and cancel behavior, synchronized cue list and a contact proof. Describe exactly which interactions the example covers.
