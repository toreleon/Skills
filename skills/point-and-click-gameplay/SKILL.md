---
name: point-and-click-gameplay
description: Implement illustrated 2D adventures with inspectable scenes, inventory use, short state animations, tactile puzzles, tap-through dialogue and persistent saves.
---

# Point-and-click gameplay

Inspect the existing controls, art and save format. Build the smallest complete interaction in the project's engine. Use [optional web helpers](assets/interactions.mjs) and the [playtest matrix](references/playtest.md) when relevant.

## Inspect and act

- Tap an object to inspect a crop of its current state. Keep targets unobtrusive. Reveal markers on request and show keyboard focus. Selecting an item highlights its slot. Let the player discover the destination.
- Map input to visible artwork after scaling and cropping. Respect foreground occlusion. Decorations, labels and moving icons must pass input through.
- Select an item, then tap its target. Send drag, keyboard and contextual actions through the same rule. Validate room, possession, target and prerequisites. On failure, keep the item, give a local cue and allow retry.
- For dials, tickets and pulls, preview progress under the pointer. Offer buttons too. Capture one pointer after a movement threshold. Release on cancel, lost capture, blur or navigation. Suppress only the duplicate click.

## Show the result

Commit item cost, reward and flags together. Save before effects and derive the new room from those flags. Move the icon to the measured anchor, reveal the painted result and retire the old target. Use a brief sway or click for emphasis. Keep the attachment fixed. Give each sound one trigger.

Keep timing optional. Interrupted effects, muted audio and reduced motion must leave the same playable result. Clear temporary locks in a finally block. Never require film playback to progress.

Advance illustrated dialogue one tap at a time. Skip to the next decision without choosing for the player. Persist the current line and choices. Keep gallery replay separate from the active save. Migrate existing saves and support session-only storage.

Test both task orders, wrong targets, cancellation, double input, reload and every ending. Report which devices and paths were actually checked.
