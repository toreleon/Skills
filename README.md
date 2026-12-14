# Skills for game design, art and video

Sixteen independent agent skills for original games and illustrated sequences. Each folder contains its own instructions, examples and supporting files. The examples cover a tidal observatory mystery and an empty ferry landing.

| Skill | Use it when | Example request |
| --- | --- | --- |
| [Narrative puzzle design](skills/narrative-puzzle-design/SKILL.md) | Planning a chapter, clues, dialogue and endings | `$narrative-puzzle-design Turn a missing weather report into a two-room mystery.` |
| [Puzzle progression audit](skills/puzzle-progression-audit/SKILL.md) | Checking event triggers, inventory consumption and unwinnable states | `$puzzle-progression-audit Can I still finish if I repair the shutter first?` |
| [Game art direction](skills/game-art-direction/SKILL.md) | Choosing a visual language or diagnosing generic generated artwork | `$game-art-direction Test three visual treatments for a silent river crossing.` |
| [Character reference design](skills/character-reference-design/SKILL.md) | Keeping a recurring character recognizable in new views and outfits | `$character-reference-design Make a turnaround and check the keeper’s elbow patch.` |
| [Film direction](skills/film-direction/SKILL.md) | Directing a reveal or repairing contact and camera timing | `$film-direction Keep the decision open until the player reaches for the offered hand.` |
| [Game and video continuity](skills/game-video-continuity/SKILL.md) | Matching locations, shot boundaries and branching prop changes | `$game-video-continuity Track one ticket from the book into the keeper’s hand.` |
| [Scene asset design](skills/scene-asset-design/SKILL.md) | Planning interactive artwork or fixing objects that look pasted on | `$scene-asset-design Specify the cable, winch and lift before and after attachment.` |
| [Point-and-click gameplay](skills/point-and-click-gameplay/SKILL.md) | Building or debugging clicks, touch, dragging, persistence and replay | `$point-and-click-gameplay Implement the winch interaction for mouse, touch and keyboard.` |

## Blender for video and games

Read the [official resource review](docs/blender-sources.md) for the publisher-maintained skills and Blender project references. The following seven skills are maintained in this repository. Run the [ferry bell example](examples/ferry-bell/README.md) for an editable scene, a synchronized video and an animated GLB with a Godot test.

| Skill | Example request |
| --- | --- |
| [Art direction](skills/blender-art-direction/SKILL.md) | `$blender-art-direction Match the patina and silhouette of this bell.` |
| [Environment design](skills/blender-environment-design/SKILL.md) | `$blender-environment-design Keep the mount fixed across three states.` |
| [Character rigging](skills/blender-character-rigging/SKILL.md) | `$blender-character-rigging Check the sleeve and wrist through a pull.` |
| [Interaction animation](skills/blender-interaction-animation/SKILL.md) | `$blender-interaction-animation Align one strike with its audio cue.` |
| [Cinematic direction](skills/blender-cinematic-direction/SKILL.md) | `$blender-cinematic-direction Frame the grip without losing the hinge.` |
| [Render pipeline](skills/blender-render-pipeline/SKILL.md) | `$blender-render-pipeline Render a recoverable PNG sequence and MP4.` |
| [Game export](skills/blender-game-export/SKILL.md) | `$blender-game-export Export the prop and check the clip in the engine.` |

For Claude Code, copy a complete skill directory into the project's `.claude/skills/` and invoke it with a slash, for example `/blender-game-export`. Run the integrated example from the full checkout. Each skill's local helper can also be used independently.

## Motion video

Use [Motion video production](skills/motion-video-production/SKILL.md) to block an action, check contact frames and sync audio. The [Codex and Claude Code guide](skills/motion-video-production/references/workflows.md) compares Remotion, HyperFrames, custom animation and generated inserts. Its optional video checker requires FFmpeg and FFprobe.

## Art and continuity workflow

1. Pick the player action and compare candidate treatments with [12 visual directions](skills/game-art-direction/references/directions.md). Inspect the [game and craft research](skills/game-art-direction/references/research.md) behind the examples.
2. Define a [cast card](skills/character-reference-design/references/cast-card.md), a clean location plate and one authority for each trait. See [11 public skills compared](skills/character-reference-design/references/public-workflows.md) for the tradeoffs.
3. Separate permanent landmarks from the current puzzle state. Use the [shot worksheet](skills/game-video-continuity/references/shot-workflow.md) to plan cuts and the [scene sheet](skills/scene-asset-design/references/shot-sheet.md) for fixed-camera interactions.
4. Inspect candidate images with the [offline comparison tool](skills/game-art-direction/references/brief.md). Check the state manifest before rendering, then verify actual frames, movement and sound separately.

## Install in Codex

Clone the repository and copy one or more complete skill directories into the target project's `.agents/skills/` or your personal `~/.agents/skills/`. Preserve the files inside each directory. Check for same-named local skills before copying.

From a fresh clone on macOS or Linux, install any missing skills for your user account with this shell snippet.

```sh
mkdir -p "$HOME/.agents/skills"
for dir in skills/*; do
  dest="$HOME/.agents/skills/${dir##*/}"
  if [ ! -e "$dest" ] && [ ! -L "$dest" ]; then
    cp -R "$dir" "$dest"
  fi
done
```

Start a new session and invoke a skill by its name. The workflows can run independently. For a full chapter, start with the story, test its event model, register the artwork, then implement and playtest the interactions.

## Try the examples

From the repository root, with Python 3.10+ and Node.js 18+ installed, run the following commands. The following tests and examples use only standard libraries. The Blender example has separate runtime requirements.

```sh
python3 skills/puzzle-progression-audit/scripts/check.py skills/puzzle-progression-audit/references/tide.json
python3 skills/scene-asset-design/scripts/overlay.py skills/scene-asset-design/references/shutter.json /tmp/shutter.svg
python3 skills/film-direction/scripts/check_take.py skills/film-direction/references/take.json
python3 skills/game-video-continuity/scripts/check_sequence.py skills/game-video-continuity/references/sequence.json --brief lift
python3 -m unittest discover -s tests
node --test tests/gameplay.test.mjs
```

The first command prints a shortest path to each ending and checks for reachable traps. The second produces a labeled SVG you can place over the matching scene. The third checks all branches of a shot plan and prints one shot brief. Unit tests cover both models, artwork geometry, comparison packaging and browser-independent gameplay helpers. Verify rendered artwork, actual input and audio separately on the target device.
