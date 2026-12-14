# Directing video with Codex and Claude Code

Both agents can read the project, plan shots, author a timeline, invoke local renderers and inspect frames. A video generation service is optional. Separate access to a hosted model, licensed assets and paid rendering from the local edit. Keep secrets out of prompts and project files.

## Load this workflow

Copy this skill folder into the project's supported skill directory. Use `.agents/skills/motion-video-production/` for Codex or `.claude/skills/motion-video-production/` for Claude Code. Start a fresh session and confirm that the skill appears. Use the repository's existing Node environment and lockfile. Inspect third-party skills and commands before adding them.

**Codex example**

> $motion-video-production Read the scene and save logic. Stage a seven-second approach at 24 fps. Show a raised ramp, a cable under load and boards touching the landing at frame 152. Create a silent animatic, inspect frames 151–153, then sync a hinge hit. Preserve both endings. Report actual checks.

**Claude Code example**

> /motion-video-production Review this same shot from its source, reference sheet and timing notes. Render the first, contact and last frames. Identify any sliding contacts or changes of silhouette, patch their causes, rerender and compare. Return the commands and unresolved issues.

The two prompts work independently. When handing off, pass the committed source revision, shot table, locked references, frame rate, expected outputs and last review frames. Keep actions in the game state machine and render the same saved pose after a reload.

## Choose a production path

| Path | Good fit | First check |
| --- | --- | --- |
| Remotion with React | Parameterized sequences, title design, localization, repeatable edits | Scrub to an arbitrary frame and compare it with the corresponding still |
| HyperFrames with HTML | HTML artwork, text layouts, CSS and seekable GSAP timelines | Check timing attributes, root duration and registered timelines |
| Canvas or a 3D renderer plus FFmpeg | Custom rigs, contact solves, projected geometry, shared interactive state | Confirm the pixel format, frame count, pivots and foot placement |
| Reference-conditioned video model | Atmospheric inserts or exploratory motion from authorized references | Compare first and last poses, count props and inspect every contact before integrating |

### Remotion

Read the [official skills index](https://github.com/remotion-dev/skills), [markup guidance](https://github.com/remotion-dev/skills/blob/main/skills/remotion-markup/SKILL.md) and [render instructions](https://github.com/remotion-dev/skills/blob/main/skills/remotion-render/SKILL.md). If adding these skills, the upstream command for an existing Remotion project is `npx remotion skills add`. Check licensing for the actual project.

Use a composition with explicit fps, dimensions and durationInFrames. Drive local transforms from `useCurrentFrame()`. Clamp interpolations at the end of a shot. Set relative timing with sequences. A component inside a sequence uses its local frame. Export by composition ID to avoid interactive selection.

```sh
npx remotion compositions
npx remotion still Ferry out/contact.png --frame=152
npx remotion render Ferry out/ferry.mp4
```

### HyperFrames

The [project](https://github.com/heygen-com/hyperframes) and [authoring skill](https://github.com/heygen-com/hyperframes/blob/main/skills/hyperframes/SKILL.md) describe local rendering and integration with both agents. The upstream installation command is `npx skills add heygen-com/hyperframes`. Select only the skills relevant to the job.

Give timed clips explicit start and duration in seconds. Build a paused timeline registered under the composition ID in `window.__timelines`. The final visible pose must fall before the exclusive end. Use the framework's media timeline for sound. Avoid wall-clock animation and player controls inside the export. Run the following in a configured project.

```sh
npx hyperframes doctor --json
npx hyperframes check --json
npx hyperframes snapshot --review
npx hyperframes render
```

### Custom animation and FFmpeg

Generate one complete frame for each index from 0 through 167. In this example the renderer writes raw RGBA pixels to stdout and logs to stderr. Match the actual buffer dimensions and keep writes in order with backpressure. Mux a stereo mix aligned to the same origin. At 24 fps and 48 kHz each frame spans 2,000 samples.

```sh
node scene.cjs render ferry | ffmpeg -f rawvideo -pixel_format rgba -video_size 1280x720 -framerate 24 -i - -i mix.wav -c:v libx264 -crf 18 -pix_fmt yuv420p -c:a aac -movflags +faststart ferry.mp4
python3 scripts/check_media.py ferry.mp4 --fps 24 --frames 168 --size 1280x720 --audio --contact 152 --sheet /tmp/contact.jpg
```

Keep live pull gestures as a parameter from zero to one. On release, use a damped oscillator that starts at the last drawn position. A prerecorded video is appropriate for the uninterruptible ferry turn. A short, skippable close-up can bridge the transition from an inventory item to a permanently changed scene.

## Example shot sheet

| Frames at 24 fps, inclusive | Action | Review |
| --- | --- | --- |
| 0–31 | Establish the ferry against the dock | Ramp raised, quay edge visible |
| 32–107 | Turn the bow toward camera | Keep the hull on the waterline and the flag on the same mast |
| 108–151 | Lower the ramp | Rotate around the hinge and update both cables |
| 152 | Land | Endpoints touch the edge, impact begins at sample 304000 |
| 153–167 | Rebound, then hold | Avoid reflections over solid boards and match the next playable state |

## Further reading

- [OpenAI agent skills](https://developers.openai.com/codex/skills) and [Anthropic's public skill examples](https://github.com/anthropics/skills) explain reusable instructions and packaging.
- [Adobe's animation principles](https://www.adobe.com/uk/creativecloud/animation/discover/principles-of-animation.html) explain anticipation, arcs, staging and secondary motion. Apply them to poses and force before polishing.
- [OpenAI's Sora prompting guide](https://developers.openai.com/cookbook/examples/sora/sora2_prompting_guide) and [Google's video prompt guide](https://docs.cloud.google.com/gemini/platform/models/video/video-gen-prompt-guide) cover camera language, action beats, visual references and sound. For generated inserts, specify one action at a time, preserve lighting and revise one variable per test. Check model availability separately.
