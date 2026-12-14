# Review at the compositing desk

## Pass 1 — Structure

1. Pick the hardest contact. Show the full shot, a close crop and adjacent frames together. Draw the prop's centreline even where hidden. Mark the near and far surfaces, pressure points and the exact places it enters and leaves the grasp.
2. A cylindrical grip needs a thumb opposing four fingers, staggered knuckles, curved fingers wrapping the diameter, a credible wrist angle and compression at the thumb web. On a rope, inspect the upper strand, the small visible portion between palm and fingertips, and the exit below the little finger. A change of tension can change the angle. It cannot teleport a binding.
3. If the fist was drawn empty and reads that way, request a new held pose using the original prop and in-scene crop together. Keep the same handedness, sleeve, braid pitch, shaft width and light. Ask for short bare ends and enough sleeve beyond the crop. Track both exits separately in the wrist transform. Trim the stubs only after the moving line meets them.
4. For separate layers, place the palm behind the cord and the curled fingers in front. Keep an actual depth change at the threaded loop. Transfer key rotation around the keyway. Clip a ticket to the roller mouth until its leading edge emerges. Keep the lamp guards above the paper. Watch for an exposed square texture edge on the fastest motion.

## Pass 2 — Light

Pick three nearby materials on the approved set. Record the key side, shadow color, relative brightness, softness, light spill and two small wet glints. Compare the new foreground with those samples at rest, load and release. Look for a studio outline in the shadows, an accidental second key, fully bright undersides or a cyan halo from premultiplied alpha. Match contrast and texture at the delivery size before adding grain. Ground the contact with a narrow occlusion shadow on the receiving surface. Where the prop separates, let the shadow soften or disappear. Rotate a wet highlight in response to the light and surface normal.

## Pass 3 — Time

Inspect contact minus one, contact and contact plus one, the first and last visible frame of every layer, and both frames around each cut. Inspect the encoded file too. Use a motion trace for every held frame. Compare projected hand and prop sockets in pixels, then compare the signed displacement across the load in screen space. Mark the exact frame that owns each sound and reward. Check at normal speed with and without sound and at the smallest target size.

The checker expects zero-based inclusive shot ranges, an inclusive load range contained in the grip range, and one row per grip frame in order. Each row is `[frame, hand_y, entry_error_px, exit_error_px]`. Use calibrated offsets between the centre of each painted exit and the rendered free strand, after camera and viewport projection. Positive y points down. A negative minimum travel requests an upward pull. Record one frame per audible impact, excluding echoes. Distinguish an authored cue from a measured transient. The fixture contains illustrative numbers.
