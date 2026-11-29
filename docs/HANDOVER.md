# ALL CITY — handover at build sadeno-37

Supersedes the sadeno-5 handover for everything listed here. Non negotiables from that document still stand: Playwright screenshots before shipping, never invent roster facts, every ship bumps the stamp, sharpness gate 4.5. The deploy rule changed on 29 Nov: it is a push to `main`, not a zip (see below).

**Paths.** Most of this was written when the game lived in a temporary workspace. The game is now the GitHub repo `shunt8787-dev/AllCity`: the game is `game/`, these documents are `docs/` and the harness is `tools/h.py`. Source art and the sheet packers are not in the repo.

## Where it lives and how it ships (from 29 Nov)
- **Live:** https://allcity.shunt-309.workers.dev
- **Source:** GitHub `shunt8787-dev/AllCity`, branch `main`.
- **Deploy is a push to `main`.** Cloudflare is connected to the repo as a Worker named `allcity` (not a Pages project). It runs `npx wrangler deploy`, which reads `wrangler.jsonc` and serves `game/` as a static site. A push is live in under a minute. Hard refresh and read the stamp.
- Every push to `main` goes live, docs included. Push only when Steve says ship.
- The old zip upload site (allcity-3s8.pages.dev) stopped at sadeno-36 or earlier. It does not update. Steve can delete it.
- **Saved games belong to the address.** A save made on the old address does not show on the new one. There is no way to carry a save across yet.
- The sandbox Claude works in cannot open the live address, so Steve is the check on what is live.

## What changed since sadeno-5 (in order of how much it matters)

