"""Project named subject origins through the evaluated active camera."""
import bpy
from bpy_extras.object_utils import world_to_camera_view


def sample(names, frames, margin=.05):
    scene = bpy.context.scene
    if not (0 <= margin < .5):
        raise ValueError("Invalid margin")
    saved = scene.frame_current, scene.frame_subframe
    rows = []
    try:
        for f in frames:
            scene.frame_set(f)
            graph = bpy.context.evaluated_depsgraph_get()
            if not scene.camera or scene.camera.data.type not in ("ORTHO", "PERSP"):
                raise ValueError("Choose an orthographic or perspective camera")
            camera = scene.camera.evaluated_get(graph)
            for name in names:
                obj = scene.objects[name].evaluated_get(graph)
                x, y, z = world_to_camera_view(scene, camera, obj.matrix_world.translation)
                visible = (margin <= x <= 1-margin and margin <= y <= 1-margin
                           and camera.data.clip_start <= z <= camera.data.clip_end)
                rows.append(dict(frame=f, name=name, x=x, y=1-y, depth=z, safe=visible))
    finally:
        scene.frame_set(saved[0], subframe=saved[1])
    return rows


if __name__ == "__main__":
    import json, sys
    args = sys.argv[sys.argv.index("--")+1:] if "--" in sys.argv else []
    if len(args) < 2:
        raise SystemExit("Pass comma-separated frames and object names after --")
    report = sample(args[1:], [int(n) for n in args[0].split(",")])
    print(json.dumps(report, indent=2))
    if not all(r["safe"] for r in report):
        raise ValueError("Origins outside the safe area")
