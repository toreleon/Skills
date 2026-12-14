"""Produce a transparent SVG from percentage-space interaction zones."""
import argparse
import json
import math
from pathlib import Path
import sys
from xml.etree import ElementTree as ET


def point(pair):
    if (not isinstance(pair, list) or len(pair) != 2 or
            any(type(n) not in (float, int) or not 0 <= n <= 100 for n in pair)):
        raise ValueError(f"invalid percentage point {pair!r}")
    return tuple(pair)


def contains(poly, pos):
    x, y = pos
    inside = False
    for (a, b), (c, d) in zip(poly, poly[1:] + poly[:1]):
        cross = (x - a) * (d - b) - (y - b) * (c - a)
        if abs(cross) < 1e-9 and min(a, c) <= x <= max(a, c) and min(b, d) <= y <= max(b, d):
            return True
        if (b > y) != (d > y) and x < (c - a) * (y - b) / (d - b) + a:
            inside = not inside
    return inside


def overlay(data):
    if not isinstance(data, dict):
        raise ValueError("expected a scene object")
    w, h = data["width"], data["height"]
    if any(type(n) is not int or n < 1 or n > 100000 for n in (w, h)):
        raise ValueError("invalid canvas dimensions")
    root = ET.Element("svg", xmlns="http://www.w3.org/2000/svg",
                      viewBox=f"0 0 {w} {h}", width=str(w), height=str(h))
    zones = data["zones"]
    if not isinstance(zones, list) or not zones:
        raise ValueError("expected zones")
    ids = set()
    for i, zone in enumerate(zones):
        if not isinstance(zone, dict) or not isinstance(zone["polygon"], list):
            raise ValueError("invalid zone")
        name = zone["id"]
        if not isinstance(name, str) or not name.strip() or name in ids:
            raise ValueError("invalid or duplicate zone id")
        ids.add(name)
        poly = [point(p) for p in zone["polygon"]]
        anchor = point(zone["anchor"])
        twice_area = sum(x*v - y*u for (x, y), (u, v) in zip(poly, poly[1:] + poly[:1]))
        if len(set(poly)) < 3 or math.isclose(twice_area, 0, abs_tol=1e-9):
            raise ValueError(f"{name}: degenerate polygon")
        if not contains(poly, anchor):
            raise ValueError(f"{name}: anchor outside zone")
        color = ("#39ffcb", "#ffbc42", "#f98ef8", "#71c9ff")[i % 4]
        coords = " ".join(f"{x*w/100:.3f},{y*h/100:.3f}" for x, y in poly)
        x, y = anchor[0]*w/100, anchor[1]*h/100
        g = ET.SubElement(root, "g", stroke=color, **{"stroke-width": "2"})
        ET.SubElement(g, "polygon", points=coords, fill=color, **{"fill-opacity": "0.16"})
        ET.SubElement(g, "path", d=f"M{x-9} {y}h18M{x} {y-9}v18")
        label = ET.SubElement(g, "text", x=str(x), y=str(y-15), fill=color, stroke="#102026",
                              **{"text-anchor": "middle", "font-size": "18", "paint-order": "stroke"})
        label.text = name
    return ET.tostring(root, encoding="unicode")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    try:
        if args.output.suffix.lower() != ".svg" or args.input.resolve() == args.output.resolve():
            raise ValueError("choose a separate .svg output")
        svg = overlay(json.loads(args.input.read_text(encoding="utf-8")))
        args.output.write_text(svg + "\n", encoding="utf-8")
    except (OSError, KeyError, ValueError) as error:
        sys.exit(str(error))