1. **The plate is the level (sadeno-28).** 79 of 109 levels (every street, lineside, rooftop and freeway level) are built off their backdrop. `PLATE_META` holds, per plate, the ground line, person height, and wall bands `[x0,x1,top,bottom]` as fractions of the 1350x760 cell. `plateGeom()` scales the plate so a person in it matches the player and pins its ground to the level ground. The plate is world locked (no parallax) and tiled; `crop` trims contaminated cell edges; a pole is drawn on every join. Spots are generated only inside wall bands: low spots must be within reach, anything higher becomes an ext/roller spot. `PLATE_ALIAS` maps duplicate images and 22 stand ins (`PLATE_STANDIN`) for plates that cannot work side on.
2. **Scaffolds (sadeno-30).** Walls taller than 190px get a climbable tube scaffold (`"scaffold"` plat + ladder + climb zone) with a normal wall spot above the planks (`s.scaf`). This puts climbing and jumping back into the flat plate levels.
3. **Yards (sadeno-29)** are a road of 3 to 5 whole carriages buffer to buffer. No floating roller spots. **Layups are one whole carriage** (`carriage_full_*.webp`, `CAR_SCENE`). Tier rects are measured off the Comeng. Paint cost gates the pick: 1/2/3/4 cans.
4. **Movement (sadeno-30).** Acceleration and turn weight on `vel.x`, 8 frame jump buffer, jump cut on release (only when `input.jump` was held at take off), landing dust, squash and stretch, footstep and landing sounds, camera that eases and leads. Measured: tap jump 58px, held 104px, 150ms to full speed.
5. **Painting feel.** The piece sweeps onto the wall behind a wet edge with mist. Sound is procedural WebAudio (`sndInit`, `sndSpray`, `sndTick`), started on first touch. No audio files.
6. **Fewd in play (sadeno-30).** `FEWD` pseudo owner. Once `huntStage()>=1` his red piece with 175 beside it is planted in about half of levels (`lvl.fewdSpot`, `s.fewd`, `s.fresh` = still wet drips). Going over it pays double, counts `G.player.fewdTaken`, and he texts at 1, 3, 6 and 10 (`FEWD_TAUNTS`, `fewdTauntCheck`, chained after `huntCheck` in `endRun`).
7. **The Hunt case file (sadeno-30).** `huntOpen()` from the backpack header: leads found, next lead threshold, how many of his you have taken back.
8. **Lookout and barks (sadeno-30).** If you have crew, one of them comes out with you (`lvl.lookout`, `lookoutAI`), follows, and calls it when a guard is walking up on you. Seaps stays undressed. Lads and guards say short lines over their heads (`BARK`, `bark`, `barkD`). The warning call is the placeholder "HEADS UP"; Steve to supply the right word.
9. **Streets end at the real Bunnings render.** Walking into the doors starts the heist.
10. **Characters.** Everyone uses the sprite renderer at one height (`personDrawH`). Clothes are painted then clipped to the body silhouette (`drawGearOn`). 83 colourways as data. Bumbags are real renders worn sling style. Wardrobe screen. Girl writers draw on female bodies.
11. **Graff in play is transparent cutouts**: `graff_atlas.webp`, 54 pieces, `GRAFF_RECTS`.
12. **Phone and story.** Corner notifications (`phonePing`), cracked handset (`phoneScene`), four hunt chapters at 2,200 / 5,200 / 9,500 / 15,000 respect (`HUNT`), Seaps gates on 900 respect with the pocket joke.
13. **Economy.** Getting pinched banks all run respect and costs cash plus one item. Escape pays +15. Buff and cap rates cut hard. Backpack pauses the game.
14. **Burner fill uses multiply**, not source-in, so letters keep their counters.
15. **Roster.** 133 free agents, 13 girl writers. From Steve (28 and 29 Nov): CI is Frost (head), Frame, Meant, Wuz, Ulcer and stays as it is (south east crew, `z:"se"`). It is Wuz. There is no Wuzlo. **70K is run by Bones** (spelled Bones, there is no Bonez). Renks is in a bunch of crews and is not the boss. **Puzl is the king of WCA**, with Dens and Reach, who are brothers and never go one without the other. **Hall of Fame kings** are `HOF_KINGS=[["Paris","Peril"],["Puzl"],["Merda"],["Dens","Reach"],["Jets","Pzor"]]`: three rungs are drawn and a pair fights back to back. No roster call is flagged provisional any more.
16. **Nine more alphabets in the letter picker (sadeno-31).** From Steve's font upload. They live on a second private sheet, `screens/fonts_private2.webp` (5 x 2 cells of 768), behind the same `PRIVATE_FONTS` switch. Slots: `throw11` Throw-up Font, `piece23` Graffonti 3D, `piece24` Graffonti flat, `piece25` RaseBasic, `piece26` ReskaGraf, `piece27` WildStyle Basic, `piece28` Whoa!, `hand11` RapScript, `hand12` Slanger. New slots always take the next number so saved picks (index arrays) keep pointing at the same font.
17. **Roller battle and abseil fit a landscape phone (sadeno-32).** Both canvases were `flex:1` with no `min-height:0`, so a canvas kept its default 2:1 shape as a minimum height. At 934x430 the board ran 119px past the bottom of the screen and took the Tray button and all four abseil controls with it. Fixed in CSS on `#rCanvas` and `#abCanvas`. Any new canvas in a flex column needs `min-height:0`.
18. **Batch 01 backdrops (sadeno-33).** Ten re-renders (bg0, bg1, cb1, cl1, gw6, ly1, ly2, ly3, ly6, rc1) live on a second sheet, `screens/plates_sheet2.webp`, with `PLATE_OFFSETS2`. `plateFor` checks it first. Each has its own `PLATE_META`. 12 stand ins remain in `PLATE_STANDIN`.
19. **Cover (sadeno-33).** `lvl.hides` now carries props as well as the under car zones: bins and a skip on streets, relay cabinets lineside, air conditioning units on roofs, drums on freeways (`levelCover`, `coverD`, `COVER_KINDS`). Pull down at one to hide. `PLATE_META[key].nooks=[[x0,x1,top,bottom]]` turns a doorway or lane mouth in a render into a hide (`kind:"nook"`); no plate has any yet. Rule: you cannot hide while a guard who can still see you ducked is looking at you (`L._hideNo`). Hidden players are skipped by guards, rivals, the van and freeway traffic. `playerLayer` draws you clipped under the sill in a yard, stepped back in a nook, or behind the prop.
20. **The divvy van (sadeno-33).** Streets only, not the intro or legal walls. `lvl.van`, `vanAI`, `vanD`, `vanWarnD`. About 2.5 seconds of warning, then it rolls through with a lamp on the footpath. Standing in the open is worth about 85 on the spotted meter, ducking about 20, hidden nothing. Past 55 it sets the nearest cop on you.
21. **Being seen is slower (sadeno-33).** A cop used to fill the spotted meter in a third of a second. Now it is 1.2 seconds point blank and about 2.8 at the edge of his sight (`near` factor in `guards`).
22. **Insides, first person (sadeno-34).** `rideThen(toId,go)` wraps the Go button on the node panel. If `G.player.at` is a different spot you ride there in the rear car of a Comeng. It replaced the side view version from sadeno-33.
    - **Art.** 35 of the 50 Comeng shots, packed into six sheets (`screens/fp_nav`, `fp_heat`, `fp_tag_a`, `fp_tag_b`, `fp_out`, `fp_cut` `.webp`). `FP_SHOTS` maps each shot name to its sheet and rectangle. Shot numbers and names are kept so art swaps need no logic change. Sheets are released when the ride ends.
    - **Looking around.** Three faces in `FP_FACES`: the cab end (shot 05), the doors (shot 03), down the carriage (whichever of shots 21 to 30 is true, `fpHeatShot`). Tap the screen edges to turn.
    - **Tagging.** `FP_SURF` lists ten surfaces: which face, its close up shot (11 to 20), the hotspot `q` on the face picture, where the tag lands on the close up `tr`, risk, pay and time. Tap a hotspot to step up, hold to write, let go to lower the marker, Step back to pocket it.
    - **Heat.** Passengers board as the ride goes on (`I.crowd` 0 to 3). One witness cycle (`I.wst` down, rise, look). Writing while they look climbs fast and faster the longer they stare. A platform stop puts every head up. Heat drops at 6 a second with the marker out, 11 pocketed, 14 facing the cab end. The strip top left (`#iEye`) is over your shoulder. At 100 the witness hits the button: fine, no respect, level starts 30 hotter.
    - **Leaning out.** Tap the door glass between stations (`FP_LEAN`). Heat becomes danger. Hold to tag the outside (`INS_OUT_NEED` seconds across as many leans as you like), let go before the stanchion (`o.a` reaches 1). Each outside is worth 5 insides. Wearing it ends the ride with nothing and 15 percent health.
    - **Pay.** 7 respect a point. Exposed surfaces pay 2. Killing the car (all ten) pays 6 more and moves you to the next carriage.
    - If the sheets fail to load the ride is skipped and the level starts.

