# What the references teach

These notes use public production interviews, developer descriptions, technical documentation and craft reporting. The right column contains proposed design decisions for **new** projects. No entry implies inspection of private game assets, a full playthrough or knowledge of an undocumented production pipeline.

## Study the job of the image

| Source and supported observation | A question for a new game |
| --- | --- |
| [Pentiment, Josh Sawyer interview](https://news.xbox.com/en-us/podcast/pentiment-herman-miller-gaming/) and [Xbox Wire](https://news.xbox.com/en-us/2022/11/15/pentiment-available-now/). The team researched a transition between manuscript and print culture and synthesized a period-specific treatment. | What would a person in this setting use to record a memory? Let a ledger, rubbing, or family album influence edges, layout and transitions. |
| [Detention, Red Candle Games](https://store.steampowered.com/app/555220/Detention/). The creators specify a school, 1960s Taiwan, martial law and local beliefs. | Can a player identify the institution and decade from everyday objects before the uncanny event? Choose a local source for each consequential detail. |
| [Gorogoa, Annapurna Interactive](https://annapurnainteractive.com/games/gorogoa). Players arrange and combine illustrated panels. | If two images must join, where do their lines, scale and silhouettes need to meet? Test the join before polishing either side. |
| [Monument Valley 3, ustwo games](https://ustwogames.co.uk/our-games/monument-valley-3/). The team names architecture and experimental art among its influences. Rotating the environment reveals paths. | Which planes must share projected edges? Build a geometry mock-up and rotate it before asking for surface art. |
| [Return of the Obra Dinn, Lucas Pope](https://obradinn.com/). The official presentation couples minimal color with a maritime investigation. | In a crowded scene with little color, can the player distinguish individuals by build, posture and tools? Test two easily confused witnesses. |
| [Unpacking, Witch Beam](https://www.unpackinggame.com/). Placing belongings across eight moves reveals a life. | Which possession should return, change or disappear? Keep its outline recognizable at inventory scale across years. |
| [GRIS, Nomada Studio](https://nomada.studio/gris-game/). Emotional development, a changing dress, abilities and new paths are connected. | Which visible change can express both a character beat and a new action? Show the rule in a safe scene first. |
| [Cuphead, Studio MDHR](https://www.cupheadgame.com/). The team describes hand-drawn cel animation, watercolor backgrounds and jazz. | Can foreground animation and scenery use different edge treatments yet share the same period? Test a held pose against the busiest background. |
| [Baba Is You, Hempuli](https://hempuli.com/baba/). Playable objects represent the rules themselves. | Does a player distinguish a movable rule from ordinary labels immediately? Reserve one shape and spacing system for syntax. |

## A series can keep its identity and change its emphasis

These seven examples draw on the developers' Steam descriptions. They describe the **brief**, not a measured analysis of linework or a license to reuse imagery.

| Release | Evidence | Transferable experiment |
| --- | --- | --- |
| [Paper Bride](https://store.steampowered.com/app/1735950/) | Folklore, village customs and a buried story | Establish an ordinary local practice before introducing one impossible detail. |
| [2 · Zangling Village](https://store.steampowered.com/app/1879380/) | More detailed clues and illustrated dialogue. The [art collection listing](https://store.steampowered.com/app/1945200/) separates character, scene and promotional material. | Draw a playable clue, a dialogue pose and a cover separately. Compare their different detail budgets. |
| [3 · Unresolved Love](https://store.steampowered.com/app/1939790/) | Neighboring village and town, more dynamic presentation | Keep one recurring object stable and vary the built environment around it. |
| [4 · Bound Love](https://store.steampowered.com/app/2286770/) | A different puzzle emphasis and more paper figures | Pick one material and make its physical properties determine the action. Folding changes a silhouette. |
| [5 · Two Lifetimes](https://store.steampowered.com/app/2600570/) | Staging, dreams, illusions and consultation with experts | Repeat one room through a theatrical frame. Change one cue that reveals what is staged. |
| [6 · Nightmare](https://store.steampowered.com/app/3227760/) | A story crossing time, folklore research and otherworldly backdrops | Keep a fixed viewpoint. Vary one historically grounded repair or layer of wear between eras. |
| [7 · Lethal Bond](https://store.steampowered.com/app/3627790/) | A town between realms, new protagonist and returning cast | Put a newcomer beside a returning character at small scale. Check that silhouette and gesture alone identify each. |

## Material and implementation checks

- [Việt Nam News, Đông Hồ market and printing](https://vietnamnews.vn/sunday/1637662/traditional-market-revives-dong-ho-folk-paintings.html) documents the regional craft, its festive context and the cutting, inking and pressing process. [Tate on woodcut](https://www.tate.org.uk/art/art-terms/w/woodcut) explains relief printing. A fictional night scene using broad cut shapes is an adaptation. Do not present it as a traditional print or infer a funeral custom from that craft.
- [MDN on crisp pixel art](https://developer.mozilla.org/en-US/docs/Games/Techniques/Crisp_pixel_art_look) and [Godot on multiple resolutions](https://docs.godotengine.org/en/stable/tutorials/rendering/multiple_resolutions.html) describe scaling constraints. Inspect the actual pixel grid, palette, display scale and movement. A generated image can suggest shapes while failing the grid.
- [Nielsen Norman Group on visual hierarchy](https://www.nngroup.com/articles/visual-hierarchy-ux-definition/) offers attention cues. [W3C on use of color](https://www.w3.org/WAI/WCAG22/Understanding/use-of-color.html) supports a second signal for meaningful color changes. Apply these ideas to clues without making every interactive object glow.

## New-project research record

For each relevant reference, record its URL or supplied filename, what you inspected, one supported observation, a design inference and how you will test that inference. If you only read a store description, use it to reason about the creator's stated intent. Inspect actual gameplay frames before making claims about framing or palette. Replace analogies that fail the project's camera or cultural context.
