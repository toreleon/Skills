# From a game brief to image tests

## One-page art bible

Fill the following once per project. Carry the invariant lines into every shot. Keep the frame-specific action short enough to check against a single image.

| Decision | Record |
| --- | --- |
| Experience | Player verb, emotional turn, camera, minimum display size, smallest critical cue |
| Evidence | Local source, gameplay comparison, different medium, what each contributes, uncertainties |
| Place and time | Three verifiable working details, one deliberately fictional detail, one excluded cliché |
| Composition | First, second and third read. Horizon, silhouette, blank area and actual HUD footprint |
| Material | What makes the mark, what remains bare, how corners end, where the surface absorbs or reflects light |
| Values and color | Lightest reserve, largest midtone, resting dark, accent meaning and a shape cue for grayscale |
| Continuity | Recurring shape, prop proportions, portrait landmarks, hand scale, wear map, warm/cool limits |
| Production | Asset type, target dimensions, camera, layer order, immutable landmarks, state changes, localization surfaces |
| Acceptance | What a viewer must identify, at what size, under which input or motion condition, and what triggers another pass |

## Reusable prompt structure

Write concrete image instructions. Include only exclusions that fix likely errors. Keep exact symbols, countable clues, UI and long text on authored layers when accuracy matters.

> Produce [asset and frame] for [action]. From [camera] the eye first finds [shape against value], then [secondary landmark]. Leave [precise area] quiet for [UI or motion]. The place is [period, locality, work practice]. Draw [material] using [specific mark behavior]. Limit [high contrast or saturation] to [function]. Preserve [anchor and occlusion]. Change only [delta]. Remove [specific competing feature].

For an existing game, specify each supplied reference's role. A composition reference may carry unwanted lighting. A color reference may show the wrong camera. If the generator keeps copying the old finish, replace the composition reference with a measured sketch or a text layout and retest.

## Worked study · An empty ferry landing

**Question.** Can the player find the pull ring before noticing that the ferry has no crew? For this fictional Vietnamese crossing, the art direction treats absence as the disturbing event. The plain bell, ferry geometry and fishing equipment are design choices to check against local references before historical sign-off.

**Constant layout.** A fixed wide view. Timber bell support in the left quarter, vehicle ferry broadside just right of center, wire-guard kerosene lamp at the far right. A broken pull leaves an open ring against water. Leave room below the ring for a vertical pull. Keep the lower middle quiet for inventory. Avoid a bright moon and decorative light streaks that compete with the ring.

Generate one base frame per candidate using that layout and **one** of the following treatments.

- **Ink.** Brush ink on warm gray fibrous paper. A charcoal wash closes the sky. Leave pale water untouched behind the ring. The distant bank disappears into wash. Dry edges on timber, crisp iron outline. A scrap of rust-colored fabric is the only pigment. The lamp flame is a pin of bare paper.
- **Relief.** A soot-black key shape with blunt cuts. Indigo sky, ochre machinery, buff paper water, a small vermilion tie. Use three broken gouge marks to describe a ripple. No modeled highlights. Let the ferry and the bell remain separate at thumbnail size.
- **Pixel concept.** Build silhouettes in connected blocks of plum, lavender and putty. A pale cluster surrounds the empty ring. Water uses horizontal bands. Keep cables away from the skyline. For production, redraw at the real grid and inspect the palette and scaling.

**Assessment of a trial.** Ink gave the clearest break between metal and water and left the empty ferry quiet. The print had the boldest symbol shapes, but the ochre ferry and decorative waves pulled attention away from the repair. The pixel treatment isolated the ring well but introduced a bright outline and variable pixel widths. Choose ink for the present. Reserve print for an in-world keepsake if justified. The pixel study would need a different production pipeline.

**Second room prompt.** Use the selected landing as the material reference only. Face an empty ticket counter. Preserve the three value groups and dry brush edges. Leave an abandoned chair behind an open ledger. A torn ticket protrudes below the page as the only muted red shape. Give its notched silhouette a pale backing. A simple clock and an empty ticket slot remain readable. Keep paper faces blank for authored clue marks.

**State edit prompt.** Reuse the approved landing at its original framing. At the bottom of the clapper ring replace broken fibers with a taut cord that threads behind the near iron lip. Keep the aperture visible. Add one tight hitch, a red binding and a closed pull loop above the bottom edge. Preserve every other landmark, including the ferry rail and far bank. Compare the unchanged water and timber. If they drift, register and isolate the local change before shipping.

## Offline comparison

From the skill directory, pass two or more local PNG, JPEG or WebP images and a new output filename.

```sh
python3 scripts/study.py --title "Landing studies" --out /tmp/landing.html \
  "Original=/path/to/base.png" "Ink=/path/to/ink.png" "Relief=/path/to/print.png"
```

The output embeds copies of the supplied images. Keep it private when the references are private. Inspect the two selections with the wipe control. Use grayscale to check shape cues, the narrow preview to examine hierarchy and the guide to flag likely HUD conflicts. The guide is an approximation. Check the real HUD in the build. Unmatched aspect ratios are shown without cropping. Use matching views to assess registration.

For each pair record where the gaze landed first, whether the smallest clue survived, what changed outside the intended area and a reason to keep or reject each candidate. A wipe can expose drift but cannot certify pixel alignment. Do not present an internal review as a user test.
