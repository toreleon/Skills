"""Make camera-independent painted color bands on a Blender mesh."""
import bpy


def linear(hex_color):
    value = hex_color.removeprefix("#")
    if len(value) != 6:
        raise ValueError("Use six-digit sRGB colors")
    def channel(i):
        v = int(value[i:i+2], 16)/255
        return v/12.92 if v <= .04045 else ((v+.055)/1.055)**2.4
    return tuple(channel(i) for i in (0, 2, 4)) + (1.,)


def paint(name, stops, *, direction=(.65, -.22, .68), grain=.22, scale=38.,
          axis=None, interpolation="EASE"):
    """stops contains (position, sRGB hex). axis X/Y/Z uses generated coordinates."""
    if len(stops) < 2 or not all(0 <= x <= 1 for x, _ in stops):
        raise ValueError("Set at least two color stops between 0 and 1")
    mat = bpy.data.materials.new(name)
    mat.diffuse_color = linear(stops[len(stops)//2][1])
    mat.use_nodes = True
    tree = mat.node_tree
    tree.nodes.clear()
    link = tree.links.new

    def node(kind, x, y):
        n = tree.nodes.new("ShaderNode"+kind)
        n.location = (x, y)
        return n

    uv = node("TexCoord", -1050, -230)
    noise = node("TexNoise", -810, -260)
    noise.inputs["Scale"].default_value = scale
    noise.inputs["Detail"].default_value = 4.
    link(uv.outputs["Generated"], noise.inputs["Vector"])
    mod = node("Math", -555, -220)
    mod.operation = "MULTIPLY_ADD"
    link(noise.outputs["Fac"], mod.inputs[0])
    mod.inputs[1].default_value = grain
    mod.inputs[2].default_value = -grain/2
    if axis:
        sep = node("SeparateXYZ", -600, 80)
        link(uv.outputs["Generated"], sep.inputs[0])
        fac = sep.outputs[axis]
    else:
        geom = node("NewGeometry", -1100, 120)
        dot = node("VectorMath", -885, 120)
        dot.operation = "DOT_PRODUCT"
        dot.inputs[1].default_value = direction
        link(geom.outputs["Normal"], dot.inputs[0])
        half = node("Math", -625, 130)
        half.operation = "MULTIPLY_ADD"
        half.inputs[1].default_value = half.inputs[2].default_value = .5
        link(dot.outputs["Value"], half.inputs[0])
        fac = half.outputs[0]
    total = node("Math", -300, 50)
    total.operation = "ADD"
    link(fac, total.inputs[0])
    link(mod.outputs[0], total.inputs[1])
    ramp = node("ValToRGB", -80, 50)
    ramp.color_ramp.interpolation = interpolation
    el = ramp.color_ramp.elements
    el.remove(el[1])
    for i, (pos, color) in enumerate(sorted(stops)):
        item = el.new(pos) if i else el[0]
        item.position, item.color = pos, linear(color)
    link(total.outputs[0], ramp.inputs[0])
    emit = node("Emission", 240, 50)
    link(ramp.outputs[0], emit.inputs[0])
    link(emit.outputs[0], node("OutputMaterial", 460, 50).inputs["Surface"])
    return mat
