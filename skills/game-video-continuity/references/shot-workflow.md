# Location, shot and cut worksheet

## Set reference

- **Location and era** — Operating ticket booth, one rainy night. The room is a fixed place even when a close-up excludes most of it.
- **Floor plan** — From the queue, water and the bell notice are left, the chair faces the public counter, the stamping machine is right under the clock. The ledger rests on the counter in front of the chair. In a reverse view the projected order may change.
- **Camera** — Wide from the queue, then a tighter view from the same side. Record whether a given reference controls the exact frame or only the world layout. For a locked game camera keep the canvas, crop and two fixed landmarks. For a new angle project the map again.
- **Light and atmosphere** — Soft light from the river opening. No new lamp between cuts. Keep the same rain bed. A roof can soften the sound without changing the weather.
- **Spatial evidence** — Look for flipped architecture, missing contact shadows, the wrong horizon, drifting furniture and wall objects that follow the actor into a close-up.

## Prompt pattern for a shot

> [Aspect and length if supported.] Use [A] for identity, [B] for body and costume, [C] for room geometry and [D] for the start pose. [Shot scale, lens intent and axis.] At entry [positions, item owner, active hand and gaze]. During the shot [one timed action and camera behavior]. At exit [new owner, pose and gaze]. Preserve [named facts]. Keep [required visual or audio cue]. Exclude [specific recurring failure].

Resolve conflicts before rendering. A room image with a person in it may introduce a duplicate actor. Prefer the clean set. When a tool supports a single input, use an accepted composite that already shows the right character in the right set. Keep any missing details explicit. Avoid a chain that gradually replaces the original face with the latest imperfect take.

## Example cut plan for an original character

| Beat | Entry | Action | Exit and review |
| --- | --- | --- | --- |
| Wide, 0–2 s | Keeper seated. Ticket in open book. | He looks down. Camera holds. | Right elbow patch on viewer left. No second ticket. |
| Detail, 2–4 s | Ticket in ledger, page under left palm. | Right thumb and index pinch the corner, page flexes, slip clears the paper. | One slip in right hand. Look for a duplicate hidden inside the book. |
| Close, 4–6 s | Slip already clear, gaze low. | He turns it slightly and stops. | Same patch, hairline, low gaze and room tone. The clock can be out of frame. |

These are proposed times. If the detail shot is absent, code the time ellipsis explicitly or use the lift in the adjacent shot. Do not imply the transfer was animated simply because the two endpoint stills match.

## Branch and motion checks

- For a branch that leaves the ticket untouched, keep it in the ledger across revisits. A later common close-up needs a matching entry state on both paths. Use two variants or show the missing transfer.
- Test a skipped action and a reloaded save. A gallery replay should read a snapshot and leave live inventory unchanged.
- Check both sides of a cut for face, handedness, costume, spatial layout, eye line, screen direction, hour, light and room tone. Crossing the action axis deliberately needs a visible reorientation.
- In motion, sample before contact, at contact, at maximum occlusion, after release and after the face returns. Watch for new fingers, prop duplication, unstable shadows, pulsing texture, moving bolts and hairline changes. Verify the actual duration and soundtrack separately.
- Log evidence as shot ID, timecode, expected fact, observation, severity, correction and retest. Mark hidden traits as unobserved. No numerical similarity score can establish a successful prop handoff.

## Further reading

[Storyboarding and screen direction](https://github.com/inference-sh/skills/blob/ca81c95c6d8ec8cf99ba5114a38b89090bcf75f9/guides/video/storyboard-creation/SKILL.md), [video reference roles](https://github.com/nigo-studio/ai-film-skills/blob/d975e617e46377673dc7161a9acda2834854e7c6/.claude/skills/video-prompt-director/SKILL.md), [asset records](https://github.com/svenkatreddy/universal-video-skills/blob/0c384d395290eaebf416e4bcfc4a7bb19b20aaac/skills/character-consistency/references/asset-registry.md) and [cut review](https://github.com/svenkatreddy/universal-video-skills/blob/0c384d395290eaebf416e4bcfc4a7bb19b20aaac/skills/video-qa/references/continuity.md) informed this workflow. Treat provider-specific options as capabilities to verify.