## Render sheet (29 Nov, this is what Steve runs now)
Steve asked for one document, so the thing he runs is `docs/ALLCITY_RENDER_MASTER.md`: he uploads it to ChatGPT and types `BATCH 1`, `NEXT` and `ZIP`. 138 shots in 28 batches. The page at https://claude.ai/artifact/7vJWimVTDZTGivHER9MaKJ holds the same shots as complete messages with Copy buttons and is the fallback. `docs/RENDER_SHEET.md` explains both. It replaces the lists in render brief 2 and the requests in the Comeng shot map. Built by `tools/render_sheet.py` from the rows in `RENDER_BRIEF_2.md`, so change a row there and rebuild.
- **Issue 2 (29 Nov, evening).** Steve asked for better characters and for laneways and dumpsters to hide behind. Every street backdrop now carries a laneway as one of its two hiding places. Batch 29 adds two dumpsters and a rubbish pile. Batch 30 is a character trial. Batches 1 to 28 kept their numbers.
- **Characters as they are.** 184 sprite sheets in `SPRITE_DATA`, comic drawings, each one a strip of 20 poses 132 px tall, drawn about 60 CSS px tall on a phone (120 device px, so more pixels would not sharpen them). Guards (`guardsD`, `NPC_CAST`: cop, nss, rail, shop, six sheets each) only use poses 0, 2, 3 and 18: idle, two walk frames and alerted. The player is one of 34 bare base bodies (`box`, `bik`) with clothes painted on by `drawGearOn` from `GEAR_ANCH_RAW`, so a real person player means a few fixed outfits in place of the painted wardrobe. That is Steve's call after he sees the trial.
- **Character trial.** Batch 30 is one police officer as a real person on flat magenta: `cop_idle`, `cop_walk_1` to `cop_walk_4` and `cop_alert`, each pose an edit of the first. When it lands: key the magenta, scale to sprite height, put it on a new sheet, give that faction a four frame walk and add a ground shadow and a wet road reflection so he sits in the scene. If he holds together, do nss, rail and shop the same way.
- It exists because ChatGPT kept ignoring rules in a long file. `ALLCITY_COMENG_FULL_RES_REAL_RENDERS_BATCH_A` (29 Nov, 13 files) was one contact sheet, two frames with tags already on the walls and ten more aisle views from ten new camera spots, all named `fullres_NN`. None was a missing frame and nothing from it went into the game.
- The ten heat frames are now edits of `21_heat_00_empty` (REF E), so the camera cannot move. When they land, line each one up with REF E and paste only the people onto it.
- Props come back on flat magenta and get cut out here.
- Files are sorted here by what is in them. Steve does not rename anything.
- Not tested against ChatGPT from the sandbox. Batch 1 (three rooftops) is the test. Tune the cards from what comes back.
- When a batch lands and passes, add its shot names to `LANDED` in `tools/render_sheet_page.html` and publish the page again to the same link.

