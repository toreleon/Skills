"""Read evaluated world anchors in Blender. All distances use scene units."""
import bpy
from itertools import combinations


def inspect_layout(names, pairs=None):
    graph = bpy.context.evaluated_depsgraph_get()
    scene = bpy.context.scene
    points = {}
    for name in names:
        obj = scene.objects.get(name)
        if obj is None:
            raise ValueError(f"Missing scene anchor {name}")
        points[name] = obj.evaluated_get(graph).matrix_world.translation.copy()
    if pairs is None:
        pairs = combinations(points, 2)
    return dict(frame=scene.frame_current, meters_per_unit=scene.unit_settings.scale_length,
                anchors={name: list(p) for name, p in points.items()},
                distances=[dict(a=a, b=b, length=(points[a]-points[b]).length)
                           for a, b in pairs])


def compare(layout, baseline, tolerance=.001):
    if tolerance < 0:
        raise ValueError("Negative tolerance")
    from math import dist
    moved = []
    for name, p in baseline["anchors"].items():
        if name not in layout["anchors"] or dist(p, layout["anchors"][name]) > tolerance:
            moved.append(name)
    return moved


if __name__ == "__main__":
    import sys, json
    names = sys.argv[sys.argv.index("--")+1:] if "--" in sys.argv else []
    if not names:
        raise SystemExit("Pass object names after --")
    print(json.dumps(inspect_layout(names), indent=2))
