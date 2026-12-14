---
name: motion-video-production
description: Direct, implement, render and review original game cinematics, interaction animation and motion graphics with Codex or Claude Code. Use for storyboards, shot timing, camera blocking, contact problems, audio sync, Remotion, HyperFrames or programmatic video exports.
---

# Motion video production

Start with the change the viewer needs to see. State the opening pose, visible action, final pose and what control returns to the viewer. Inspect the actual art, scene dimensions and runtime before selecting a renderer.

## Plan the shot

1. Write a short list of shots. Assign a duration in whole frames, one main action, a camera position or move and a sound cue to each. Keep narrative branches separate. Give every cut a reason such as revealing a reaction, establishing scale or hiding a change of location.
2. Mark the silhouette, eyeline, screen direction, distance to the ground and occlusion order. Keep a reference for each recurring identity, prop and set. Check earlier and later shots for changes in wardrobe, weather, landmarks and object state.
3. Block the action in rough poses. For each contact, mark anticipation, first touching frame, maximum load, release and settling. Pin a planted foot in world coordinates. Solve the hand and prop around a shared point. Show both sides of a loop when threading a cord. Give loose ends time to settle.
4. Build an animatic with temporary audio. Review it at viewing size with sound off. If the event is unclear, adjust the framing or pose before adding particles, grain, lighting or camera movement.

Review the signed screen displacement during the load. Compare a locked view with a tracking version. If the camera cancels the action, reduce the move. Check both painted contact exits against the moving attachment on every held frame. Inspect the encoded cut before accepting the action.

## Build and review

Choose a path from [the Codex and Claude Code guide](references/workflows.md). Keep a single timeline in integer frames. Seed procedural variation. For a seekable timeline, confirm that rendering a frame alone matches rendering it in sequence. For a simulation, bake a cache or start from the same reset state.

- Bind interactive motion directly to normalized input. Let release velocity drive follow-through. Commit gameplay state once at a defined point. Keep repeat viewing, skipping, missing media, reduced motion and browser autoplay restrictions independent from progression.
- For video, render frame zero, contact minus one, contact, contact plus one, and the last displayed frame. Review at normal speed and step through suspected slips, pops, clipping, duplicate characters and broken connections.
- Align sound onset with the contact frame. Leave a decay tail. Check the mix with ambient audio enabled and on a small speaker. Do not imply dialogue is voiced if it is text only.
- Run the [media check](scripts/check_media.py) against the intended delivery format. Inspect its contact sheet as well as playing the result. A passing metadata check cannot establish motion quality or playback on a device.

Deliver the playable file, editable sources, dependencies, render commands, review evidence and remaining device checks. Distinguish workflows researched from tools actually run.
