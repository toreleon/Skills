"""Exhaustive reachability and recovery check for small Boolean game models."""
import argparse
from collections import defaultdict, deque
import json
from pathlib import Path
import sys


def require(condition, message):
    if not condition:
        raise ValueError(message)


def facts(values):
    require(isinstance(values, list), "expected a list of fact names")
    require(all(isinstance(v, str) and v.strip() for v in values), "invalid fact")
    require(len(set(values)) == len(values), "duplicate fact in a list")
    return frozenset(values)


def audit(model, limit=50000):
    keys = {"initial", "actions", "endings", "exclusive"}
    require(isinstance(model, dict) and model.keys() <= keys, "unknown model keys")
    start = facts(model["initial"])
    endings = facts(model["endings"])
    require(endings and limit > 0, "supply endings and a positive state limit")
    groups = model.get("exclusive", [])
    require(isinstance(groups, list), "invalid exclusive groups")
    groups = [endings] + [facts(group) for group in groups]
    actions = {}
    require(isinstance(model["actions"], list), "expected a list of actions")
    for row in model["actions"]:
        fields = ("requires", "forbids", "remove", "add")
        require(isinstance(row, dict) and row.keys() <= {"id", *fields}, "unknown action keys")
        name = row["id"]
        require(isinstance(name, str) and name.strip() and name not in actions,
                "invalid or duplicate action id")
        need, block, cost, give = (facts(row.get(k, [])) for k in fields)
        require(not ((need | cost) & block or cost & give), f"contradiction in {name}")
        actions[name] = (need | cost, block, cost, give)

    parent = {start: None}
    reverse = defaultdict(set)
    queue = deque([start])
    terminal = {}
    used = set()
    failures = []

    def path(state):
        steps = []
        while parent[state] is not None:
            state, name = parent[state]
            steps.append(name)
        return " -> ".join(reversed(steps)) or "(start)"

    while queue:
        state = queue.popleft()
        for group in groups:
            if len(group & state) > 1:
                return [f"FAIL conflict {sorted(group & state)} via {path(state)}"]
        if state & endings:
            terminal[state] = next(iter(state & endings))
            continue
        for name, (need, block, cost, give) in actions.items():
            if not need <= state or block & state:
                continue
            target = (state - cost) | give
            if target == state:
                continue
            used.add(name)
            reverse[target].add(state)
            if target not in parent:
                require(len(parent) < limit, f"state limit {limit} reached, audit incomplete")
                parent[target] = state, name
                queue.append(target)

    viable = set(terminal)
    queue.extend(terminal)
    while queue:
        for previous in reverse[queue.popleft()]:
            if previous not in viable:
                viable.add(previous)
                queue.append(previous)

    report = [f"Reachable states: {len(parent)}"]
    for ending in sorted(endings):
        witness = next((s for s, label in terminal.items() if label == ending), None)
        if witness is None:
            failures.append(f"FAIL unreachable ending: {ending}")
        else:
            report.append(f"{ending}: {path(witness)}")
    traps = [s for s in parent if s not in viable]
    if traps:
        failures.append(f"FAIL {len(traps)} trapped states, first via {path(traps[0])}")
    for name in sorted(actions.keys() - used):
        failures.append(f"FAIL unreachable or ineffective action: {name}")
    return report + failures


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("model", type=Path)
    parser.add_argument("--limit", type=int, default=50000)
    args = parser.parse_args()
    try:
        lines = audit(json.loads(args.model.read_text(encoding="utf-8")), args.limit)
    except (OSError, ValueError, KeyError) as exc:
        print(f"Incomplete: {exc}", file=sys.stderr)
        return 2
    print(*lines, sep="\n")
    return int(any(line.startswith("FAIL") for line in lines))


if __name__ == "__main__":
    sys.exit(main())
