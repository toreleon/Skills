# Playtest matrix

For each run record build, viewport, input device, initial save, ordered actions, expected facts, observed result and any screenshot or failing event. A single happy path misses most interaction bugs.

| Check | Exercise | Pass condition |
| --- | --- | --- |
| Pickup | Take a cord twice, revisit and reload | One cord, empty counter, no duplicate reward |
| Input parity | Drag, select and tap, then use keyboard on independent saves | Same facts, same installed art and same available next action |
| Geometry | Test wide, narrow, rotated and zoomed layouts | Art and zone stay aligned. Letterbox taps do nothing |
| Occlusion | Drop over a label, open dialog or foreground object | Only the visible eligible target responds |
| Failure | Try the strip on the eyelet and drop outside the scene | No item lost. No shutter state change |
| Cancellation | Start dragging, then cancel, switch tabs or lose capture | No dangling ghost, stale selection or blocked next tap |
| Duplication | Double tap, release a drag and immediately tap again | Single cost and reward. Fresh tap works |
| Branch order | Repair then fit, fit then repair | Both produce the same projection |
| Gesture | Cancel, short pull, threshold and long pull | Clear feedback, repeatable boundaries and button equivalents |
| Interruption | Reload during pickup, installation and cutscene | Coherent state, reachable next step and no permanent busy flag |
| Persistence | Load a prior version and try storage disabled | Known progress survives migration. Session-only mode is explained |
| Endings | Finish each path, replay memories, reset and resume | Correct ending, unchanged replay state, deliberate reset behavior |
| Accessibility | Use keyboard only, mute audio and enable reduced motion | Visible focus, readable cues and no mandatory animation timing |

## Helper contract

`artPoint` maps client coordinates through a borderless viewport and returns percentages in the source artwork. Pass the actual viewport bounds from the renderer. The default fit is centered contain. Supply crop offsets as fractions from 0 to 1 for other alignments. For rotated or transformed canvases, apply the inverse transform first.

`install` takes a JSON-compatible state with unique item IDs in `bag`, a `room` string and an object of Boolean `facts`. It returns the unchanged object on rejection. Rules name the item, room, target, permanent completion flag and optional required facts or reward. Inventory with stack counts needs a different rule.

`pull` classifies downward distance in CSS pixels. Use identical thresholds in previews and commits. These helpers do not draw the scene, attach listeners or write storage.
