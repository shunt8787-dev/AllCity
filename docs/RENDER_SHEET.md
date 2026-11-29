# ALL CITY render sheet

The run sheet for every render the game is waiting on. It replaces the lists in `RENDER_BRIEF_2.md` and the requests in `COMENG_SHOT_MAP.md` as the thing Steve runs.

**The page Steve uses:** https://claude.ai/artifact/7vJWimVTDZTGivHER9MaKJ

**The file Steve uploads to ChatGPT:** `docs/ALLCITY_RENDER_MASTER.md`. One file with the same 138 shots. He types `BATCH 1`, then `NEXT` for each picture, then `ZIP`. It writes each template once and each shot gives only what changes. The build proves that every shot filled by the file's own rules equals the full message on the page. The page is the fallback when a chat will not follow the file: its messages are complete and need no file.

## Why it is built this way
ChatGPT ignored rules that lived in a long file. It returned boards cut into panels, moved the camera between frames, drew tags on the walls and renamed everything `fullres_01`.
So nothing depends on it reading a file or remembering a rule:

- **One message per shot and every message is complete.** It carries its own camera, layout, look and never list.
- **Sequences are edits of one locked picture.** The ten heat frames are edits of the empty carriage frame that is already in the game. The stanchion run is edits of its first frame.
- **Props come back on flat magenta.** We cut them out here. A drawn checkerboard is the usual failure when you ask for transparency.
- **Sorting happens here.** Whatever names come back, the files are matched to shots by what is in them.
- **Every file is measured on arrival:** pixel size, sharpness, grid lines and flat camera.

## How Steve runs a batch
1. New ChatGPT chat for each batch.
2. Attach the reference picture the batch names to the START message. Send START and wait for READY.
3. Send each shot, one per message.
4. Send ZIP. Send the zip to Claude.

## Batches in run order (147 shots)

| batch | what | reference | shots |
|---|---|---|---|
| 1 | Rooftops, stand ins | REF B rooftop | `cb6`, `cl2`, `cl4` |
| 2 | Freeway walls, stand ins (1 of 2) | REF C lineside | `bg7`, `ly5`, `cb5`, `fk5`, `hb5` |
| 3 | Freeway walls, stand ins (2 of 2) | REF C lineside | `sb5`, `up5`, `wm4`, `cl8` |
| 4 | Bins and street junk | none | `prop_bin_red`, `prop_bin_yellow`, `prop_bin_green`, `prop_skip`, `prop_charity_bin`, `prop_trolley` |
| 5 | Parked cars and street furniture | none | `prop_car_sedan`, `prop_car_ute`, `prop_car_hatch`, `prop_van_white`, `prop_bus_shelter`, `prop_phone_box` |
| 6 | Stacks and rail gear | none | `prop_crates`, `prop_pallets`, `prop_relay_box`, `prop_sleepers`, `prop_cable_drum`, `prop_buffer_stop` |
| 7 | Roof gear, road gear and the divvy van | none | `prop_ac_unit`, `prop_water_tank`, `prop_jersey_barrier`, `prop_drums`, `prop_divvy_van` |
| 8 | Heat frames, one chat, in this order | REF E empty carriage | `22_heat_20_distant_passenger`, `23_heat_35_phone_passenger`, `26_heat_65_two_passengers`, `27_heat_75_glance`, `28_heat_85_turning`, `29_heat_redline`, `30_caught_witness`, `24_heat_45_shift`, `25_heat_55_standing_witness`, `25b_heat_station_crowd` |
| 9 | Streets, night redo (1 of 2) | REF A street | `sd1`, `sd3`, `cg1`, `cg3`, `sb1`, `wm3` |
| 10 | Streets, night redo (2 of 2) | REF A street | `mn3`, `cl3`, `up1`, `wb1`, `mn1`, `nl1` |
| 11 | Rooftops, night redo (1 of 2) | REF B rooftop | `cg6`, `sb6`, `wm5`, `wb6`, `mn7`, `cl9` |
| 12 | Rooftops, night redo (2 of 2) | REF B rooftop | `up6`, `sd6`, `hb1`, `pk6`, `hb6` |
| 13 | Lineside walls, night redo | REF C lineside | `gw3`, `up3`, `bg3`, `cl5` |
| 14 | Freeway walls, night redo | REF C lineside | `sd5`, `pk5`, `cg5`, `mn6`, `wb5` |
| 15 | Tag close ups (1 of 2) | REF E empty carriage | `11_tag_cab_side_panel`, `12_tag_window_door_panel`, `13_tag_lower_window_panel`, `14_tag_stainless_door`, `15_tag_header_panel` |
| 16 | Tag close ups (2 of 2) | REF E empty carriage | `16_tag_cab_bulkhead`, `17_tag_low_behind_seat`, `18_tag_between_windows`, `19_tag_emergency_panel_risk`, `20_tag_hero_pov` |
| 17 | Leaning out: doorway and tagging | none | `31_doorway_safe_inside`, `32_lean_out_start`, `33_exterior_tag_start`, `40_jump_back_inside` |
| 18 | Leaning out: the stanchion, one chat, in this order | none | `35_exterior_tag_forward`, `36_danger_40`, `37_danger_65`, `38_danger_80`, `39_danger_release_now` |
| 19 | Ride cards | REF E empty carriage | `41_lad_marker_closeup`, `46_crew_after_run`, `49_trackside_comeng_pass`, `50_completion_hero` |
| 20 | Six fleets, side on | REF D carriage | `carriage_xtrap`, `carriage_xtrap2`, `carriage_hitachi`, `carriage_hcmt`, `carriage_siemens`, `carriage_vlocity` |
| 21 | Story stills (1 of 2) | none | `story_10_freshfewd`, `story_11_the175`, `story_12_tair`, `story_13_whitevan` |
| 22 | Story stills (2 of 2) | none | `story_14_stylemachine_ext`, `story_15_stylemachine_int`, `story_16_seaps_roof` |
| 23 | Streets, upgrade (1 of 2) | REF A street | `al1`, `al3`, `bg2`, `gw1`, `gw2` |
| 24 | Streets, upgrade (2 of 2) | REF A street | `fk1`, `pk1`, `hb2`, `rc2`, `nl2` |
| 25 | Rooftops, upgrade | REF B rooftop | `al6`, `bg8`, `fk6` |
| 26 | Lineside walls, upgrade (1 of 2) | REF C lineside | `al2`, `cb2`, `fk2`, `pk2`, `sd2` |
| 27 | Lineside walls, upgrade (2 of 2) | REF C lineside | `cg2`, `sb2`, `mn2`, `wb2`, `wm2` |
| 28 | Freeway walls, upgrade | REF C lineside | `al5`, `gw5` |
| 29 | Dumpsters and rubbish | none | `prop_dumpster`, `prop_dumpster_open`, `prop_rubbish_pile` |
| 30 | Police officer, one chat, in this order | none | `cop_idle`, `cop_walk_1`, `cop_walk_2`, `cop_walk_3`, `cop_walk_4`, `cop_alert` |

