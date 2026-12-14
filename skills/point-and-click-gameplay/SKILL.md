---
name: point-and-click-gameplay
description: Implement or debug point-and-click adventure gameplay in HTML, JavaScript or an existing engine. Use for hotspots, touch and mouse input, item combinations, drag-and-drop, scene transitions, save migration, replay or end-to-end gameplay tests.
---

# Point-and-click gameplay

Inspect the project's state model, renderer, input handlers and tests first. Preserve existing controls and saves. Implement the requested playable behavior in the project's conventions. When building for the web, [interaction helpers](assets/interactions.mjs) provide optional pure functions for coordinate mapping, inventory transitions and gesture thresholds.

## Use a single interaction path

1. Give each room, hotspot, item and event a stable ID. Define one transition for each valid combination. Store permanent facts separately from carried items, transient selection, hover, drag and animation locks. A repeat visit must derive the same visible props from saved state.
2. Route keyboard activation, tap-select then tap-target, dragging and any allowed contextual shortcut through the same validation and transition. Require possession and the correct room. Give a useful, local response to a wrong target. Keep the item available.
3. Resolve each pointer against the rendered art rectangle in CSS pixels. Correct for letterboxing, cropping and object position. Clip hit areas to visible content, prioritize the top visible prop and exclude overlays. Make labels and moving item ghosts ignore pointer events. Use an accessible button for each actionable region.
4. Track one primary pointer. Start a drag only after a movement threshold. Capture that pointer, then hit-test at its release coordinates. Clear the ghost on cancel, lost capture, blur and navigation. Suppress the synthetic click belonging to a completed drag without blocking a fresh tap.
5. Commit the cost, reward and new scene facts together. Save that result before waiting on animation. An interruption should restore a coherent completed state. Keep input guards scoped to the transaction. Release them in a finally block before dispatching the next action.
6. Animate from the pickup or slot to the measured attachment point. Reveal the installed asset, adjust occlusion and replace or retire the old target. Respect reduced motion. For pull gestures, show live distance and offer equivalent buttons. Supply readable equivalents for audio cues.
7. Version the save format. Validate loaded IDs, add defaults for older saves, preserve choices and separate unlocked gallery entries from the current run. Handle inaccessible storage gracefully. Replay a memory without spending items, rewriting progress or triggering rewards.

If input already performed a gesture, enter the film at the matching pose. Give the impact one audio owner. Test a rejected play request, mid-film skip, reload, reduced motion and gallery replay. Compare saved inventory and flags before and after every replay.

## Verify and deliver

Use [the playtest matrix](references/playtest.md) to run the meaningful paths. Exercise the actual delivered build when possible. Run the repository's checks and add regression tests for every corrected failure. Distinguish state tests, DOM simulations and device observations in the handoff. Include any untested devices and the precise step a reviewer should try.

Keep walkthroughs behind an explicit spoiler warning. A deployable build should start at the intended opening, retain a way to resume, and expose a confirmed restart. Preserve the existing access settings if publication is requested.
