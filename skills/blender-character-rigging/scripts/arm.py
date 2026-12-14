"""Build a two-bone planar arm with an external wrist target. Blender 4.3+."""
import bpy
from mathutils import Vector


def build(name, shoulder, target, lengths=(.32, .28), elbow_down=True):
    if bpy.context.mode != "OBJECT" or bpy.context.view_layer.objects.get(name):
        raise ValueError("Use Object mode and a new rig name")
    a, b = lengths
    if min(a, b) <= 0:
        raise ValueError("Bones must have positive lengths")
    data = bpy.data.armatures.new(name)
    rig = bpy.data.objects.new(name, data)
    bpy.context.collection.objects.link(rig)
    rig.location = shoulder
    rig.show_in_front = True
    layer = bpy.context.view_layer
    previous = layer.objects.active
    layer.objects.active = rig
    rig.select_set(True)
    try:
        bpy.ops.object.mode_set(mode="EDIT")
        upper = data.edit_bones.new("Upper")
        upper.head = (0, 0, 0)
        sign = -1 if elbow_down else 1
        upper.tail = Vector((1, 0, sign*.45)).normalized()*a
        lower = data.edit_bones.new("Lower")
        lower.head = upper.tail
        lower.tail = lower.head + Vector((1, 0, -sign*.45)).normalized()*b
        lower.parent = upper
        lower.use_connect = True
    finally:
        if rig.mode == "EDIT":
            bpy.ops.object.mode_set(mode="OBJECT")
        rig.select_set(False)
        layer.objects.active = previous
    ik = rig.pose.bones["Lower"].constraints.new("IK")
    ik.target, ik.chain_count, ik.use_stretch = target, 2, False
    ik.iterations = 128
    return rig


def endpoints(rig):
    evaluated = rig.evaluated_get(bpy.context.evaluated_depsgraph_get())
    upper, lower = (evaluated.pose.bones[n] for n in ("Upper", "Lower"))
    return [evaluated.matrix_world @ p for p in (upper.head, upper.tail, lower.tail)]


def check_reach(rig, target, frames, tolerance=.002):
    scene = bpy.context.scene
    saved = scene.frame_current, scene.frame_subframe
    failures = []
    try:
        for f in frames:
            scene.frame_set(f)
            wrist = endpoints(rig)[-1]
            graph = bpy.context.evaluated_depsgraph_get()
            d = (wrist - target.evaluated_get(graph).matrix_world.translation).length
            if d > tolerance:
                failures.append(dict(frame=f, error=d))
    finally:
        scene.frame_set(saved[0], subframe=saved[1])
    return failures
