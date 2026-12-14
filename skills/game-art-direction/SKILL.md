---
name: game-art-direction
description: Research, choose and test an original visual direction for a specific game. Use for art bibles, style exploration, image-generation prompts, generic or inconsistent AI art, visual redesigns, and matching new rooms, props or characters to a game's identity.
---

# Game art direction

Start from the decision the player makes on screen. Define a visual language that makes that decision legible and makes the place feel specific. Use the user's language for deliverables unless they request another one.

## Understand this game

- Inspect the build, source art and existing UI where available. Record the camera, target device, common action, smallest meaningful change, emotional beat and production limits. Label any inferred details.
- Identify what the player must see first, where their eye should go next and what should stay quiet. Check a typical gameplay frame with the real HUD. A cover has a different job.
- Diagnose the current frame with observable evidence. Name the competing shapes, repeated surface treatments, implausible contacts, mismatched faces or missing local details. Preserve the parts that work.
- If the request is for a design study, keep candidate art separate from the live build. If asked to implement, integrate the chosen direction in scope and verify it in context.

## Research before choosing a look

Read [the research notes](references/research.md) for examples. For a new game, seek a source for the actual place or craft, a game with a comparable player action and a contrasting solution. Prefer primary sources. Note which claims come from descriptions, actual frames or your own inference. If sources are inaccessible, disclose the limit.

Extract decisions such as contour weight, rhythm of blank spaces or how a moving piece separates from scenery. Use original layouts, motifs and characters. Avoid importing a reference game's assets, signature compositions or religious iconography into a different setting. A period and a country alone do not establish what belongs in a room.

## Test directions on the same task

1. Read [the direction guide](references/directions.md). Choose two or three materially different candidates when exploring. If a style is already established, test only the uncertain variable. Honor the requested number of images and budget.
2. Hold the action, viewpoint, landmarks, plot facts, display ratio and HUD footprint constant. Choose a difficult frame with small interactions or action in motion. Vary the drawing process, shape, value grouping and edge behavior. A different color grade alone teaches little.
3. Use [the brief and prompt patterns](references/brief.md). Supply source images only for the roles they actually serve. Generate the candidate frames with available image tools when requested or needed to demonstrate a direction. For a prompt-only request, supply prompts and explicit validation steps.
4. Compare full frames and gameplay crops. Look at thumbnail size, in grayscale and with expected UI coverage. Identify where each fails. The optional [local review tool](scripts/study.py) makes an offline HTML comparison from local images. See the brief for usage.
5. Reject any route that hides an essential cue, conflicts with the fiction or depends on output the pipeline cannot deliver. Compare surviving routes on emotional fit, distinctiveness and cost to repeat. Document a real tradeoff and name the winner. If none pass, change one cause and retest.
6. Verify the winner with a second scene and one changed state when practical. Compare anchors, cast shadows, line character and identity. Report visible drift. Do not certify an illustration as a registered layer, exact indexed sprite or production asset from a prompt alone.

For a held item, reference both the actual prop and its room under the intended lighting. Generate a gripping pose with short matching ends if a closed fist fails. Check the thumb web, finger pressure, strand width, cuff margin and contact shadow at the brightest and darkest pose.

## Hand off

Deliver a concise art bible with references, visual rules, exclusions, palette roles, production prompts, before/after tests and remaining risks. Separate rules shared by the entire game from intentional variations for memories, HUD, icons and marketing. Give the artist a way to reproduce the result on the next asset. For installed prop states, hand the approved base, contact points, occlusion order and exceptions to the scene artist. Keep draft numbers, prompts and test outcomes together.
