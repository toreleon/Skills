"""Check screen-space action samples. Standard library only."""
import json
import math
import sys
from pathlib import Path


def audit(t):
    def require(ok, message):
        if not ok:
            raise ValueError(message)

    def number(x):
        return type(x) in (int, float) and math.isfinite(x)

    n = t["frames"]
    require(type(n) is int and n > 0, "invalid frame count")

    def frame(x):
        return type(x) is int and 0 <= x < n

    expected = 0
    for a, b in t["shots"]:
        require(frame(a) and frame(b) and a == expected and b >= a, "shot gap or overlap")
        expected = b + 1
    require(expected == n, "incomplete timeline")
    g, h = t["grip"]
    a, b = t["load"]
    hit = t["impact"]
    require(all(map(frame, (g, h, a, b, hit))) and g <= a < b <= hit <= h,
            "invalid grip, load or impact order")
    require(any(lo <= a and hi >= b for lo, hi in t["shots"]), "load crosses camera cut")
    gap, travel = t["max_gap"], t["travel"]
    require(number(gap) and gap >= 0 and number(travel) and travel != 0, "invalid thresholds")
    rows = t["samples"]
    require(len(rows) == h - g + 1, "missing grip sample")
    for i, (f, y, top, bottom) in enumerate(rows, g):
        require(frame(f) and i == f and all(map(number, (y, top, bottom))), "bad sample")
        require(0 <= min(top, bottom) and max(top, bottom) <= gap, f"contact slip at {i}")
    delta = rows[b-g][1] - rows[a-g][1]
    require(delta / travel >= 1, f"insufficient signed travel ({delta:.2f} px)")
    tol = t["tolerance"]
    require(type(tol) is int and tol >= 0, "invalid sync tolerance")
    require(len(t["sound"]) == 1, "expected one impact sound")
    onset = t["sound"][0]
    require(frame(onset) and abs(onset - hit) <= tol, "impact out of sync")
    return f"{len(rows)} grip frames, {delta:.2f} px travel, audio offset {onset-hit:+d} frames"


if __name__ == "__main__":
    try:
        if len(sys.argv) != 2:
            raise ValueError("usage: check_take.py take.json")
        print(audit(json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))))
    except (OSError, KeyError, ValueError, IndexError, TypeError, OverflowError) as exc:
        sys.exit(f"Invalid take — {exc}")
