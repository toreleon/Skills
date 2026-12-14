extends SceneTree

# Execute with godot --headless --script verify.gd -- /absolute/path/Bell.glb
func fail(message: String):
    push_error(message)
    quit(1)


func _initialize():
    call_deferred("run_check")


func run_check():
    var args = OS.get_cmdline_user_args()
    if args.size() != 1:
        return fail("Pass one exported GLB")
    var doc = GLTFDocument.new()
    var state = GLTFState.new()
    if doc.append_from_file(args[0], state) != OK:
        return fail("Failed GLB load")
    var model = doc.generate_scene(state, 24)
    if not model:
        return fail("No scene generated")
    root.add_child(model)
    var pivot = model.find_child("Pivot", true, false)
    var rope = model.find_child("LineTop", true, false)
    var player = model.find_child("*AnimationPlayer*", true, false)
    if not pivot or not rope or not player or not pivot.is_ancestor_of(rope):
        return fail("Check the hinge, cord and AnimationPlayer")
    var names = player.get_animation_list()
    if names.size() != 1:
        return fail("Expected one motion clip")
    player.play(names[0])
    var rest = Vector3.ZERO
    var impact = Vector3.ZERO
    var mount = Vector3.ZERO
    for frame in [1, 36, 96]:
        player.seek((frame-1)/24.0, true)
        var tip = model.to_local(rope.global_position)
        if frame == 1:
            rest = tip
            mount = pivot.global_position
            if abs(mount.distance_to(rope.global_position) - 1.803) > .002:
                return fail("Unexpected units")
        if mount.distance_to(pivot.global_position) > .001:
            return fail("Hinge moved")
        if frame == 36:
            impact = tip
            if abs(impact.x - rest.x + .75125) > .004:
                return fail("Contact pose drift")
        if frame == 96 and tip.distance_to(rest) > .018:
            return fail("Incomplete settle")
    print("PASS ", names, " | ", rest, " -> ", impact, " | ", state.get_meshes().size(), " meshes")
    quit(0)