## Render brief 2 (29 Nov)
`ALLCITY_RENDER_BRIEF_2.md` (also in the project) is the current brief for ChatGPT: photoreal night, a real landmark on every skyline, two hiding places built into every backdrop. 69 backdrops in three lists (12 stand ins, 32 painted daytime, 25 night upgrades), 22 cover props, the divvy van, the train interior, 6 carriages, 7 story stills. When backdrops with cover come back, measure the recesses into `nooks`. When props come back, swap them into `coverD` and `vanD`.
23. **Line list in unlock order (sadeno-35).** Lines open in `LINE_SEQ` order (a difficulty curve: soft bosses first), each at 35 percent of the one before. The network list used to be grouped by region, which shuffled that order, and every lock message named the wrong line because it read the neighbour in the `LINES` data array. The list is now one run in unlock order with a step number, the region as a tag, a NEXT badge and real progress on the next line (`buildNetwork`). Open question for Steve: keep the difficulty order or make it geographic.
24. **Full size heat renders (sadeno-36).** Seven of the twelve `heat_current` renders replace shots 21, 22, 23, 25, 26 and 27 and add `25b_heat_station_crowd`. Sheets are now `fp_heat` (calm frames), `fp_heat_b` (station and look) and `fp_hot` (the old strips for 28, 29 and 30). The two tag spots on that view were re-measured to sit on the cream panel in every frame. Shot 24 is no longer used. Still missing in the new carriage: 24, 28, 29, 30 and a locked camera.
25. **First render sheet shots in the game (sadeno-37, built 29 Nov, on branch `render-sheet` until Steve says ship).** Batches 1, 3 and part of 4 came back named by shot and at full size. Seven of eight passed.
    - **Six stand ins have their own backdrop:** `cl2`, `cl4`, `cl8`, `sb5`, `up5`, `wm4`, on a third sheet `screens/plates_sheet3.webp` with `PLATE_OFFSETS3` and `plateSheet3Img`. `plateFor` checks sheet 3, then 2, then 1. They are out of `PLATE_ALIAS` and `PLATE_STANDIN`. Six stand ins remain: `bg7`, `cb5`, `cb6`, `fk5`, `hb5`, `ly5`.
    - **First nooks.** Each of the six has its doorways, pier gaps and drain pipes measured into `PLATE_META[key].nooks`, so the hiding places are in the picture. Tested by stepping into every one.
    - **ChatGPT draws things bigger than asked.** The brief says a door is 15 percent of the picture. Doors came back 18 to 30 percent. `ph` absorbs it (0.15 to 0.185), at the cost of plain sky across the top of the screen on the two rooftops.
    - **Rendered props are one file each** under `screens/props/` (`propImg(name)`), so a new prop never touches an old file. `bin_green.webp` is the first. `coverD` draws it for every bin until the red and yellow lids land. Cut off magenta by `tools/pack_s3.py` in the work folder (not in the repo).
    - **Rejected:** `cb6` came back as a title card of three stock photos. ChatGPT drew a picture for the `BATCH` command. Issue 3 of the master forbids that.
    - **Not received yet:** batch 2 (`bg7`, `ly5`, `cb5`, `fk5`, `hb5`) and the rest of batch 4 (`prop_bin_red`, `prop_bin_yellow`, `prop_skip`, `prop_charity_bin`, `prop_trolley`).
    - **Noticed, left alone:** the Bolte Bridge in `cl8` has cables, which the real bridge does not. Freeway traffic is still flat coloured blocks and will want the car props.
    - `tools/landed_test.py` enters each named level, reports what was built from its backdrop and shoots it. `tools/landed_hide.py` hides in every nook.

## Comeng shot map (29 Nov)
`ALLCITY_COMENG_SHOT_MAP.md` (also in the project) says what each of the 50 shots does and what to re-render. Shots 01 to 06 arrived as real renders. 07 to 50 are board panels blown up, so the game uses the clean board panels enlarged four times. The batch 03 carriage (shots 21 to 30) is a different train from batch 01. Re-render order: 21 to 30, then 11 to 20, then 31 to 40. When a re-render lands, replace the shot under the same name, repack the sheets and re-measure that shot's `q` or `tr` in `FP_SURF`.

