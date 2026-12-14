# Ferry bell

A four-second motion study of An pulling a previously tied cord on a moonlit landing. The camera moves toward the point of impact. The example uses original procedural geometry and painted shaders. It covers the pull and release. The knot is already installed at frame 1.

Run from the repository root in a fresh output directory. Tested with Blender 4.3.2, Python 3.12, FFmpeg, FFprobe and Godot 4.7.2. Blender runs its own Python. The game check uses Godot's headless GLTFDocument loader. No external textures, network services or API keys are needed.

## Build and inspect

```sh
D="$(mktemp -d)/ferry"
blender -b --factory-startup --python-exit-code 1 -P examples/ferry-bell/build.py -- "$D"
blender -b "$D/Ferry.blend" -o "$D/check" -f 18,36,82
```

The [builder](build.py) imports the skill scripts directly from this checkout. It writes an editable scene and review.json. It checks a stable mount, wrist reach, the grip during load, nominal striker clearance and projected origins over 96 frames. Check the rendered hand and its occlusion separately. The bend direction in the sleeve rig is specific to this camera.

| Blender frame | Video frame | Action |
| --- | --- | --- |
| 1 | 0 | Reach toward the installed rope |
| 18 | 17 | Fingers close and load begins |
| 36 | 35 | Strike at 35/24 seconds, sample 70000 at 48 kHz |
| 50 | 49 | Release starts |
| 96 | 95 | Residual motion near rest |

## Render video

```sh
blender -b "$D/Ferry.blend" -t 4 -a
python3 examples/ferry-bell/sound.py "$D"
python3 skills/blender-render-pipeline/scripts/encode.py "$D/frames" "$D/An-Bell.mp4" --last 96 --fps 24 --audio "$D/guide.wav"
python3 skills/motion-video-production/scripts/check_media.py "$D/An-Bell.mp4" --fps 24 --frames 96 --size 960x540 --audio --contact 35 --contact 49 --sheet "$D/review.jpg"
```

The [guide track](sound.py) synthesizes a chime with an onset from the shot report. The MP4 is a 960 × 540 review copy. Increase samples and resolution in the builder for a different delivery target. The source uses emission materials and the Standard view transform.

## Export the game prop

```sh
blender -b "$D/Ferry.blend" --python-exit-code 1 -P skills/blender-game-export/scripts/export_glb.py -- Bell "$D/Strike.glb" --palette --join-static
godot --headless --script "$PWD/examples/ferry-bell/verify.gd" -- "$D/Strike.glb"
```

Only the Bell collection ships. The game can address BellRoot, Pivot and LineTop. The three meshes use viewport colors as a lightweight material proof. Bake or recreate the painted look for a final game. The [Godot check](verify.gd) verifies a single clip, scale, stable hinge, contact displacement and return toward rest. It checks animation sampling and hierarchy only. Character, collision, scenery, sounds and game state remain separate.

For a live interaction, drive the grip from input during the pull. Commit one strike when the threshold is crossed, start the sound once, then animate the return from the release pose. Do not apply both a live rotation and the authored clip to the same pivot.
