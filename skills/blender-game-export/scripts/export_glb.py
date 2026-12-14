"""Export one self-contained collection from a disposable background session."""
from pathlib import Path
import sys
import argparse
import bpy


def export(collection, path, palette=False, join_static=False):
    if not bpy.app.background or not bpy.data.filepath:
        raise RuntimeError('Load a saved source file in a fresh background process')
    if path.suffix.lower() != '.glb' or path.exists():
        raise ValueError('Choose a new .glb destination')
    scene = bpy.context.scene
    scene.frame_set(scene.frame_start)
    objects = list(bpy.data.collections[collection].all_objects)
    if not objects or not any(o.type in {'MESH', 'CURVE'} for o in objects):
        raise ValueError('Collection contains no geometry')
    for o in objects:
        if o.parent and o.parent not in objects:
            raise ValueError('Missing parent of '+o.name)
        if o.type not in {'MESH','CURVE','ARMATURE','EMPTY'}:
            raise ValueError('Exclude non-game object '+o.name)
        if not o.visible_get() or o.hide_select:
            raise ValueError('Enable selection and visibility for '+o.name)
    bpy.ops.object.select_all(action='DESELECT')
    if palette:
        # Explicit preview fallback for nonportable shader graphs. Never save the source.
        for mat in {slot.material for o in objects for slot in o.material_slots if slot.material}:
            mat.use_nodes = False
            mat.roughness = .63
    layer = bpy.context.view_layer
    for obj in [o for o in objects if o.type == 'CURVE']:
        if obj.data.shape_keys or obj.data.animation_data:
            raise ValueError('Bake animated curve data first')
        layer.objects.active = obj
        obj.select_set(True)
        bpy.ops.object.convert(target='MESH')
        bpy.ops.object.select_all(action='DESELECT')
    if join_static:
        buckets = {}
        for obj in bpy.data.collections[collection].all_objects:
            if (obj.type == 'MESH' and obj.parent and obj.parent.type == 'EMPTY'
                    and not (obj.animation_data or obj.constraints or obj.modifiers or obj.children
                             or obj.data.shape_keys or obj.data.animation_data)):
                buckets.setdefault(obj.parent.name, []).append(obj)
        for meshes in buckets.values():
            if len(meshes) < 2:
                continue
            layer.objects.active = meshes[0]
            for obj in meshes:
                obj.select_set(True)
            bpy.ops.object.join()
            bpy.ops.object.select_all(action='DESELECT')
    for obj in bpy.data.collections[collection].all_objects:
        obj.select_set(True)
    res = bpy.ops.export_scene.gltf(filepath=str(path.resolve()), export_format='GLB',
        use_selection=True, export_cameras=False, export_lights=False, export_extras=True,
        export_animations=True, export_animation_mode='SCENE', export_frame_range=True,
        export_anim_scene_split_object=False, export_anim_slide_to_zero=True,
        export_force_sampling=True, export_yup=True)
    if 'FINISHED' not in res or not path.is_file():
        raise RuntimeError('GLB export failed')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('collection')
    parser.add_argument('path', type=Path)
    parser.add_argument('--palette', action='store_true')
    parser.add_argument('--join-static', action='store_true')
    export(**vars(parser.parse_args(sys.argv[sys.argv.index('--')+1:])))
