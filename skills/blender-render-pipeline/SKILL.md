---
name: blender-render-pipeline
description: Render Blender animation in background mode and encode checked image sequences to video. Use for reproducible previews, failed frames, frame-rate conversion, sound alignment and delivery QA.
---

# Blender Render Pipeline

## Render from a known source

Record Blender version, source revision, active scene, camera, inclusive frame range, effective fps, resolution percentage, color management, engine and samples. Check linked assets and baked caches. Preserve the original file. Treat embedded scripts and drivers in unfamiliar files as untrusted.

Render the first, last and impact-adjacent frames to a fresh location. Inspect the pictures. Then render the entire range to a separate sequence folder. Blender processes command arguments in order. Set output and format after loading the file and before requesting frames.

```sh
blender -b Shot.blend -o //proof/ -F PNG -f 1,35,36,37,96
blender -b Shot.blend -o //frames/ -F PNG -s 1 -e 96 -a
python3 scripts/encode.py frames review.mp4 --fps 24 --first 1 --last 96 --audio guide.wav
```

Here the shot is saved beside the frames folder and already uses 24 fps. Use the script path relative to this skill. For incomplete renders, repair missing frames with the same scene, settings and cache. Do not silently reuse frames from another take.

## Check the delivery

[encode.py](scripts/encode.py) requires Python 3.10+, FFmpeg with libx264 and FFprobe. It checks numbered PNG headers, matching even dimensions, sequence length, decoded video count, average fps and optional audio duration. Give fractional rates as 24000/1001. It pads or trims the audio to the picture and refuses an existing output. Review audio offsets separately.

H.264 YUV 4:2:0 is for opaque review. Keep RGBA PNG or EXR masters when compositing transparency. Set the appropriate display transform before creating review frames. Confirm black levels, gradients and framing on the target player. Report commands, checks and any missing device review.