The 38 graff pieces are not in the sheet. Each needs one of Steve's photos and they keep their own prompt in `PROMPTS.md`, section 4.

## References
Full size copies are in `docs/render_refs/`.

- REF A street, REF B rooftop and REF C lineside are batch 01 backdrops. REF C also serves the freeway walls.
- REF D carriage is the Comeng yard render.
- REF E empty carriage is `21_heat_00_empty` as it sits in the game (heat_current_04). The tag spots on that view are measured on it, so edits of it need no new measuring.

## When renders land
- Heat frames: line each edit up with REF E, then paste only the people onto REF E so the carriage is pixel locked across all ten.
- Props: key the magenta, trim and put them on a new sheet. Swap them into `coverD` and `vanD`.
- Backdrops: new sheet, new `PLATE_META`, measure the two hiding places into `nooks`.
- Close ups and lean out shots: repack the `fp_` sheets and measure each `tr` and `q` again.

## One message of each kind

### backdrop (`bg7`)

```
SHOT bg7. Make exactly ONE picture: a single image that fills the whole frame. Not a grid, not a contact sheet, not a board, not panels, not several options, not a before and after. No border.

WHAT: a backdrop for a 2D side scrolling game. The place is EastLink at Boronia Rd, Wantirna, Melbourne, Australia. Full night, straight after heavy rain.

CAMERA: dead flat and front on, like an architect's elevation drawing. The camera is square to the wall. Every horizontal line is perfectly level. No vanishing point. No road, street or track running away from the camera. No three quarter angle. If a reference picture was attached at the start of this chat, match its camera and finish only. Never copy its buildings.

LAYOUT, top to bottom:
1. Top third: storm cloud and the skyline.
2. Middle: the concrete wall or abutment.
3. The ground line is dead level across the full width, 80 percent of the way down the picture. It is where the wall meets the service strip.
4. Below the ground line: a gravel service strip, then the wet edge of the road.

SCENE: A concrete abutment or sound wall beside or under a freeway overpass. No vehicles. Here: ribbed precast concrete sound wall with a band of coloured translucent panels along the top, one group of overpass piers, grassed verge. One green freeway direction sign reading "Boronia Rd" in white letters.

SKYLINE: The Dandenong Ranges as a dark ridge with the red lights of the Mount Dandenong TV towers on top. This sits behind the top of the wall, in the top third, lit the way it is at night. It never overlaps the wall. Behind the top of the wall there are three layers of depth: near roofs, trees and wires, then dark shapes in the middle distance, then the landmark against the lit cloud.

BLANK WALL: at least 45 percent of the width is blank paintable surface at ground level: plain concrete. Clean and lit from above. No signs, windows, pipes, bins, lights or plants in front of it. The game paints its own graffiti there.

HIDING PLACES: exactly two, at ground level, reached by walking along the service strip. In the left half: the dark gap between two bridge piers, nearly black inside. In the right half: an emergency phone bay recessed into the wall, in heavy shadow. Neither is within 8 percent of the left or right edge. Neither sits in the middle of a blank wall.

SCALE: a standard door is 15 percent of the picture height. Everything keeps that scale.

EDGES: the far left and far right 5 percent are plain continuing wall and sky with nothing cut in half, because the game repeats this picture side by side.

LOOK: a frame from a big budget crime film shot on location at 2 am, straight after heavy rain. It is a real photograph. Not a painting, not an illustration, not a 3D render. Striking and moody, never a plain record shot. Deep clean blacks. Warm sodium orange pools of light against cold blue and teal shadow. One small accent of coloured light from a source outside the frame (a red rail signal, a green traffic light or a pink neon) bleeding across the wet ground. Low storm cloud lit from below by the city glow. The wet ground is black glass with long sharp reflections. Thin mist only in the far distance behind the buildings, so the skyline glows in layers. Real age on every surface: chipped brick, water stains, rust runs, patched render. Pin sharp from the ground to the roofline. No blur, no depth of field, no film grain, no vignette, no lens flare.

PLACE CHECK: it must look like that real part of Melbourne. Red brick, rendered concrete, bluestone, corrugated iron, roller shutters, cast iron verandahs, tram and train overhead wires, paling fences, gum trees, plane trees. Left hand traffic. Nothing American: no yellow cabs, no fire escapes, no brownstones, no US road signs, no fire hydrants.

NEVER: no people, no animals, no vehicles. No graffiti, tags, stickers or posters. No shop names, brand names, captions, watermarks or signatures. The only readable text in the picture is the sign "Boronia Rd".

SIZE: 16:9 landscape, the largest size and the highest quality you can make. Use the image tool directly. Never use code to crop, resize, upscale, sharpen or join pictures.

Give the image tool this whole message, section by section. Do not shorten it, summarise it or leave a section out. Do not ask me questions and do not offer variations. If something is unclear, make your best version.

After the picture, reply with only this line: SHOT bg7 done
```

