# Skills for point-and-click adventures

Four independent agent skills for designing and building original story-driven puzzle games. Each folder contains its own instructions, examples and supporting files. The examples follow **The Last Tide**, a short mystery set in a tidal observatory.

| Skill | Use it when | Example request |
| --- | --- | --- |
| [Narrative puzzle design](skills/narrative-puzzle-design/SKILL.md) | Planning a chapter, clues, dialogue and endings | `$narrative-puzzle-design Turn a missing weather report into a two-room mystery.` |
| [Puzzle progression audit](skills/puzzle-progression-audit/SKILL.md) | Checking event triggers, inventory consumption and unwinnable states | `$puzzle-progression-audit Can I still finish if I repair the shutter first?` |
| [Scene asset design](skills/scene-asset-design/SKILL.md) | Planning interactive artwork or fixing objects that look pasted on | `$scene-asset-design Specify the cable, winch and lift before and after attachment.` |
| [Point-and-click gameplay](skills/point-and-click-gameplay/SKILL.md) | Building or debugging clicks, touch, dragging, persistence and replay | `$point-and-click-gameplay Implement the winch interaction for mouse, touch and keyboard.` |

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

From the repository root, with Python 3.10+ and Node.js 18+ installed, run the following commands. The scripts use only standard libraries.

```sh
python3 skills/puzzle-progression-audit/scripts/check.py skills/puzzle-progression-audit/references/tide.json
python3 skills/scene-asset-design/scripts/overlay.py skills/scene-asset-design/references/shutter.json /tmp/shutter.svg
python3 -m unittest discover -s tests
node --test tests/gameplay.test.mjs
```

The first command prints a shortest path to each ending and checks for reachable traps. The second produces a labeled SVG you can place over the matching scene. Unit tests cover the model, artwork geometry and browser-independent gameplay helpers. Verify rendered artwork, actual input and audio separately on the target device.
