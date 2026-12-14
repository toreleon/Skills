# Illustrated 2D puzzle adventures

Four independent skills for original point-and-click mysteries in the style of Bến Vạc V7. Start with one painted room, a visible problem and an item the player can use. Let the player control the pace of dialogue. Short effects acknowledge actions, and the changed artwork shows what happened.

| Task | Skill | Example request |
| --- | --- | --- |
| Plan the mystery | [Narrative puzzle design](skills/narrative-puzzle-design/SKILL.md) | `$narrative-puzzle-design Make the keeper's absence a mystery with two fair endings.` |
| Paint the room and cast | [Scene asset design](skills/scene-asset-design/SKILL.md) | `$scene-asset-design Keep the eyelet, cord and its shadow aligned in every state.` |
| Implement input and motion | [Point-and-click gameplay](skills/point-and-click-gameplay/SKILL.md) | `$point-and-click-gameplay Let the player inspect the eyelet, attach the cord and open the shutter.` |
| Check progression | [Puzzle progression audit](skills/puzzle-progression-audit/SKILL.md) | `$puzzle-progression-audit Check both repair orders, reloads and endings.` |

## One interaction across all four skills

In [The Last Tide](skills/narrative-puzzle-design/references/chapter.md), a red thread is caught in a brass eyelet. The player can inspect it, select a cord, then tap the eyelet. [Paint the installed state](skills/scene-asset-design/references/shot-sheet.md) with the cord behind the near rim. [Commit the change](skills/point-and-click-gameplay/references/playtest.md) once and briefly reveal the raised shutter. The light exposes a warning only when the recorder strip is also in place. [Test the reverse order](skills/puzzle-progression-audit/references/tide.json) and both decisions.

The default workflow uses still illustrations, short local effects and optional sound. It requires no rendering suite, video generation service or paid API. The [previous collection](https://github.com/toreleon/Skills/tree/1dffe369509ea94dc93eb93341dbbc273970719b) remains available separately.

## Install

Copy a complete skill folder from `skills/` into your project's `.agents/skills/` for Codex or `.claude/skills/` for Claude Code. Start a fresh session and use `$skill-name` in Codex or `/skill-name` in Claude Code. For an existing installation, back up local edits before replacing folders. Previously installed skills remain discoverable until moved outside the agent's skills directory.

## Check the examples

Run from the repository root with Python 3.10+ and Node.js 18+. The examples use only standard libraries.

```sh
python3 skills/puzzle-progression-audit/scripts/check.py skills/puzzle-progression-audit/references/tide.json
python3 skills/scene-asset-design/scripts/overlay.py skills/scene-asset-design/references/shutter.json /tmp/shutter.svg
python3 -m unittest discover -s tests
node --test tests/gameplay.test.mjs
```

The first command reports 12 reachable states and a route to each ending. The second draws a debug overlay for the two example targets. Verify visual alignment, reading speed and actual input separately in the game.