### prop (`prop_bin_red`)

```
SHOT prop_bin_red. Make exactly ONE picture: a single image that fills the whole frame. Not a grid, not a contact sheet, not a board, not panels, not several options, not a before and after. No border.

WHAT: one object for a 2D game. It gets cut out of the picture later. The only thing in the picture is: one council wheelie bin, dark green body, red lid, lid closed.

CAMERA: dead flat from the side at standing eye height, as if seen from across the road. No tilt, no three quarter angle, no view from above.

FRAME: the whole object is inside the frame with a clear margin on every side. It fills about 80 percent of the frame. Nothing is cut off.

BACKGROUND: one flat solid colour, pure magenta #FF00FF, edge to edge. No gradient, no floor, no ground line, no shadow, no reflection under the object and no checkerboard pattern. The magenta does not tint the object and does not reflect in it.

LIGHT: night. Warm sodium orange light from the upper left, cold blue fill from the right. The object is wet from rain and a bit grimy, with real wear.

LOOK: a real photograph, not an illustration and not a 3D render. Pin sharp over the whole object. No blur, no film grain, no vignette.

NEVER: no second object, no people, no scenery. No logos, brand names, number plates, stickers or graffiti. No readable text.

SIZE: square, the largest size and the highest quality you can make. Use the image tool directly. Never use code to crop, resize, upscale, sharpen or join pictures.

Give the image tool this whole message, section by section. Do not shorten it, summarise it or leave a section out. Do not ask me questions and do not offer variations. If something is unclear, make your best version.

After the picture, reply with only this line: SHOT prop_bin_red done
```

### heat edit (`26_heat_65_two_passengers`)

```
SHOT 26_heat_65_two_passengers. Make exactly ONE picture: a single image that fills the whole frame. Not a grid, not a contact sheet, not a board, not panels, not several options, not a before and after. No border.

EDIT, do not redraw. Start from the most recent picture in this chat: the one just above this message.

CHANGE ONLY THIS: add a second passenger. The man does not change. The new passenger is a woman in her twenties with dark hair tied back, black over ear headphones, a black hooded puffer jacket and black pants, sitting on the blue bench against the right wall, just before the steel doors, her body angled toward the aisle. Her head is down and she is looking at the phone in her lap.

KEEP EXACTLY AS IT IS: the camera position, the framing, the picture size, the carriage and every panel, pole, seat, door, window, light and reflection. Nothing moves. Nothing is restyled. Nothing else is added.

KEEP CLEAR: nobody and nothing new in the left third of the picture. The big cream wall panel and the seat in the bottom left corner stay empty and untouched.

NEVER: no text, captions, meters or interface. No graffiti, tags or stickers. No extra people.

SIZE: the same 16:9 size as the picture you started from. Use the image tool directly. Never use code to crop, resize, upscale, sharpen or join pictures.

Give the image tool this whole message, section by section. Do not shorten it, summarise it or leave a section out. Do not ask me questions and do not offer variations. If something is unclear, make your best version.

After the picture, reply with only this line: SHOT 26_heat_65_two_passengers done
```

