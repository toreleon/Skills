---
name: game-video-continuity
description: Maintain visual and narrative continuity across game rooms, branching scenes, cutscenes, image sequences, storyboards and generated video. Use for set geography, reference roles, shot lists, camera direction, prop handoffs, wardrobe changes, first and last frames, and drift audits.
---

# Game and video continuity

A location can remain the same when the lens changes. A character can change pose without changing identity. Separate world facts from what a particular camera shows.

## Build a continuity record

1. Inspect the requested output, source frames, designs, story and existing timeline or game flags. Distinguish a proposed storyboard, a set of generated stills and an actual video. Preserve the intended plot, cast and choices.
2. Assign versioned references for identity, body, wardrobe, set, props, medium and lighting. Describe each image's authority. Keep one controlling reference for each disputed trait. Use the [location and shot worksheet](references/shot-workflow.md).
3. Sketch the set from above. Mark fixed landmarks, actor travel, the action axis, key light, entrances and surfaces. For a game, add the camera rectangle and input anchors. For animation, mark camera position and eyelines before and after each cut. Use world coordinates for geography and frame coordinates for projected contacts.
4. List the start state, visible action and end state for each shot or interactive transition. Track actor era, garment, hand, single owner or position of each unique prop, time, direction and sound bed. A cropped prop remains in the world. Account for every intentional change.
5. Link the end of each shot to the start of every successor. Include alternative paths, replay entry and joins. Use [the example model](references/sequence.json) and run `python3 scripts/check_sequence.py references/sequence.json` from this folder. Add `--brief lift` to print the reference roles and action for a shot. See [the format](references/format.md) for limits.

## Produce the requested deliverable

- If asked for a plan, provide the map, reference assignments, shot list, state changes and checks. If generation is requested, use the available tools to produce the actual requested medium.
- Generate independent explorations first. Establish the controlling cast and set references before dependent shots. Use a clean set without actors for reusable backgrounds. Attach actual references when supported. IDs only organize the work.
- For a game, derive every room from the same durable state. Test revisits, alternate action order, save restoration and replay. If a cutscene is skippable, commit its story changes exactly once and restore the correct camera.
- For video, give each beat a start pose, movement, contact, release and settle where relevant. Stage a clear trajectory with plausible weight and occlusion. Use keyframes only when supported. Keep source identities available even if using the previous accepted take as a starting frame.
- Record what was actually generated, model and settings when known, source IDs, take IDs and review outcome. Keep assets private unless sharing is authorized.

Check both visible ends of a held prop in the final camera. Record per-frame offsets, layer order, silhouette, wet highlights and contact shadows. Compare incoming and outgoing shots at normal speed. Reject a hidden handoff that reappears on the other side of a finger or a knot.

## Check and repair

Compare the actual last frame with the next first frame. Inspect the middle of every turn or transfer. Play the full clip at speed for pacing and sound when available. Record timecodes or frame numbers for defects, not just a general judgment. A still, contact sheet or valid JSON cannot establish motion quality.

Repair the earliest incorrect state, recheck both neighboring joins, then revisit only affected downstream assets. Never silently accept a swapped identity, reversed mechanism, duplicate prop or skipped consequence. Report which branches, frames, devices and audio were verified and which remain untested.
