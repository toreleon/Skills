---
name: scene-asset-design
description: Plan, create or review background paintings, interactive prop variants, attachment points and hotspot geometry for illustrated adventure games. Use when an installed item looks pasted on, lighting changes across states or click targets drift from the artwork.
---

# Scene asset design

Start with the actual scene at its intended aspect ratio. Inspect the source art and current composite before setting any coordinates. Use original or supplied assets. If the user asks for finished artwork, produce and integrate it with available art tools, then inspect every changed state. Clearly label any unrendered specifications.

## Establish the visual baseline

Read [the shot sheet](references/shot-sheet.md) and inspect an accepted frame or a representative sample. Identify the medium, shape and value rules, smallest clue, period-specific use of materials and UI coverage. If the art looks generic, test alternate treatments on the same action before producing variants. Keep the action readable in grayscale and at the smallest intended size. A printed legend, an inventory icon and a playable room may need different amounts of detail.

For recurring scenes keep a clean background without characters, a shot-specific camera record and a list of changeable props. Give each reference one role. An actor's face reference must not move the doorway. For a different view of the same room, reproject the set landmarks and measure the hotspots again. For a fixed camera, compare the old and new frames directly.

## Register the scene

1. Freeze the camera, canvas size, horizon, light directions, weather and palette. Pick two landmarks outside the changing object. Use the same master frame for all variants and record whether it is cropped, contained or scaled in the game.
2. For each object, specify its visible silhouette, clickable zone, physical anchor, front occluder, shadow receiver, inventory representation and state that retires its hotspot. Make the visible attachment point and the destination of the item animation agree.
3. List combinations of independent changes. If a repaired bell and a clipped ticket can coexist, test neither, either one and both. Keep their masks independent. Create a joint variant if the objects cast shadows on each other.
4. Provide the art brief, variants and geometry described in [the shot sheet](references/shot-sheet.md). Reuse the base frame as an edit reference. Keep the final contact, folds and cast shadows in the installed art. Use a separate simplified silhouette for the inventory icon.
5. Compare before and after at native resolution. Alternate the two frames to catch shifts in architectural edges. Compare contact shadows and scale at final display size. Use foreground masks where a hard edge must hide an attachment. Restrict feathering to continuous surfaces.
6. Measure the rendered content rectangle after letterboxing or cropping. Map normalized artwork coordinates through that rectangle. Keep input and art in the same coordinate system. Expand small touch targets only into unused space and resolve overlaps with visible depth or a closer view.

## Inspect and deliver

From this skill directory, run `python3 scripts/overlay.py references/shutter.json /tmp/shutter.svg`. Replace the sample with measured geometry. Coordinates are percentages from the top left. The script emits a transparent SVG for the art editor, with a polygon for each hit region and a cross at its anchor. It checks dimensions, bounds and anchor containment. Inspect overlaps and occlusion visually.

Test the center, edges, nearby empty space and the transformed target after installation on wide and narrow screens. Check the scene with discovery markers hidden. Return a state table, assets or production briefs, the measured map and any unverified views. Keep debug geometry out of the shipped art.