### close up (`14_tag_stainless_door`)

```
SHOT 14_tag_stainless_door. Make exactly ONE picture: a single image that fills the whole frame. Not a grid, not a contact sheet, not a board, not panels, not several options, not a before and after. No border.

WHAT: a first person view inside an old Melbourne Comeng suburban train: cream wall panels, scratched stainless steel sliding doors with rounded windows, yellow poles and hanging grips, blue patterned fabric seats, a dark speckled floor and fluorescent tubes. Night and rain outside the glass. I am standing at arm's length from both stainless steel door leaves, about to write on it with a marker.

CAMERA: first person. Eye level. Square on to the surface. The surface fills most of the frame.

MY HAND: my right hand comes in from the bottom right corner holding a fat black chisel tip marker with the cap off. The nib points at the surface and has not touched it yet. Dark jacket sleeve. The hand stays inside the bottom right quarter of the frame.

BLANK AREA: the middle and the left of the surface are blank, clean and evenly lit. No tags, no marker lines, no stickers and no heavy scratches. The game writes the tag there.

MUST BE IN THE PICTURE: the two rounded door windows and the centre seam. The lower half of both leaves is the blank area.

SAME CARRIAGE: it is the carriage in the photo attached at the start of this chat.

LOOK: a real photograph. Hard fluorescent light from above, warm orange lights and rain outside the glass. Pin sharp on the surface. No blur, no film grain, no vignette.

NEVER: no people except my hand. No text, no signs with readable words, no captions, meters or interface. No graffiti or tags anywhere.

SIZE: 16:9 landscape, the largest size and the highest quality you can make. Use the image tool directly. Never use code to crop, resize, upscale, sharpen or join pictures.

Give the image tool this whole message, section by section. Do not shorten it, summarise it or leave a section out. Do not ask me questions and do not offer variations. If something is unclear, make your best version.

After the picture, reply with only this line: SHOT 14_tag_stainless_door done
```

### carriage (`carriage_hitachi`)

```
SHOT carriage_hitachi. Make exactly ONE picture: a single image that fills the whole frame. Not a grid, not a contact sheet, not a board, not panels, not several options, not a before and after. No border.

WHAT: one Melbourne Hitachi train carriage for a 2D game. Older silver corrugated stainless body with deep fluting, small windows, blue doors. If you can look up photos of the real train, match it.

CAMERA: dead flat side elevation, square on to the side of the train. Both ends are the same height. No perspective at all. If a reference picture was attached at the start of this chat, match its camera, framing, rail height and light. Draw this train, not the one in the reference.

FRAME: exactly one carriage. Both ends are inside the frame with a small gap and the coupler showing at each edge. The carriage fills about 90 percent of the picture width. The rails are 75 percent of the way down.

DETAIL: the body panel between the roof line and the skirt is pin sharp. I can count the fluting lines and see the rivets and the door rubbers.

UNDER THE TRAIN: a clear dark gap between the bogies, down to the rails, big enough for a person to crawl into.

SCENE: stabled in a rail yard at night after rain. Wet ballast, overhead wires and one yard light behind. Deep blacks, sodium orange light against cold blue shadow.

NEVER: no people. No graffiti and no dirt streaks over the panels. No logos, no numbers, no readable text. No motion blur.

SIZE: 16:9 landscape, the largest size and the highest quality you can make. Use the image tool directly. Never use code to crop, resize, upscale, sharpen or join pictures.

Give the image tool this whole message, section by section. Do not shorten it, summarise it or leave a section out. Do not ask me questions and do not offer variations. If something is unclear, make your best version.

After the picture, reply with only this line: SHOT carriage_hitachi done
```

### zip (`ZIP`)

```
Make one zip file of every picture you made in this chat and give me the download link.

Rules:
- The original files exactly as you generated them. Do not resize, crop, upscale, sharpen, convert or recompress anything.
- No contact sheet, no board, no preview, no montage and no extra files.
- Name each file with its SHOT name, for example bg7.png.
- If you made a shot more than once, include only the last one.
- Under the link, list every file name with its pixel size.
```

## Rebuilding
`python3 tools/render_sheet.py OUT_DIR` writes `sheet.json` and this file. The page is `tools/render_sheet_page.html` and reads `sheet.json` from beside it.