## Render brief 4 (checked 29 Nov)
`ALLCITY_render_brief_4_individual_PNGs` is already in the game and has been since 1 August: the 34 weapon impact frames in `screens/fx/`, `boss_getnup`, `getnup_lesson` and `getnup_portrait`. A second copy sent on 29 Nov matched what is in the build. The 1024px files in it are blown up cuts from a grid sheet, so they hold no more detail than the 320px frames already shipped. Its two wall surfaces are not used: the tower block is portrait and the abseil screen is landscape, and the brick roller wall is darker and softer than the wall in the build. Sharper impact frames or a real abseil wall need fresh renders, one image each, landscape for the wall.

## Lettering pipeline (how to add a font)
- Each font is a 768x768 atlas: 6x6 grid of 128px cells, A to Z then 0 to 9. White fill, black outline, black drop block. Cap top near y 26, baseline near y 102.
- `GLYPH_M[fam][ch]` is the ink box of each letter as fractions of the cell. Missing digits are `null` and get borrowed from the same row (`glyphSrc`).
- `FONT_OFFSETS.public / private / private2` give each atlas's corner in its sheet. `FONT_SHEET_FILE` maps sheet name to file. `glyphAtlas` picks `private2` when the family is listed there.
- The picker (`fontRow`) shows one chip per family in the pool with no extra wiring.
- `PICK_ONLY` keeps a family out of MIXED (currently `throw11`). `FAM_TRACK` overrides letter spacing per family.
- Outline fonts need their faces filled white before they go in. The baker used for sadeno-31 does this by nesting depth, with a per letter list for letters that are solid in an otherwise outlined font (RaseBasic digits).
- `game/FONT_LICENCES.md` lists every slot, author and licence. The four Graffiti Fonts faces are free for personal non commercial use only.

## Gotchas added this stretch
- A plate locked level is wider than the old fixed `W`. The ground plat is stretched to `lvl.W+400` just before the exit is placed. Anything else that assumes `W` must use `lvl.W`.
- All plats are solid on both axes. A ladder must sit inside the end of the platform it serves; the climb code teleports you onto the top when you are within 80px of it.
- `GEAR.push` must run before `ALL_ITEMS` is built or new items resolve to fists.
- `drawGearOn` once threw on every frame because a variable was dropped; the loop's try/catch hid it. Watch the console for "frame skipped".
- The exit sits on a 30px kerb. You have to hop onto it. That is original behaviour.
- The test workspace does not persist. Clone the repo.
- Word art is trimmed to its ink and stretched to fill the spot (`paintGraff`), so a tall narrow alphabet still fills the box.

## Waiting on Steve
- The render sheet, batch 1 first as the test, then in page order: 12 stand ins, 23 props and the divvy van, 10 heat frames, 32 daytime backdrops, 23 more train shots, 6 carriages, 7 story stills, then the 25 night upgrades.
- He is to check the landmark named in each backdrop row before running it. They are Claude's picks.
- 38 graff files (26 re-render, 12 re-cut): `ALLCITY_RENDER_PACK.zip`. Pool goes 54 to 92.
- The Comeng re-renders are on the render sheet (batches 8 and 15 to 19).

## Next on the build side
- Swap the drawn cover props and van for renders as they land. The train interior and passengers in render brief 2 (part 5) are no longer needed: the Comeng shots replaced them.
- Measure doorways and lane mouths into `nooks` on new backdrops.
- Per fleet door positions for tier rects (all use Comeng numbers).
- A sightings layer on the network map so phone intel has somewhere to live.
- Story stills wired into the hunt chapters once they land.

## Test notes
- `h.enter` in the harness clears the guards. Enter with `enterLevel` directly when a test needs them.
- A test that gets busted starts the escape screen, and its timer can end the next level you enter. Clear guards and call `escEnd(true)` first.
- Freeway traffic knocks the player about. It skips a hidden player.
- Insides tests: set `G.player.rides=5` to skip the intro card, `INS.secs=9999; INS.stops=0` to freeze the trip, `INS.wst` and `INS.crowd` to stage a look. Hotspot centres come from `INS.fit` and `s.d.q`.
- Enlarging small art: Real-ESRGAN general x4v3 weights from its GitHub release, run through onnxruntime. Read the weights with a data only unpickler.
