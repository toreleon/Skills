# Official resources for Blender video and game work

Research snapshot, 14 December 2026. A publisher's own agent skill, the Blender manual and a production add-on solve different problems. The seven Blender skills in this repository are independent work. None is endorsed by the projects below.

## Agent skills from their publishers

| Publisher and primary source | Job | How to combine it with Blender |
| --- | --- | --- |
| OpenAI [game-studio](https://github.com/openai/plugins/blob/main/plugins/game-studio/skills/game-studio/SKILL.md) | Choose a browser game workflow | Decide which shots are prerecorded, which states need sprite frames and which assets need runtime geometry before rigging. This skill targets browser games. |
| OpenAI [web-3d-asset-pipeline](https://github.com/openai/plugins/blob/main/plugins/game-studio/skills/web-3d-asset-pipeline/SKILL.md) and [shipping reference](https://github.com/openai/plugins/blob/main/plugins/game-studio/references/web-3d-asset-pipeline.md) | Prepare Blender assets for GLB or glTF delivery | Preserve named pivots, compare materials and count render primitives. Validate in the runtime before and after optimization. Use a target-specific texture and decoder budget. |
| OpenAI [sprite-pipeline](https://github.com/openai/plugins/blob/main/plugins/game-studio/skills/sprite-pipeline/SKILL.md) | Normalize an approved 2D animation | Keep a stable seed pose, frame dimensions and registration. For a pre-rendered 3D prop use the same Blender camera for all frames. Keep the pivot fixed when trimming an atlas. |
| Remotion [remotion-render](https://github.com/remotion-dev/skills/blob/main/skills/remotion-render/SKILL.md) | Export a composition or still | Feed the approved animation to a named composition when versioning edits, localized titles or overlays. Convert Blender frames to zero-based composition frames. Verify a still at the cue before exporting. |
| HeyGen [hyperframes](https://github.com/heygen-com/hyperframes/blob/main/skills/hyperframes/SKILL.md) | Assemble seekable HTML motion graphics | Place the Blender clip on the media timeline. Give each overlay an explicit start and end. Inspect the last visible pose before the exclusive end. Avoid running the game's input loop during export. |

The video skills work downstream of Blender. For a single shot with a locked mix, Blender plus FFmpeg is sufficient. The example uses this simpler path. The publisher skills were reviewed as references. No third-party agent packages were installed or executed.

## Blender project sources

The Blender project repository search for “skill” and the [Blender Studio Tools tree reviewed](https://projects.blender.org/studio/blender-studio-tools/src/commit/22a4a4c0fc7f6f4d8fd7960ed543eb65c58e7af7) did not identify a Blender Foundation SKILL.md collection. This finding is limited to the sources checked. Community results on [skills.sh](https://skills.sh/?q=blender) need individual authorship, licensing and code review.

- [Blender Studio Tools](https://projects.blender.org/studio/blender-studio-tools) provides production scripts, documentation and add-ons. [Blender Kitsu Shot Builder](https://projects.blender.org/studio/blender-studio-tools/src/commit/22a4a4c0fc7f6f4d8fd7960ed543eb65c58e7af7/scripts-blender/addons/blender_kitsu/shot_builder) separates templates and project configuration. Use this pattern to isolate reusable sets from shot-specific edits. A small local example can use named collections without a Kitsu service.
- [Inverse Kinematics](https://projects.blender.org/blender/blender-manual/src/branch/main/manual/animation/constraints/tracking/ik_solver.rst) explains chain length and the pole target. [Child Of](https://projects.blender.org/blender/blender-manual/src/branch/main/manual/animation/constraints/relationship/child_of.rst) explains the inverse transform for attachment changes. In the example, the arm follows one external wrist target and the rope follows the hinge.
- [Timeline markers](https://projects.blender.org/blender/blender-manual/src/branch/main/manual/animation/markers.rst) can bind cameras for multi-shot work. The example uses a single camera and markers for load, impact and release.
- [Rendering animations](https://projects.blender.org/blender/blender-manual/src/branch/main/manual/render/output/animation.rst) and [command-line rendering](https://projects.blender.org/blender/blender-manual/src/branch/main/manual/advanced/command_line/render.rst) inform the image-sequence workflow. Put render settings before the render action on the command line.

## Runtime interoperability

[Khronos glTF Blender IO](https://github.com/KhronosGroup/glTF-Blender-IO) maintains the importer and exporter. [Godot's 3D import guide](https://github.com/godotengine/godot-docs/blob/master/tutorials/assets_pipeline/importing_3d_scenes/available_formats.rst) recommends glTF 2.0 and explains its Blender integration.

The [ferry bell example](../examples/ferry-bell/README.md) caught two integration defects in a real engine. Separate per-object clips left the rope and hinge on different timelines. Exporting the initial frame at 1/24 second then shifted contact by one frame. The exporter now combines the scene animation and slides the first sample to zero. The Godot script checks for one clip and compares the expected world displacement at contact. This verifies geometry and timing. It does not certify visual parity or mobile performance.
