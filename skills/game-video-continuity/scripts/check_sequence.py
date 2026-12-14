"""Audit the declared continuity of a shot graph. Does not inspect pixels."""
import argparse
import json
from pathlib import Path
import sys


def check(ok, error):
    if not ok:
        raise ValueError(error)


def distinct(pairs):
    out = {}
    for key, value in pairs:
        check(key not in out, f"duplicate key {key!r}")
        out[key] = value
    return out


def text(value):
    return isinstance(value, str) and bool(value.strip())


def names(values, known, label):
    check(isinstance(values, list) and all(text(v) for v in values), f"invalid {label}")
    check(len(values) == len(set(values)), f"duplicate in {label}")
    unknown = set(values).difference(known)
    check(not unknown, f"unknown {label}: {sorted(unknown)}")


def changes(a, b):
    return {key for key, value in a.items() if b[key] != value}


def audit(model):
    check(isinstance(model, dict) and set(model) == {"entry", "references", "states", "shots"},
          "expected entry, references, states and shots")
    refs, states, shots = (model[key] for key in ("references", "states", "shots"))
    for group in (refs, states, shots):
        check(isinstance(group, dict) and group and all(map(text, group)), "invalid record group")
    check(all(map(text, refs.values())), "expected a description for each reference")
    check(text(model["entry"]) and model["entry"] in shots, "invalid entry shot")
    fields = None
    for name, state in states.items():
        check(isinstance(state, dict) and state and all(map(text, state)) and
              all(map(text, state.values())), f"invalid state {name}")
        if fields is None:
            fields = set(state)
        check(fields == set(state), f"{name}: incomplete or inconsistent snapshot keys")

    errors = []
    for name, shot in shots.items():
        check(isinstance(shot, dict) and set(shot) == {"start", "end", "refs", "action", "changes", "next"},
              f"{name}: unexpected shot fields")
        check(text(shot["action"]), f"{name}: describe the action")
        for edge in ("start", "end"):
            check(text(shot[edge]) and shot[edge] in states, f"{name}: invalid {edge} state")
        names(shot["refs"], refs, f"{name} references")
        names(shot["changes"], fields, f"{name} changes")
        names(shot["next"], shots, f"{name} successors")
        actual = changes(states[shot["start"]], states[shot["end"]])
        mismatch = actual.symmetric_difference(shot["changes"])
        if mismatch:
            errors.append(f"{name}: declared changes do not match {sorted(mismatch)}")

    for name, shot in shots.items():
        before = states[shot["end"]]
        for successor in shot["next"]:
            after = states[shots[successor]["start"]]
            for key in sorted(changes(before, after)):
                errors.append(f"{name} -> {successor}: {key} jumps from {before[key]} to {after[key]}")
    seen = set()
    stack = [model["entry"]]
    while stack:
        name = stack.pop()
        if name not in seen:
            seen.add(name)
            stack.extend(shots[name]["next"])
    errors.extend(f"unreachable shot: {name}" for name in sorted(shots.keys() - seen))
    return errors


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("manifest", type=Path)
    parser.add_argument("--brief", metavar="SHOT")
    args = parser.parse_args()
    try:
        model = json.loads(args.manifest.read_text(encoding="utf-8"), object_pairs_hook=distinct)
        problems = audit(model)
        shots = model["shots"]
        if args.brief is not None:
            check(args.brief in shots, "unknown brief ID")
        if problems:
            print(*problems, sep="\n", file=sys.stderr)
            return 1
        print(f"Plan checked: {len(shots)} shots, {sum(len(s['next']) for s in shots.values())} links")
        if args.brief is not None:
            shot = shots[args.brief]
            for ref in shot["refs"]:
                print(ref, model["references"][ref])
            print("Entry", json.dumps(model["states"][shot["start"]], ensure_ascii=False))
            print("Action", shot["action"])
            print("Exit", json.dumps(model["states"][shot["end"]], ensure_ascii=False))
    except (ValueError, OSError) as exc:
        print(exc, file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
