---
name: film-direction
description: Direct emotional camera coverage and performances for original narrative films, illustrated game cutscenes, memory sequences and item interactions. Use for choosing a point of view, staging a reveal, shot order, pacing, matching angles, grip contact, or fixing weightless actions and distracting camera movement.
---

# Film direction

Start with the change in the viewer's understanding. Read the scene, inspect playable frames and identify the last input, next decision, and the information the audience must still lack. Keep each branch's consequences private until its choice. Ask who owns the moment and what the audience should notice first.

## Block the scene

1. Write one sentence per beat with the subject's intention, action, obstacle and visible result. Give the actor a playable verb. Replace “she is nervous” with “she checks the latch twice before letting go.”
2. Draw a small overhead map. Mark eyes, screen axis, entry and exit, practical lights, camera height and action plane. Keep the line of action until the viewer sees a crossing or a neutral angle reorients them. Match the participant's height where the scene depends on vulnerability or trust.
3. Make two plausible shot orders. Compare them muted against the same aim, reveal timing, empathy, readable mechanics and final composition. Prefer the simplest order that conveys the change. Use [coverage examples and research](references/coverage.md) to challenge the first idea.
4. Record inclusive frames, shot size, viewpoint, blocking, light source, focus target, motion and edit trigger for each shot. Specify lens and sensor on a physical camera. For painted plates record the crop, camera path and available margin. A crop cannot reveal the other side of a prop. Obtain another drawing or a modeled view when the axis changes.
5. Block a locked view first. Move only to follow, discover, conceal or detach. Compare motion in world space with motion visible on the final screen. If tracking cancels the pull, reduce camera travel. If the cut repeats a gesture, trim to the last shared pose. Hold long enough for the clue or reaction to register before the next input.

## Direct the composite

- Check the [contact and lighting pass](references/contact.md) at pickup, maximum load, release, both sides of cuts, and the worst intermediate frame. Review fingers individually and examine trajectories while the hand hides the prop. Stop and repair a floating grip, changing side, unexplained glow or exposed layer boundary.
- Match the style of the approved playable view. When only a few painted poses exist, cut between meaningful poses. Reserve continuous motion for layers with a real trajectory. Describe the result accurately as illustrated coverage, a rigged performance or another supported medium.
- Give impact audio one owner. If a player has performed the first movement, enter on the matching action. Let gallery playback start at the complete setup. Keep skips, loading failures, reduced motion and replays independent from game state.
- Run `python3 scripts/check_take.py references/take.json` for an example. Feed the checker actual display-space samples and measured cue frames when available. Use project-specific thresholds. It cannot see the pixels, judge emotion, or replace playback.

Deliver an edit or shot plan as requested. Include the intended emotional progression, reasons for the critical cuts, timecoded repairs and remaining review limits. Distinguish conceptual direction from changes applied to a rendered clip.
