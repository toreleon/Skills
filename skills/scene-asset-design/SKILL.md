---
name: scene-asset-design
description: Create consistent 2D adventure artwork, character poses, inspectable objects, inventory icons, prop states and aligned touch targets.
---

# Scene asset design

Inspect the playable view and accepted art first. Match the game's medium, palette, brush texture and period. Choose one ordinary material detail that makes the location specific. Use original or supplied artwork.

1. Lock a master painting per room. Record its dimensions, crop, light direction and two fixed landmarks. Derive inspection views from it when possible. Preserve the most important clue at phone size.
2. For each prop, paint the initial and persistent changed states. Record its visible polygon, interaction anchor, foreground edge, shadow and next available action. Draw a separate readable inventory icon. Keep the installed object in the room's perspective and lighting.
3. Use small registered layers for independent changes. Check neither change, each alone and both together. Add a combined state only where shadows or silhouettes interact. A shared edge must appear once.
4. For recurring people, lock face shape, hair, clothing, distinctive marks and handedness. Draw only story-changing poses. Keep the same eyeline and light across a reaction. Check fingers, wrists and cuffs where they meet.
5. Use a short reveal or cut between stable paintings. Show the attachment clearly in the resting pose. Keep hit regions aligned when the view scales, crops or changes state.

Follow the [scene sheet](references/shot-sheet.md). Run `python3 scripts/overlay.py references/shutter.json /tmp/shutter.svg` from this folder to inspect the example. Substitute measured artwork coordinates for production. Verify against the actual game at wide and narrow sizes. Keep debug overlays out of the final artwork.
