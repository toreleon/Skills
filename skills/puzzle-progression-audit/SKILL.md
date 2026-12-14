---
name: puzzle-progression-audit
description: Audit an adventure game or escape-room event graph for unreachable endings, softlocks, order dependence, one-use inventory mistakes and unreachable encounters. Use when designing progression or debugging a stuck player.
---

# Puzzle progression audit

Read the implementation, save schema or design document first. Reconstruct the actual rules, including failure branches. Record uncertain rules as assumptions.

## Build a finite model

1. List start facts, required endings and every action that can change future options. Use separate facts for possession, prior acquisition and permanent installation. A spent item must not reappear on revisiting a room.
2. Record positive and negative prerequisites, consumed facts and granted facts. A single transition must apply costs and rewards together. Distinguish what the player knows from what the character must actually have done.
3. Include location if the map can shut behind the player. Include failed actions if they cost anything. Collapse a dial or gesture into a single solved action only if retries are free and always available. Model irreversible choices explicitly.
4. Make terminal outcomes mutually exclusive. Treat restarting, loading a backup or selecting a new run as outside the current run. A deliberate loss may be modeled as an ending if the game recognizes it as such.

Use [the JSON example](references/tide.json) as a starting point. Each action has an `id` and optional lists `requires`, `forbids`, `remove` and `add`. Use `exclusive` for groups with at most one active fact. Every ending is a terminal fact. The checker treats an absent fact as false and requires every removed fact to be present.

## Run the audit

From this skill directory, run `python3 scripts/check.py references/tide.json`, then substitute the actual model path. Python 3.10+ is sufficient. The checker explores reachable states, stops at endings, then follows reverse edges to find every state from which no ending can be reached.

- Exit 0 means each declared ending and action is reachable, all reachable states can reach an ending and exclusivity checks passed.
- Exit 1 identifies a model failure. Replay the shortest reported witness in the build, locate the first incorrect transition and fix it at its source.
- Exit 2 means invalid input or incomplete exploration. Simplify irrelevant facts or adjust `--limit` only if the state space is understood.

## Verify the implementation

Compare each ending path with the actual UI. Try both legal orders, interrupt after a cost is paid, use an item on the wrong target, repeat a solved action and reload before the final decision. Test an old save when the chapter has changed. A passing model cannot establish clue fairness, working hit areas, visual feedback or equivalence to the implementation.

Report the modeled scope, omitted behavior, state count, one route per ending and any failure with its earliest reproducible path. When changing rules, rerun the same model with the corrected transitions and retain a regression case.
