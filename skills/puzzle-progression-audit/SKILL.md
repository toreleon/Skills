---
name: puzzle-progression-audit
description: Check puzzle dependencies, inventory use, alternate routes, save recovery, unreachable endings and softlocks in adventure games.
---

# Puzzle progression audit

Read the game rules and save format. Make a small Boolean model using [the example](references/tide.json).

- Separate current possession, permanent installation and evidence already found. Model costs and rewards in the same action. Include location when the player might lose access to a room.
- Give each action an ID. Use `requires` and `forbids` for conditions, `remove` and `add` for effects. Removed facts must be present. Group conflicting facts in `exclusive`. Endings stop exploration.
- Include failures that consume resources. Collapse free, repeatable puzzles into solved actions only when retries remain available. Exclude cosmetic effects and gallery playback from progression.

Run `python3 scripts/check.py references/tide.json` from this folder, then use the actual model. Exit 0 means every modeled action and ending is reachable and every reachable state can reach an ending. Exit 1 reports a failed check. Exit 2 means invalid input or incomplete search.

Trace each reported path in the game. Try both task orders, skip dialogue, reload during item use, repeat a solved action and replay a memory. Confirm that inventory, art, available targets and choices agree. Record any untested behavior. The model cannot judge clue fairness or touch accuracy.

Report the state count and one route per ending, or the shortest failing sequence. After a fix, rerun the model and keep a regression test.
