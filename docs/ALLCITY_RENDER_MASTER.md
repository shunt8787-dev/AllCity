# ALL CITY RENDER MASTER, ISSUE 3

## STEVE: HOW TO USE THIS

1. Open a new ChatGPT chat. Upload this file. If the table says to attach a picture, upload that too.
2. Type `BATCH 1` and wait for READY.
3. Type `NEXT` for each picture.
4. Type `ZIP` when the batch is finished. Send the zip to Claude.

One chat per batch. Upload this file again in each new chat. If a picture is wrong, type `REDO` and say what is wrong. The test batch passed, so run the rest in order and send each zip as it finishes.

Issue 3 changes one thing: ChatGPT is told never to draw a picture for the `BATCH` command. That is what cost `cb6` in batch 1. No shot has changed since issue 2.

To redo one shot: new chat, upload this file and the batch's picture, type `BATCH 1` (or whichever batch it is in), then type the shot name, for example `cb6`.

| batch | what | pictures | attach |
|---|---|---|---|
| 1 | Rooftops, stand ins | 3 | `ALLCITY_REF_B_rooftop` (helps) |
| 2 | Freeway walls, stand ins (1 of 2) | 5 | `ALLCITY_REF_C_lineside` (helps) |
| 3 | Freeway walls, stand ins (2 of 2) | 4 | `ALLCITY_REF_C_lineside` (helps) |
| 4 | Bins and street junk | 6 | nothing |
| 5 | Parked cars and street furniture | 6 | nothing |
| 6 | Stacks and rail gear | 6 | nothing |
| 7 | Roof gear, road gear and the divvy van | 5 | nothing |
| 8 | Heat frames, one chat, in this order | 10 | `ALLCITY_REF_E_empty_carriage` (needed) |
| 9 | Streets, night redo (1 of 2) | 6 | `ALLCITY_REF_A_street` (helps) |
| 10 | Streets, night redo (2 of 2) | 6 | `ALLCITY_REF_A_street` (helps) |
| 11 | Rooftops, night redo (1 of 2) | 6 | `ALLCITY_REF_B_rooftop` (helps) |
| 12 | Rooftops, night redo (2 of 2) | 5 | `ALLCITY_REF_B_rooftop` (helps) |
| 13 | Lineside walls, night redo | 4 | `ALLCITY_REF_C_lineside` (helps) |
| 14 | Freeway walls, night redo | 5 | `ALLCITY_REF_C_lineside` (helps) |
| 15 | Tag close ups (1 of 2) | 5 | `ALLCITY_REF_E_empty_carriage` (helps) |
| 16 | Tag close ups (2 of 2) | 5 | `ALLCITY_REF_E_empty_carriage` (helps) |
| 17 | Leaning out: doorway and tagging | 4 | nothing |
| 18 | Leaning out: the stanchion, one chat, in this order | 5 | nothing |
| 19 | Ride cards | 4 | `ALLCITY_REF_E_empty_carriage` (needed) |
| 20 | Six fleets, side on | 6 | `ALLCITY_REF_D_carriage` (helps) |
| 21 | Story stills (1 of 2) | 4 | nothing |
| 22 | Story stills (2 of 2) | 3 | nothing |
| 23 | Streets, upgrade (1 of 2) | 5 | `ALLCITY_REF_A_street` (helps) |
| 24 | Streets, upgrade (2 of 2) | 5 | `ALLCITY_REF_A_street` (helps) |
| 25 | Rooftops, upgrade | 3 | `ALLCITY_REF_B_rooftop` (helps) |
| 26 | Lineside walls, upgrade (1 of 2) | 5 | `ALLCITY_REF_C_lineside` (helps) |
| 27 | Lineside walls, upgrade (2 of 2) | 5 | `ALLCITY_REF_C_lineside` (helps) |
| 28 | Freeway walls, upgrade | 2 | `ALLCITY_REF_C_lineside` (helps) |
| 29 | Dumpsters and rubbish | 3 | nothing |
| 30 | Police officer, one chat, in this order | 6 | nothing |

---

## PART 1. CHATGPT: READ ALL OF THIS BEFORE YOU ANSWER

You are making art for ALL CITY, a 2D game set in Melbourne at night. Steve is on a phone and types short commands. You do the rest from this file.

### Commands

- `BATCH n`. This command never makes a picture. No title card, no preview, no sample. Read the templates that batch names in PART 2 and read the batch in PART 3. Reply in words with only: `READY. Batch n, N pictures. Type NEXT.` If the batch says a reference picture is needed and none is attached, reply with only: `Attach the picture named in the batch and type BATCH n again.`
- `NEXT`. Make the next picture in the batch that you have not made yet. One picture. Reply with only the done line the message ends with. After the last picture in the batch add: `Batch finished. Type ZIP.`
- A shot name, for example `bg7`. Make that shot.
- `REDO` and what is wrong. Make the last shot again and fix only that fault. An edit starts again from the same picture it started from before.
- `ZIP`. Follow PART 5.

### Rules that never bend

1. One picture per command. Never a grid, a contact sheet, a board, panels or several options in one picture.
2. Use the image tool directly. Never use code to crop, resize, upscale, sharpen or join pictures.
3. Build the message the way this file says and give the image tool the whole message. Never shorten it, summarise it or leave a section out.
4. Never ask Steve a question. Never offer variations. If something is unclear, make your best version.
5. In an edit the camera never moves and the carriage never changes.
6. Full night in every picture. Never daylight and never dusk.
7. Keep each reply to the one line the command asks for.

### Reference pictures

Steve may attach one picture with this file.
- `ALLCITY_REF_A_street`, `ALLCITY_REF_B_rooftop` or `ALLCITY_REF_C_lineside`: a finished backdrop from the game. Use it for five things only: the dead flat front on camera, where the ground line sits, the sharpness, the night lighting and the finish. Never copy its buildings or its skyline. Every shot is a different place.
- `ALLCITY_REF_D_carriage`: a finished train carriage from the game. Use it for the camera, the framing, the rail height, the lighting and the finish only. Every shot is a different train.
- `ALLCITY_REF_E_empty_carriage`: the inside of an empty train carriage. This file calls it THE EMPTY CARRIAGE. It is the picture the train edits start from and the carriage every inside shot happens in. Match its materials and colours exactly.

### How to build the message for a shot

1. Find the shot in its batch in PART 3. It names a template.
2. Copy that template from PART 2, all of it.
3. Replace every [SLOT] with what the shot gives for it. The notes under each template say how.
4. A shot marked FULL MESSAGE has no template. Its message is written out whole in the batch. Use it exactly as it is.
5. Give the finished message to the image tool.

---

## PART 2. TEMPLATES

Notes for the four backdrop templates:
- [SHOT] is the shot name. [PLACE] and [SKYLINE] come from the shot.
- [SCENE] comes from the shot. If the shot says `SCENE: none`, delete the words `Here: [SCENE].`
- [SIGN LINE], in the FREEWAY template only. If the shot has a sign, write: `One green freeway direction sign reading "the sign text" in white letters.` If its sign is none, write: `No road signs.`
- [TEXT RULE]. If the shot has a sign, write: `The only readable text in the picture is the sign "the sign text".` If its sign is none, write: `No readable text anywhere.`
- [HIDE LEFT] and [HIDE RIGHT]. The shot gives a letter for each. The letters are listed under each template.

### TEMPLATE STREET

```text
SHOT [SHOT]. Make exactly ONE picture: a single image that fills the whole frame. Not a grid, not a contact sheet, not a board, not panels, not several options, not a before and after. No border.

WHAT: a backdrop for a 2D side scrolling game. The place is [PLACE], Melbourne, Australia. Full night, straight after heavy rain.

CAMERA: dead flat and front on, like an architect's elevation drawing. The camera is square to the buildings. Every horizontal line is perfectly level. No vanishing point. No road, street or track running away from the camera. No three quarter angle. If a reference picture was attached at the start of this chat, match its camera and finish only. Never copy its buildings.

LAYOUT, top to bottom:
1. Top third: storm cloud and the skyline.
2. Middle: the shopfronts and walls.
3. The ground line is dead level across the full width, 80 percent of the way down the picture. It is where the buildings meets the footpath.
4. Below the ground line: the footpath, then wet road.

SCENE: A strip of closed suburban shops at night: shutters down, verandahs or awnings above, one or two street lights. One shop window may be lit. Here: [SCENE].

SKYLINE: [SKYLINE]. This sits behind the top of the buildings, in the top third, lit the way it is at night. It never overlaps the buildings. Behind the top of the buildings there are three layers of depth: near roofs, trees and wires, then dark shapes in the middle distance, then the landmark against the lit cloud.

BLANK WALL: at least 45 percent of the width is blank paintable surface at ground level: bare brick, plain rendered wall or closed roller shutters. Clean and lit from above. No signs, windows, pipes, bins, lights or plants in front of it. The game paints its own graffiti there.

HIDING PLACES: exactly two, at ground level, reached by walking along the footpath. In the left half: [HIDE LEFT]. In the right half: [HIDE RIGHT]. Neither is within 8 percent of the left or right edge. Neither sits in the middle of a blank wall.

SCALE: a standard door is 15 percent of the picture height. Everything keeps that scale.

EDGES: the far left and far right 5 percent are plain continuing wall and sky with nothing cut in half, because the game repeats this picture side by side.

LOOK: a frame from a big budget crime film shot on location at 2 am, straight after heavy rain. It is a real photograph. Not a painting, not an illustration, not a 3D render. Striking and moody, never a plain record shot. Deep clean blacks. Warm sodium orange pools of light against cold blue and teal shadow. One small accent of coloured light from a source outside the frame (a red rail signal, a green traffic light or a pink neon) bleeding across the wet ground. Low storm cloud lit from below by the city glow. The wet ground is black glass with long sharp reflections. Thin mist only in the far distance behind the buildings, so the skyline glows in layers. Real age on every surface: chipped brick, water stains, rust runs, patched render. Pin sharp from the ground to the roofline. No blur, no depth of field, no film grain, no vignette, no lens flare.

PLACE CHECK: it must look like that real part of Melbourne. Red brick, rendered concrete, bluestone, corrugated iron, roller shutters, cast iron verandahs, tram and train overhead wires, paling fences, gum trees, plane trees. Left hand traffic. Nothing American: no yellow cabs, no fire escapes, no brownstones, no US road signs, no fire hydrants.

NEVER: no people, no animals, no vehicles. No graffiti, tags, stickers or posters. No shop names, brand names, captions, watermarks or signatures. [TEXT RULE]

SIZE: 16:9 landscape, the largest size and the highest quality you can make. Use the image tool directly. Never use code to crop, resize, upscale, sharpen or join pictures.

Give the image tool this whole message, section by section. Do not shorten it, summarise it or leave a section out. Do not ask me questions and do not offer variations. If something is unclear, make your best version.

After the picture, reply with only this line: SHOT [SHOT] done
```

- Hiding place A: a recessed shop doorway set back into the wall, at least one door wide and nearly black inside
- Hiding place B: the mouth of a laneway between two buildings, two doors wide and the full height of the wall. It is a black opening and nothing inside it can be seen
- Hiding place C: a loading dock recess with its roller shutter half up, nearly black inside

### TEMPLATE ROOFTOP

```text
SHOT [SHOT]. Make exactly ONE picture: a single image that fills the whole frame. Not a grid, not a contact sheet, not a board, not panels, not several options, not a before and after. No border.

WHAT: a backdrop for a 2D side scrolling game. The place is [PLACE], Melbourne, Australia. Full night, straight after heavy rain.

CAMERA: dead flat and front on, like an architect's elevation drawing. The camera is square to the wall. Every horizontal line is perfectly level. No vanishing point. No road, street or track running away from the camera. No three quarter angle. If a reference picture was attached at the start of this chat, match its camera and finish only. Never copy its buildings.

LAYOUT, top to bottom:
1. Top third: storm cloud and the skyline.
2. Middle: one large blank plant room wall, with a low parapet beside and behind it.
3. The ground line is dead level across the full width, 80 percent of the way down the picture. It is where the wall meets the roof deck.
4. Below the ground line: wet roof deck.

SCENE: A flat roof deck with one large blank plant room or lift motor room wall. A low parapet, then the skyline. Here: [SCENE].

SKYLINE: [SKYLINE]. This sits behind the top of the wall, in the top third, lit the way it is at night. It never overlaps the wall. Behind the top of the wall there are three layers of depth: near roofs, trees and wires, then dark shapes in the middle distance, then the landmark against the lit cloud.

BLANK WALL: at least 45 percent of the width is blank paintable surface at ground level: plain rendered or painted wall. Clean and lit from above. No signs, windows, pipes, bins, lights or plants in front of it. The game paints its own graffiti there.

HIDING PLACES: exactly two, at ground level, reached by walking along the roof deck. In the left half: [HIDE LEFT]. In the right half: [HIDE RIGHT]. Neither is within 8 percent of the left or right edge. Neither sits in the middle of a blank wall.

SCALE: a standard door is 15 percent of the picture height. Everything keeps that scale.

EDGES: the far left and far right 5 percent are plain continuing wall and sky with nothing cut in half, because the game repeats this picture side by side.

LOOK: a frame from a big budget crime film shot on location at 2 am, straight after heavy rain. It is a real photograph. Not a painting, not an illustration, not a 3D render. Striking and moody, never a plain record shot. Deep clean blacks. Warm sodium orange pools of light against cold blue and teal shadow. One small accent of coloured light from a source outside the frame (a red rail signal, a green traffic light or a pink neon) bleeding across the wet ground. Low storm cloud lit from below by the city glow. The wet ground is black glass with long sharp reflections. Thin mist only in the far distance behind the buildings, so the skyline glows in layers. Real age on every surface: chipped brick, water stains, rust runs, patched render. Pin sharp from the ground to the roofline. No blur, no depth of field, no film grain, no vignette, no lens flare.

PLACE CHECK: it must look like that real part of Melbourne. Red brick, rendered concrete, bluestone, corrugated iron, roller shutters, cast iron verandahs, tram and train overhead wires, paling fences, gum trees, plane trees. Left hand traffic. Nothing American: no yellow cabs, no fire escapes, no brownstones, no US road signs, no fire hydrants.

NEVER: no people, no animals, no vehicles. No graffiti, tags, stickers or posters. No shop names, brand names, captions, watermarks or signatures. [TEXT RULE]

SIZE: 16:9 landscape, the largest size and the highest quality you can make. Use the image tool directly. Never use code to crop, resize, upscale, sharpen or join pictures.

Give the image tool this whole message, section by section. Do not shorten it, summarise it or leave a section out. Do not ask me questions and do not offer variations. If something is unclear, make your best version.

After the picture, reply with only this line: SHOT [SHOT] done
```

- Hiding place A: an open stairwell doorway, one door wide and nearly black inside
- Hiding place B: a narrow gap between the plant room and a second smaller structure, nearly black inside
- Hiding place C: a row of large air conditioning units standing on the deck beside the wall, tall enough to crouch behind

### TEMPLATE LINESIDE

```text
SHOT [SHOT]. Make exactly ONE picture: a single image that fills the whole frame. Not a grid, not a contact sheet, not a board, not panels, not several options, not a before and after. No border.

WHAT: a backdrop for a 2D side scrolling game. The place is [PLACE], Melbourne, Australia. Full night, straight after heavy rain.

CAMERA: dead flat and front on, like an architect's elevation drawing. The camera is square to the wall. Every horizontal line is perfectly level. No vanishing point. No road, street or track running away from the camera. No three quarter angle. If a reference picture was attached at the start of this chat, match its camera and finish only. Never copy its buildings.

LAYOUT, top to bottom:
1. Top third: storm cloud and the skyline.
2. Middle: one long retaining wall.
3. The ground line is dead level across the full width, 80 percent of the way down the picture. It is where the wall meets the walking strip.
4. Below the ground line: a narrow walking strip, then rails and wet ballast.

SCENE: A long retaining wall beside the railway, with a fence or handrail along its top, overhead wires and one stanchion. Here: [SCENE].

SKYLINE: [SKYLINE]. This sits behind the top of the wall, in the top third, lit the way it is at night. It never overlaps the wall. Behind the top of the wall there are three layers of depth: near roofs, trees and wires, then dark shapes in the middle distance, then the landmark against the lit cloud.

BLANK WALL: at least 45 percent of the width is blank paintable surface at ground level: bare concrete, brick or bluestone. Clean and lit from above. No signs, windows, pipes, bins, lights or plants in front of it. The game paints its own graffiti there.

HIDING PLACES: exactly two, at ground level, reached by walking along the walking strip. In the left half: [HIDE LEFT]. In the right half: [HIDE RIGHT]. Neither is within 8 percent of the left or right edge. Neither sits in the middle of a blank wall.

SCALE: a standard door is 15 percent of the picture height. Everything keeps that scale.

EDGES: the far left and far right 5 percent are plain continuing wall and sky with nothing cut in half, because the game repeats this picture side by side.

LOOK: a frame from a big budget crime film shot on location at 2 am, straight after heavy rain. It is a real photograph. Not a painting, not an illustration, not a 3D render. Striking and moody, never a plain record shot. Deep clean blacks. Warm sodium orange pools of light against cold blue and teal shadow. One small accent of coloured light from a source outside the frame (a red rail signal, a green traffic light or a pink neon) bleeding across the wet ground. Low storm cloud lit from below by the city glow. The wet ground is black glass with long sharp reflections. Thin mist only in the far distance behind the buildings, so the skyline glows in layers. Real age on every surface: chipped brick, water stains, rust runs, patched render. Pin sharp from the ground to the roofline. No blur, no depth of field, no film grain, no vignette, no lens flare.

PLACE CHECK: it must look like that real part of Melbourne. Red brick, rendered concrete, bluestone, corrugated iron, roller shutters, cast iron verandahs, tram and train overhead wires, paling fences, gum trees, plane trees. Left hand traffic. Nothing American: no yellow cabs, no fire escapes, no brownstones, no US road signs, no fire hydrants.

NEVER: no people, no animals, no vehicles. No graffiti, tags, stickers or posters. No shop names, brand names, captions, watermarks or signatures. [TEXT RULE]

SIZE: 16:9 landscape, the largest size and the highest quality you can make. Use the image tool directly. Never use code to crop, resize, upscale, sharpen or join pictures.

Give the image tool this whole message, section by section. Do not shorten it, summarise it or leave a section out. Do not ask me questions and do not offer variations. If something is unclear, make your best version.

After the picture, reply with only this line: SHOT [SHOT] done
```

- Hiding place A: an arched drainage culvert at ground level, big enough to crouch in and nearly black inside
- Hiding place B: a recessed steel door set deep into the wall, in heavy shadow
- Hiding place C: a wide buttress standing out from the wall with a deep black gap behind it

### TEMPLATE FREEWAY

```text
SHOT [SHOT]. Make exactly ONE picture: a single image that fills the whole frame. Not a grid, not a contact sheet, not a board, not panels, not several options, not a before and after. No border.

WHAT: a backdrop for a 2D side scrolling game. The place is [PLACE], Melbourne, Australia. Full night, straight after heavy rain.

CAMERA: dead flat and front on, like an architect's elevation drawing. The camera is square to the wall. Every horizontal line is perfectly level. No vanishing point. No road, street or track running away from the camera. No three quarter angle. If a reference picture was attached at the start of this chat, match its camera and finish only. Never copy its buildings.

LAYOUT, top to bottom:
1. Top third: storm cloud and the skyline.
2. Middle: the concrete wall or abutment.
3. The ground line is dead level across the full width, 80 percent of the way down the picture. It is where the wall meets the service strip.
4. Below the ground line: a gravel service strip, then the wet edge of the road.

SCENE: A concrete abutment or sound wall beside or under a freeway overpass. No vehicles. Here: [SCENE]. [SIGN LINE]

SKYLINE: [SKYLINE]. This sits behind the top of the wall, in the top third, lit the way it is at night. It never overlaps the wall. Behind the top of the wall there are three layers of depth: near roofs, trees and wires, then dark shapes in the middle distance, then the landmark against the lit cloud.

BLANK WALL: at least 45 percent of the width is blank paintable surface at ground level: plain concrete. Clean and lit from above. No signs, windows, pipes, bins, lights or plants in front of it. The game paints its own graffiti there.

HIDING PLACES: exactly two, at ground level, reached by walking along the service strip. In the left half: [HIDE LEFT]. In the right half: [HIDE RIGHT]. Neither is within 8 percent of the left or right edge. Neither sits in the middle of a blank wall.

SCALE: a standard door is 15 percent of the picture height. Everything keeps that scale.

EDGES: the far left and far right 5 percent are plain continuing wall and sky with nothing cut in half, because the game repeats this picture side by side.

LOOK: a frame from a big budget crime film shot on location at 2 am, straight after heavy rain. It is a real photograph. Not a painting, not an illustration, not a 3D render. Striking and moody, never a plain record shot. Deep clean blacks. Warm sodium orange pools of light against cold blue and teal shadow. One small accent of coloured light from a source outside the frame (a red rail signal, a green traffic light or a pink neon) bleeding across the wet ground. Low storm cloud lit from below by the city glow. The wet ground is black glass with long sharp reflections. Thin mist only in the far distance behind the buildings, so the skyline glows in layers. Real age on every surface: chipped brick, water stains, rust runs, patched render. Pin sharp from the ground to the roofline. No blur, no depth of field, no film grain, no vignette, no lens flare.

PLACE CHECK: it must look like that real part of Melbourne. Red brick, rendered concrete, bluestone, corrugated iron, roller shutters, cast iron verandahs, tram and train overhead wires, paling fences, gum trees, plane trees. Left hand traffic. Nothing American: no yellow cabs, no fire escapes, no brownstones, no US road signs, no fire hydrants.

NEVER: no people, no animals, no vehicles. No graffiti, tags, stickers or posters. No shop names, brand names, captions, watermarks or signatures. [TEXT RULE]

SIZE: 16:9 landscape, the largest size and the highest quality you can make. Use the image tool directly. Never use code to crop, resize, upscale, sharpen or join pictures.

Give the image tool this whole message, section by section. Do not shorten it, summarise it or leave a section out. Do not ask me questions and do not offer variations. If something is unclear, make your best version.

After the picture, reply with only this line: SHOT [SHOT] done
```

- Hiding place A: the dark gap between two bridge piers, nearly black inside
- Hiding place B: an emergency phone bay recessed into the wall, in heavy shadow
- Hiding place C: a large round drainage pipe outlet at ground level, big enough to crouch in and nearly black inside

### TEMPLATE PROP

```text
SHOT [SHOT]. Make exactly ONE picture: a single image that fills the whole frame. Not a grid, not a contact sheet, not a board, not panels, not several options, not a before and after. No border.

WHAT: one object for a 2D game. It gets cut out of the picture later. The only thing in the picture is: [OBJECT].

CAMERA: dead flat from the side at standing eye height, as if seen from across the road. No tilt, no three quarter angle, no view from above.

FRAME: the whole object is inside the frame with a clear margin on every side. It fills about 80 percent of the frame. Nothing is cut off.

BACKGROUND: one flat solid colour, pure magenta #FF00FF, edge to edge. No gradient, no floor, no ground line, no shadow, no reflection under the object and no checkerboard pattern. The magenta does not tint the object and does not reflect in it.

LIGHT: night. Warm sodium orange light from the upper left, cold blue fill from the right. The object is wet from rain and a bit grimy, with real wear.

LOOK: a real photograph, not an illustration and not a 3D render. Pin sharp over the whole object. No blur, no film grain, no vignette.

NEVER: no second object, no people, no scenery. No logos, brand names, number plates, stickers or graffiti. No readable text.

SIZE: square, the largest size and the highest quality you can make. Use the image tool directly. Never use code to crop, resize, upscale, sharpen or join pictures.

Give the image tool this whole message, section by section. Do not shorten it, summarise it or leave a section out. Do not ask me questions and do not offer variations. If something is unclear, make your best version.

After the picture, reply with only this line: SHOT [SHOT] done
```

- [OBJECT] comes from the shot.
- For `prop_divvy_van` only, end the NEVER section with: `No readable text except the word POLICE on the side.`

### TEMPLATE TRAIN EDIT

```text
SHOT [SHOT]. Make exactly ONE picture: a single image that fills the whole frame. Not a grid, not a contact sheet, not a board, not panels, not several options, not a before and after. No border.

[START FROM]

CHANGE ONLY THIS: [CHANGE]

KEEP EXACTLY AS IT IS: the camera position, the framing, the picture size, the carriage and every panel, pole, seat, door, window, light and reflection. Nothing moves. Nothing is restyled. Nothing else is added.

KEEP CLEAR: nobody and nothing new in the left third of the picture. The big cream wall panel and the seat in the bottom left corner stay empty and untouched.

NEVER: no text, captions, meters or interface. No graffiti, tags or stickers. No extra people.

SIZE: the same 16:9 size as the picture you started from. Use the image tool directly. Never use code to crop, resize, upscale, sharpen or join pictures.

Give the image tool this whole message, section by section. Do not shorten it, summarise it or leave a section out. Do not ask me questions and do not offer variations. If something is unclear, make your best version.

After the picture, reply with only this line: SHOT [SHOT] done
```

- [START FROM]. If the shot says EMPTY, write: `EDIT, do not redraw. Start from THE EMPTY CARRIAGE: the first photo attached in this chat.`
- If the shot says LAST, write: `EDIT, do not redraw. Start from the most recent picture in this chat: the one just above this message.`
- [CHANGE] comes from the shot.
- If the shot says `KEEP: DOORS`, replace the whole KEEP EXACTLY AS IT IS section with: `KEEP EXACTLY AS IT IS: the camera position, the framing, the picture size, the carriage and every panel, pole, seat, window, light and reflection. Only the doors on the right and what is said above may change.`

### TEMPLATE CLOSE UP

```text
SHOT [SHOT]. Make exactly ONE picture: a single image that fills the whole frame. Not a grid, not a contact sheet, not a board, not panels, not several options, not a before and after. No border.

WHAT: a first person view inside an old Melbourne Comeng suburban train: cream wall panels, scratched stainless steel sliding doors with rounded windows, yellow poles and hanging grips, blue patterned fabric seats, a dark speckled floor and fluorescent tubes. Night and rain outside the glass. I am standing at arm's length from [SURFACE], about to write on it with a marker.

CAMERA: first person. [CAMERA] Square on to the surface. The surface fills most of the frame.

MY HAND: my right hand comes in from the bottom right corner holding a fat black chisel tip marker with the cap off. The nib points at the surface and has not touched it yet. Dark jacket sleeve. The hand stays inside the bottom right quarter of the frame.

BLANK AREA: the middle and the left of the surface are blank, clean and evenly lit. No tags, no marker lines, no stickers and no heavy scratches. The game writes the tag there.

MUST BE IN THE PICTURE: [MUST].

SAME CARRIAGE: it is the carriage in the photo attached at the start of this chat.

LOOK: a real photograph. Hard fluorescent light from above, warm orange lights and rain outside the glass. Pin sharp on the surface. No blur, no film grain, no vignette.

NEVER: no people except my hand. No text, no signs with readable words, no captions, meters or interface. No graffiti or tags anywhere.

SIZE: 16:9 landscape, the largest size and the highest quality you can make. Use the image tool directly. Never use code to crop, resize, upscale, sharpen or join pictures.

Give the image tool this whole message, section by section. Do not shorten it, summarise it or leave a section out. Do not ask me questions and do not offer variations. If something is unclear, make your best version.

After the picture, reply with only this line: SHOT [SHOT] done
```

- [SURFACE], [CAMERA] and [MUST] come from the shot.

### TEMPLATE LEAN OUT

```text
SHOT [SHOT]. Make exactly ONE picture: a single image that fills the whole frame. Not a grid, not a contact sheet, not a board, not panels, not several options, not a before and after. No border.

[SHOT LINES]

THE TRAIN OUTSIDE: an old Melbourne Comeng suburban train. Fluted stainless steel lower side, a dark blue band along the window line and lit windows. No logos, no numbers, no text.

LOOK: a real photograph at night after rain. Sodium orange lights in the distance, deep blacks, wet steel. Speed blur on the ground and on anything close to the track is right for this shot. The side of the train stays sharp. No film grain, no vignette.

NEVER: no people in view except my own arm. No graffiti or tags anywhere. No text, signs with readable words, captions, meters or interface.

SIZE: 16:9 landscape, the largest size and the highest quality you can make. Use the image tool directly. Never use code to crop, resize, upscale, sharpen or join pictures.

Give the image tool this whole message, section by section. Do not shorten it, summarise it or leave a section out. Do not ask me questions and do not offer variations. If something is unclear, make your best version.

After the picture, reply with only this line: SHOT [SHOT] done
```

- [SHOT LINES] are the WHAT, FRAME and other sections the shot gives. Put each one in as its own section.

### TEMPLATE STANCHION EDIT

```text
SHOT [SHOT]. Make exactly ONE picture: a single image that fills the whole frame. Not a grid, not a contact sheet, not a board, not panels, not several options, not a before and after. No border.

EDIT, do not redraw. Start from the most recent picture in this chat: the one just above this message.

CHANGE ONLY THIS: the same view a moment later. The train has moved forward, so [CHANGE]

KEEP EXACTLY AS IT IS: the camera position, the framing, the picture size, the side of the train and the track. Only the stanchion and the cabinets get closer.

NEVER: no people in view except my own arm. No graffiti or tags anywhere. No text, signs with readable words, captions, meters or interface.

SIZE: the same 16:9 size as the picture you started from. Use the image tool directly. Never use code to crop, resize, upscale, sharpen or join pictures.

Give the image tool this whole message, section by section. Do not shorten it, summarise it or leave a section out. Do not ask me questions and do not offer variations. If something is unclear, make your best version.

After the picture, reply with only this line: SHOT [SHOT] done
```

- [CHANGE] comes from the shot.

### TEMPLATE CARRIAGE

```text
SHOT [SHOT]. Make exactly ONE picture: a single image that fills the whole frame. Not a grid, not a contact sheet, not a board, not panels, not several options, not a before and after. No border.

WHAT: one Melbourne [FLEET] train carriage for a 2D game. [DETAIL]. If you can look up photos of the real train, match it.

CAMERA: dead flat side elevation, square on to the side of the train. Both ends are the same height. No perspective at all. If a reference picture was attached at the start of this chat, match its camera, framing, rail height and light. Draw this train, not the one in the reference.

FRAME: exactly one carriage. Both ends are inside the frame with a small gap and the coupler showing at each edge. The carriage fills about 90 percent of the picture width. The rails are 75 percent of the way down.

DETAIL: the body panel between the roof line and the skirt is pin sharp. I can count the fluting lines and see the rivets and the door rubbers.

UNDER THE TRAIN: a clear dark gap between the bogies, down to the rails, big enough for a person to crawl into.

SCENE: stabled in a rail yard at night after rain. Wet ballast, overhead wires and one yard light behind. Deep blacks, sodium orange light against cold blue shadow.

NEVER: no people. No graffiti and no dirt streaks over the panels. No logos, no numbers, no readable text. No motion blur.

SIZE: 16:9 landscape, the largest size and the highest quality you can make. Use the image tool directly. Never use code to crop, resize, upscale, sharpen or join pictures.

Give the image tool this whole message, section by section. Do not shorten it, summarise it or leave a section out. Do not ask me questions and do not offer variations. If something is unclear, make your best version.

After the picture, reply with only this line: SHOT [SHOT] done
```

- [FLEET] and [DETAIL] come from the shot.

### TEMPLATE STORY STILL

```text
SHOT [SHOT]. Make exactly ONE picture: a single image that fills the whole frame. Not a grid, not a contact sheet, not a board, not panels, not several options, not a before and after. No border.

WHAT: a story still for a game set in Melbourne at night.

SCENE: [SCENE]

PEOPLE: any person is seen from behind, in silhouette or cropped at the shoulders. Never a face in focus.

LOOK: a frame from a big budget crime film shot on location in Melbourne at 2 am. It is a real photograph. Not a painting, not an illustration, not a 3D render. Striking and moody. Deep clean blacks. Warm sodium orange light against cold blue and teal shadow. Outdoors the ground is wet with long reflections and the cloud is low and lit from below by the city. Real age on every surface. Sharp where the eye lands. No film grain, no vignette, no lens flare.

NEVER: no captions, watermarks or signatures. No brand names or logos. No number plates. No readable text unless the scene asks for it.

SIZE: 16:9 landscape, the largest size and the highest quality you can make. Use the image tool directly. Never use code to crop, resize, upscale, sharpen or join pictures.

Give the image tool this whole message, section by section. Do not shorten it, summarise it or leave a section out. Do not ask me questions and do not offer variations. If something is unclear, make your best version.

After the picture, reply with only this line: SHOT [SHOT] done
```

- [SCENE] comes from the shot.

### TEMPLATE CHARACTER POSE

```text
SHOT [SHOT]. Make exactly ONE picture: a single image that fills the whole frame. Not a grid, not a contact sheet, not a board, not panels, not several options, not a before and after. No border.

EDIT, do not redraw. Start from the picture you made for SHOT [BASE]. If you made it more than once, start from the last one.

CHANGE ONLY THE POSE: [CHANGE]

KEEP EXACTLY AS IT IS: the same man, the same face and build, the same uniform, vest, cap and torch. The same camera. He is the same size in the frame. The soles of his boots stay on the same level line. The same flat magenta background. The same light.

NEVER: no second person, no scenery, no ground, no shadow under him. No readable text except the word POLICE on the vest.

SIZE: the same square size as the picture you started from. Use the image tool directly. Never use code to crop, resize, upscale, sharpen or join pictures.

Give the image tool this whole message, section by section. Do not shorten it, summarise it or leave a section out. Do not ask me questions and do not offer variations. If something is unclear, make your best version.

After the picture, reply with only this line: SHOT [SHOT] done
```

- [BASE] and [CHANGE] come from the shot.

---

## PART 3. THE BATCHES

### BATCH 1. Rooftops, stand ins. 3 pictures.

Reference picture: `ALLCITY_REF_B_rooftop`. It helps. Carry on without it if it is not attached.

**1. cb6** (template ROOFTOP)

- PLACE: Dandenong Rooftops
- SCENE: flat roof with one large rendered plant room wall
- SKYLINE: The old Dandenong Town Hall clock tower, the long sheds of Dandenong Market and the Dandenong Ranges far behind
- SIGN: none
- HIDE LEFT: A
- HIDE RIGHT: B

**2. cl2** (template ROOFTOP)

- PLACE: CBD Rooftops, Melbourne
- SCENE: the lift motor room wall on top of an old city office block, a riveted water tank beside it
- SKYLINE: The Eureka Tower, the Rialto, the lit Arts Centre spire and the dome of Flinders Street Station low down
- SIGN: none
- HIDE LEFT: B
- HIDE RIGHT: C

**3. cl4** (template ROOFTOP)

- PLACE: Collingwood Rooftops
- SCENE: a red brick factory parapet wall beside a sawtooth roof
- SKYLINE: The brick Yorkshire Brewery tower, factory chimneys, the housing commission towers and the city skyline close behind
- SIGN: none
- HIDE LEFT: C
- HIDE RIGHT: A

### BATCH 2. Freeway walls, stand ins (1 of 2). 5 pictures.

Reference picture: `ALLCITY_REF_C_lineside`. It helps. Carry on without it if it is not attached.

**1. bg7** (template FREEWAY)

- PLACE: EastLink at Boronia Rd, Wantirna
- SCENE: ribbed precast concrete sound wall with a band of coloured translucent panels along the top, one group of overpass piers, grassed verge
- SKYLINE: The Dandenong Ranges as a dark ridge with the red lights of the Mount Dandenong TV towers on top
- SIGN: Boronia Rd
- HIDE LEFT: A
- HIDE RIGHT: B

**2. ly5** (template FREEWAY)

- PLACE: EastLink at Maroondah Hwy, Ringwood
- SCENE: concrete overpass abutment and retaining wall under the bridge deck
- SKYLINE: The Dandenong Ranges ridge and the glow of Eastland in Ringwood
- SIGN: Maroondah Hwy
- HIDE LEFT: B
- HIDE RIGHT: C

**3. cb5** (template FREEWAY)

- PLACE: South Gippsland Hwy, Dandenong South
- SCENE: concrete abutment wall under a steel rail bridge that crosses the highway
- SKYLINE: High voltage pylons across flat country and the lights of factories
- SIGN: South Gippsland Hwy
- HIDE LEFT: C
- HIDE RIGHT: A

**4. fk5** (template FREEWAY)

- PLACE: Frankston Fwy at Seaford Rd
- SCENE: concrete overpass abutment with tea tree scrub at each end
- SKYLINE: Low coastal suburb roofs and a strip of the bay
- SIGN: Seaford Rd
- HIDE LEFT: B
- HIDE RIGHT: A

**5. hb5** (template FREEWAY)

- PLACE: Greensborough Hwy at Grimshaw St
- SCENE: a road cutting with a concrete retaining wall under an overpass, gum trees along the top
- SKYLINE: The lights of hilly northern suburbs
- SIGN: Grimshaw St
- HIDE LEFT: C
- HIDE RIGHT: B

### BATCH 3. Freeway walls, stand ins (2 of 2). 4 pictures.

Reference picture: `ALLCITY_REF_C_lineside`. It helps. Carry on without it if it is not attached.

**1. sb5** (template FREEWAY)

- PLACE: Calder Fwy at Calder Park Dr
- SCENE: concrete overpass abutment on the flat western plains, dry grass
- SKYLINE: The light towers and grandstand of Calder Park Raceway with pylons beyond
- SIGN: Calder Park Dr
- HIDE LEFT: A
- HIDE RIGHT: C

**2. up5** (template FREEWAY)

- PLACE: M80 Ring Rd at Sydney Rd
- SCENE: patterned precast concrete sound wall beside an overpass
- SKYLINE: Factory sheds, a water tower and pylons
- SIGN: Sydney Rd
- HIDE LEFT: A
- HIDE RIGHT: B

**3. wm4** (template FREEWAY)

- PLACE: West Gate Fwy at Millers Rd, Altona North
- SCENE: concrete overpass abutment in the industrial west
- SKYLINE: The West Gate Bridge lit up, the Altona refinery tanks and the very tall Newport power station chimney
- SIGN: Millers Rd
- HIDE LEFT: B
- HIDE RIGHT: C

**4. cl8** (template FREEWAY)

- PLACE: CityLink at the Bolte Bridge, Docklands
- SCENE: a huge concrete bridge pier and abutment under the elevated roadway
- SKYLINE: The two tall towers of the Bolte Bridge lit up, the city skyline and port container cranes
- SIGN: none
- HIDE LEFT: C
- HIDE RIGHT: A

### BATCH 4. Bins and street junk. 6 pictures.

Reference picture: none.

**1. prop_bin_red** (template PROP)

- OBJECT: one council wheelie bin, dark green body, red lid, lid closed

**2. prop_bin_yellow** (template PROP)

- OBJECT: one council wheelie bin, dark green body, yellow lid, lid slightly open with cardboard poking out

**3. prop_bin_green** (template PROP)

- OBJECT: one council wheelie bin, dark green body, lime green lid

**4. prop_skip** (template PROP)

- OBJECT: a steel skip bin, chipped yellow paint and rust, timber and plasterboard sticking out of the top

**5. prop_charity_bin** (template PROP)

- OBJECT: a tall steel charity clothing bin with a chute, plain panels

**6. prop_trolley** (template PROP)

- OBJECT: an abandoned supermarket trolley on its side

### BATCH 5. Parked cars and street furniture. 6 pictures.

Reference picture: none.

**1. prop_car_sedan** (template PROP)

- OBJECT: a 1990s Australian family sedan, parked, faded white, side on

**2. prop_car_ute** (template PROP)

- OBJECT: an old Australian ute with a steel tray, parked, side on

**3. prop_car_hatch** (template PROP)

- OBJECT: a small 1990s hatchback, parked, dull red, side on

**4. prop_van_white** (template PROP)

- OBJECT: a plain white panel van, parked, side on, no markings

**5. prop_bus_shelter** (template PROP)

- OBJECT: a glass and steel suburban bus shelter with a bench and a blank advertising panel

**6. prop_phone_box** (template PROP)

- OBJECT: an open sided public phone booth on a post, no logo

### BATCH 6. Stacks and rail gear. 6 pictures.

Reference picture: none.

**1. prop_crates** (template PROP)

- OBJECT: a stack of plastic milk crates, head height

**2. prop_pallets** (template PROP)

- OBJECT: a stack of timber pallets with flattened cardboard on top, waist height

**3. prop_relay_box** (template PROP)

- OBJECT: a grey steel railway signalling cabinet on a concrete base, person height

**4. prop_sleepers** (template PROP)

- OBJECT: a stack of concrete railway sleepers, waist height

**5. prop_cable_drum** (template PROP)

- OBJECT: a large timber cable drum on its edge, shoulder height

**6. prop_buffer_stop** (template PROP)

- OBJECT: a steel railway buffer stop with a red lamp

### BATCH 7. Roof gear, road gear and the divvy van. 5 pictures.

Reference picture: none.

**1. prop_ac_unit** (template PROP)

- OBJECT: a large commercial rooftop air conditioning unit on a steel frame, person height

**2. prop_water_tank** (template PROP)

- OBJECT: a round steel rooftop water tank on a low stand

**3. prop_jersey_barrier** (template PROP)

- OBJECT: one section of concrete road barrier, scuffed

**4. prop_drums** (template PROP)

- OBJECT: three steel 200 litre drums and two orange road cones

**5. prop_divvy_van** (template PROP)

- OBJECT: a Victoria Police divisional van, side on, facing right: white dual cab with a rear prisoner pod, blue and white chequered band along the side, roof light bar lit red and blue, headlights on. No number plate. The word POLICE on the side is allowed

### BATCH 8. Heat frames, one chat, in this order. 10 pictures.

Reference picture: `ALLCITY_REF_E_empty_carriage`. It is needed. Do not start without it.
Do all ten in one chat and in this order. Each one builds on the picture before it.

**1. 22_heat_20_distant_passenger** (template TRAIN EDIT)

- START FROM: EMPTY
- CHANGE: add one passenger. A person in a grey hoodie sitting at the far end of the carriage near the end door, head down. Very small in the frame.

**2. 23_heat_35_phone_passenger** (template TRAIN EDIT)

- START FROM: EMPTY
- CHANGE: add one passenger. He is a man in his thirties in a dark beanie, a dark work jacket and dark pants, sitting on the left side of the aisle about halfway down the carriage, facing the camera. His head is down and he is looking at the phone in his hands.

**3. 26_heat_65_two_passengers** (template TRAIN EDIT)

- START FROM: LAST
- CHANGE: add a second passenger. The man does not change. The new passenger is a woman in her twenties with dark hair tied back, black over ear headphones, a black hooded puffer jacket and black pants, sitting on the blue bench against the right wall, just before the steel doors, her body angled toward the aisle. Her head is down and she is looking at the phone in her lap.

**4. 27_heat_75_glance** (template TRAIN EDIT)

- START FROM: LAST
- CHANGE: the woman has lifted her head and is looking straight at the camera. Calm and curious. Nothing else about her changes. The man does not change.

**5. 28_heat_85_turning** (template TRAIN EDIT)

- START FROM: LAST
- CHANGE: the woman has turned her shoulders and her head toward the camera and is frowning at it. One hand has pulled a headphone cup off her ear. The man does not change.

**6. 29_heat_redline** (template TRAIN EDIT)

- START FROM: LAST
- CHANGE: the woman is staring straight into the camera, hard and angry, leaning forward in her seat and about to stand. The man does not change.

**7. 30_caught_witness** (FULL MESSAGE)

```text
SHOT 30_caught_witness. Make exactly ONE picture: a single image that fills the whole frame. Not a grid, not a contact sheet, not a board, not panels, not several options, not a before and after. No border.

WHAT: the moment the witness catches me. This is the one shot in this chat where the camera moves.

SUBJECT: the same woman as in the most recent picture in this chat, with the same face, hair, headphones and jacket. Her face is close to the camera and straight on, filling the right half of the frame. She is furious and mid shout. One arm reaches up toward a red emergency button on the wall.

BEHIND HER: the same carriage as THE EMPTY CARRIAGE, running away down the left half of the frame.

LOOK: a real photograph. Hard fluorescent light from above. Her eyes are pin sharp.

NEVER: no text, captions, meters or interface. No graffiti, tags or stickers. No extra people.

SIZE: 16:9 landscape, the largest size and the highest quality you can make. Use the image tool directly. Never use code to crop, resize, upscale, sharpen or join pictures.

Give the image tool this whole message, section by section. Do not shorten it, summarise it or leave a section out. Do not ask me questions and do not offer variations. If something is unclear, make your best version.

After the picture, reply with only this line: SHOT 30_caught_witness done
```

**8. 24_heat_45_shift** (template TRAIN EDIT)

- START FROM: EMPTY
- CHANGE: add one passenger. He is the same man as in the earlier pictures in this chat: a man in his thirties in a dark beanie, a dark work jacket and dark pants, sitting on the left side of the aisle about halfway down the carriage, facing the camera. His head is up and he is looking straight at the camera. His phone is lowered.

**9. 25_heat_55_standing_witness** (template TRAIN EDIT)

- START FROM: LAST
- CHANGE: the train has stopped at a station. The steel doors on the right are open. Outside them is a lit wet platform at night. One new person in a dark rain jacket with the hood up is stepping in through the open doors, seen from the side. The man does not change.
- KEEP: DOORS

**10. 25b_heat_station_crowd** (template TRAIN EDIT)

- START FROM: LAST
- CHANGE: add the woman from the earlier pictures in this chat. She is a woman in her twenties with dark hair tied back, black over ear headphones, a black hooded puffer jacket and black pants, sitting on the blue bench against the right wall, just before the steel doors, her body angled toward the aisle. Her head is up and she is looking at the camera. The doors stay open. The platform, the man and the person at the doors do not change.

### BATCH 9. Streets, night redo (1 of 2). 6 pictures.

Reference picture: `ALLCITY_REF_A_street`. It helps. Carry on without it if it is not attached.

**1. sd1** (template STREET)

- PLACE: Carlisle Street, Balaclava
- SCENE: two storey Victorian shopfronts with verandahs, tram wires overhead
- SKYLINE: A church spire and the brick railway bridge that crosses the street
- SIGN: none
- HIDE LEFT: B
- HIDE RIGHT: A

**2. sd3** (template STREET)

- PLACE: Brighton Beach
- SCENE: a foreshore kiosk strip and a long blank seawall
- SKYLINE: The Brighton bathing boxes and, across the dark bay, the city skyline
- SIGN: none
- HIDE LEFT: C
- HIDE RIGHT: B

**3. cg1** (template STREET)

- PLACE: Essendon
- SCENE: a shopping strip beside the station, shutters down
- SKYLINE: The light towers of Windy Hill football ground
- SIGN: none
- HIDE LEFT: A
- HIDE RIGHT: B

**4. cg3** (template STREET)

- PLACE: Broadmeadows
- SCENE: the long blank back wall of a 1970s shopping centre with a few small shops
- SKYLINE: A passenger jet on final approach with its landing lights on
- SIGN: none
- HIDE LEFT: B
- HIDE RIGHT: C

**5. sb1** (template STREET)

- PLACE: Hampshire Road, Sunshine
- SCENE: plain shopfronts with roller shutters
- SKYLINE: The concrete silos of the old Albion flour mill
- SIGN: none
- HIDE LEFT: B
- HIDE RIGHT: A

**6. wm3** (template STREET)

- PLACE: Nelson Place, Williamstown
- SCENE: 1800s bluestone and brick shopfronts with iron verandahs
- SKYLINE: Ship masts at Gem Pier and the city skyline across the water
- SIGN: none
- HIDE LEFT: C
- HIDE RIGHT: B

### BATCH 10. Streets, night redo (2 of 2). 6 pictures.

Reference picture: `ALLCITY_REF_A_street`. It helps. Carry on without it if it is not attached.

**1. mn3** (template STREET)

- PLACE: Reservoir
- SCENE: plain 1950s strip shops
- SKYLINE: The lit canopy of an elevated railway station
- SIGN: none
- HIDE LEFT: A
- HIDE RIGHT: B

**2. cl3** (template STREET)

- PLACE: Fitzroy
- SCENE: Victorian terrace shopfronts, tram wires overhead
- SKYLINE: The Atherton Gardens housing commission towers
- SIGN: none
- HIDE LEFT: B
- HIDE RIGHT: C

**3. up1** (template STREET)

- PLACE: Sydney Road, Brunswick
- SCENE: two storey Victorian shopfronts, tram wires overhead
- SKYLINE: The tall chimneys of the Hoffman brickworks
- SIGN: none
- HIDE LEFT: B
- HIDE RIGHT: A

**4. wb1** (template STREET)

- PLACE: Yarraville village
- SCENE: old shops beside the station, shutters down
- SKYLINE: The neon fin of the Sun Theatre, with industrial stacks behind
- SIGN: none
- HIDE LEFT: C
- HIDE RIGHT: B

**5. mn1** (template STREET)

- PLACE: High Street, Northcote
- SCENE: Victorian shopfronts on a hill, tram wires overhead
- SKYLINE: The city skyline away down the hill
- SIGN: none
- HIDE LEFT: A
- HIDE RIGHT: B

**6. nl1** (template STREET)

- PLACE: Arden, North Melbourne
- SCENE: brick warehouses with roller doors
- SKYLINE: Grain silos and the city skyline close behind
- SIGN: none
- HIDE LEFT: B
- HIDE RIGHT: C

### BATCH 11. Rooftops, night redo (1 of 2). 6 pictures.

Reference picture: `ALLCITY_REF_B_rooftop`. It helps. Carry on without it if it is not attached.

**1. cg6** (template ROOFTOP)

- PLACE: Broadmeadows Rooftops
- SCENE: none
- SKYLINE: An airport beacon and a jet on approach over flat northern suburbs
- SIGN: none
- HIDE LEFT: B
- HIDE RIGHT: A

**2. sb6** (template ROOFTOP)

- PLACE: Sunshine Rooftops
- SCENE: none
- SKYLINE: The Albion flour mill silos, with the city skyline far to the east
- SIGN: none
- HIDE LEFT: C
- HIDE RIGHT: B

**3. wm5** (template ROOFTOP)

- PLACE: Williamstown Rooftops
- SCENE: none
- SKYLINE: Ship masts, the bay, the city skyline and the West Gate Bridge
- SIGN: none
- HIDE LEFT: A
- HIDE RIGHT: C

**4. wb6** (template ROOFTOP)

- PLACE: Footscray Rooftops
- SCENE: none
- SKYLINE: The container cranes of the port and the city skyline across the river
- SIGN: none
- HIDE LEFT: A
- HIDE RIGHT: B

**5. mn7** (template ROOFTOP)

- PLACE: Preston Rooftops
- SCENE: none
- SKYLINE: The roof of Preston Market, an old water tower and the city far off
- SIGN: none
- HIDE LEFT: B
- HIDE RIGHT: C

**6. cl9** (template ROOFTOP)

- PLACE: Fitzroy Rooftops
- SCENE: none
- SKYLINE: The dome of the Royal Exhibition Building, the Atherton Gardens towers and the city close behind
- SIGN: none
- HIDE LEFT: C
- HIDE RIGHT: A

### BATCH 12. Rooftops, night redo (2 of 2). 5 pictures.

Reference picture: `ALLCITY_REF_B_rooftop`. It helps. Carry on without it if it is not attached.

**1. up6** (template ROOFTOP)

- PLACE: Brunswick Rooftops
- SCENE: none
- SKYLINE: The Hoffman brickworks chimneys and the city skyline
- SIGN: none
- HIDE LEFT: B
- HIDE RIGHT: A

**2. sd6** (template ROOFTOP)

- PLACE: Balaclava Rooftops
- SCENE: none
- SKYLINE: The lights of Luna Park and the Palais Theatre in St Kilda, then the bay
- SIGN: none
- HIDE LEFT: C
- HIDE RIGHT: B

**3. hb1** (template ROOFTOP)

- PLACE: Clifton Hill Rooftops
- SCENE: none
- SKYLINE: The tall brick Clifton Hill Shot Tower and the city skyline
- SIGN: none
- HIDE LEFT: A
- HIDE RIGHT: C

**4. pk6** (template ROOFTOP)

- PLACE: Oakleigh Rooftops
- SCENE: none
- SKYLINE: The glow of Chadstone shopping centre and the city far off
- SIGN: none
- HIDE LEFT: A
- HIDE RIGHT: B

**5. hb6** (template ROOFTOP)

- PLACE: Heidelberg Rooftops
- SCENE: none
- SKYLINE: The Austin Hospital towers on the hill above dark river flats
- SIGN: none
- HIDE LEFT: B
- HIDE RIGHT: C

### BATCH 13. Lineside walls, night redo. 4 pictures.

Reference picture: `ALLCITY_REF_C_lineside`. It helps. Carry on without it if it is not attached.

**1. gw3** (template LINESIDE)

- PLACE: Syndal Bank
- SCENE: a grassed rail embankment with a long concrete retaining wall
- SKYLINE: The Dandenong Ranges far off
- SIGN: none
- HIDE LEFT: A
- HIDE RIGHT: B

**2. up3** (template LINESIDE)

- PLACE: Fawkner Bank
- SCENE: a long concrete and bluestone wall beside the line
- SKYLINE: The dark cypress trees of Fawkner cemetery
- SIGN: none
- HIDE LEFT: B
- HIDE RIGHT: C

**3. bg3** (template LINESIDE)

- PLACE: Ferntree Gully Bank
- SCENE: a retaining wall cut into a hillside, tree ferns and tall gums
- SKYLINE: The forested slope of the Dandenongs straight above
- SIGN: none
- HIDE LEFT: C
- HIDE RIGHT: A

**4. cl5** (template LINESIDE)

- PLACE: Flinders Street Viaduct, city
- SCENE: the brick arches of the rail viaduct front on, most arches bricked in and blank
- SKYLINE: Southbank towers and the Eureka Tower
- SIGN: none
- HIDE LEFT: B
- HIDE RIGHT: A

### BATCH 14. Freeway walls, night redo. 5 pictures.

Reference picture: `ALLCITY_REF_C_lineside`. It helps. Carry on without it if it is not attached.

**1. sd5** (template FREEWAY)

- PLACE: Nepean Hwy at North Rd
- SCENE: the abutment of a rail bridge over the highway
- SKYLINE: Suburban roofs and tall palms
- SIGN: North Rd
- HIDE LEFT: B
- HIDE RIGHT: A

**2. pk5** (template FREEWAY)

- PLACE: Monash Fwy at Springvale Rd
- SCENE: a concrete sound wall beside an overpass
- SKYLINE: The Dandenong Ranges far off
- SIGN: Springvale Rd
- HIDE LEFT: C
- HIDE RIGHT: B

**3. cg5** (template FREEWAY)

- PLACE: Tullamarine Fwy at Bell St
- SCENE: a concrete overpass abutment
- SKYLINE: The hangars and runway lights of Essendon Airport
- SIGN: Bell St
- HIDE LEFT: A
- HIDE RIGHT: C

**4. mn6** (template FREEWAY)

- PLACE: M80 Ring Rd at Dalton Rd
- SCENE: a concrete overpass abutment
- SKYLINE: Factory roofs and pylons
- SIGN: Dalton Rd
- HIDE LEFT: A
- HIDE RIGHT: B

**5. wb5** (template FREEWAY)

- PLACE: Princes Fwy at Forsyth Rd
- SCENE: a concrete overpass abutment on flat ground
- SKYLINE: The low peaks of the You Yangs across dark paddocks
- SIGN: Forsyth Rd
- HIDE LEFT: B
- HIDE RIGHT: C

### BATCH 15. Tag close ups (1 of 2). 5 pictures.

Reference picture: `ALLCITY_REF_E_empty_carriage`. It helps. Carry on without it if it is not attached.

**1. 11_tag_cab_side_panel** (template CLOSE UP)

- SURFACE: the cream panel beside the cab door
- CAMERA: Eye level.
- MUST: the cab door window with the glow of the instruments, at the right edge

**2. 12_tag_window_door_panel** (template CLOSE UP)

- SURFACE: the cream pillar between a side window and the doors
- CAMERA: Eye level.
- MUST: the side window on the left, door glass and a yellow grab rail on the right

**3. 13_tag_lower_window_panel** (template CLOSE UP)

- SURFACE: the wall under a side window, near the floor
- CAMERA: Crouched, looking slightly down.
- MUST: the window sill above and the floor below

**4. 14_tag_stainless_door** (template CLOSE UP)

- SURFACE: both stainless steel door leaves
- CAMERA: Eye level.
- MUST: the two rounded door windows and the centre seam. The lower half of both leaves is the blank area

**5. 15_tag_header_panel** (template CLOSE UP)

- SURFACE: the panel above the doors
- CAMERA: Looking up at about 30 degrees.
- MUST: the fluorescent tube above and the top of a window below

### BATCH 16. Tag close ups (2 of 2). 5 pictures.

Reference picture: `ALLCITY_REF_E_empty_carriage`. It helps. Carry on without it if it is not attached.

**1. 16_tag_cab_bulkhead** (template CLOSE UP)

- SURFACE: the bulkhead to the left of the cab door
- CAMERA: Eye level.
- MUST: the vent grille at the top and the cab door at the right edge

**2. 17_tag_low_behind_seat** (template CLOSE UP)

- SURFACE: the wall under the bench seat at floor level
- CAMERA: Crouched right down at floor level.
- MUST: the seat base above and one steel seat leg

**3. 18_tag_between_windows** (template CLOSE UP)

- SURFACE: the cream panel between two side windows
- CAMERA: Eye level.
- MUST: a corner of each window and the tops of the seat backs below

**4. 19_tag_emergency_panel_risk** (template CLOSE UP)

- SURFACE: the emergency button plate on the wall
- CAMERA: Eye level.
- MUST: the red button on its steel plate, a yellow pole at the left edge and blank cream panel under the plate. No words on the plate

**5. 20_tag_hero_pov** (template CLOSE UP)

- SURFACE: one large blank cream wall panel
- CAMERA: Eye level.
- MUST: a door edge at the left and a yellow pole at the right

### BATCH 17. Leaning out: doorway and tagging. 4 pictures.

Reference picture: none.

**1. 31_doorway_safe_inside** (template LEAN OUT)

- SHOT LINES:

```text
WHAT: first person, standing inside the moving train at the open side doorway at night.

FRAME: the left third is the inside of the carriage: cream panel, a vertical yellow grab handle and fluorescent light. The right two thirds are the open doorway: wet rails and ballast sliding past, overhead wire stanchions and distant orange lights.
```

**2. 32_lean_out_start** (template LEAN OUT)

- SHOT LINES:

```text
WHAT: first person, leaning out of the open doorway of the moving train at night, looking along the outside of the train.

FRAME: the side of the train fills the left half of the frame and runs away to a vanishing point. The right half is wet rails, ballast and the dark. My arm in a dark sleeve grips the door edge in the bottom left corner.
```

**3. 33_exterior_tag_start** (template LEAN OUT)

- SHOT LINES:

```text
WHAT: first person, leaning out of the moving train at night with a paint marker against the outside of the carriage.

FRAME: the side of the train fills the frame, seen close and at a shallow angle. My gloved right hand comes in from the right holding a fat white paint marker against the fluted steel just below the window line.

BLANK AREA: the steel in the middle and the left of the frame is clean and bare. No paint on it yet. The game draws the tag.
```

**4. 40_jump_back_inside** (template LEAN OUT)

- SHOT LINES:

```text
WHAT: first person, just pulled back inside the moving train from the open doorway at night.

FRAME: the left third is the open doorway with the night rushing past. The right two thirds are the inside of the carriage: a yellow grab handle close to the camera, cream panels and a blue seat under fluorescent light.
```

### BATCH 18. Leaning out: the stanchion, one chat, in this order. 5 pictures.

Reference picture: none.
Do all five in one chat and in this order. Each one builds on the picture before it.

**1. 35_exterior_tag_forward** (template LEAN OUT)

- SHOT LINES:

```text
WHAT: first person, leaning out of the open doorway of the moving train at night, looking forward in the direction of travel. This picture starts a sequence, so the camera in it is locked.

FRAME: the side of the train fills the right fifth of the frame and runs away ahead to a vanishing point. The rest of the frame is the track ahead: wet rails, ballast streaked with speed and overhead wires.

THE STANCHION: one steel overhead wire stanchion stands beside the track ahead, left of centre. It is a long way off and small. Grey trackside signal cabinets stand near its foot.
```

**2. 36_danger_40** (template STANCHION EDIT)

- CHANGE: the stanchion and the cabinets are closer. The stanchion is now about a third of the frame height.

**3. 37_danger_65** (template STANCHION EDIT)

- CHANGE: the stanchion is close. It is now about two thirds of the frame height.

**4. 38_danger_80** (template STANCHION EDIT)

- CHANGE: the stanchion is very close. It is taller than the frame and streaked with speed.

**5. 39_danger_release_now** (template STANCHION EDIT)

- CHANGE: the stanchion is about to hit the camera. It fills almost the whole frame as a blur of steel and concrete. Only a sliver of the train shows at the right edge.

### BATCH 19. Ride cards. 4 pictures.

Reference picture: `ALLCITY_REF_E_empty_carriage`. It is needed. Do not start without it.

**1. 41_lad_marker_closeup** (FULL MESSAGE)

```text
SHOT 41_lad_marker_closeup. Make exactly ONE picture: a single image that fills the whole frame. Not a grid, not a contact sheet, not a board, not panels, not several options, not a before and after. No border.

WHAT: a close portrait inside an old Melbourne Comeng suburban train: cream wall panels, scratched stainless steel sliding doors with rounded windows, yellow poles and hanging grips, blue patterned fabric seats, a dark speckled floor and fluorescent tubes. Night and rain outside the glass.

SUBJECT: a lad in his early twenties in a dark hood with stubble and rain on his jacket. Half his face is in shadow. He is grinning at the camera and holding a fat black marker up beside his face. He sits in the centre and right of the frame. The left third is the carriage wall.

SAME CARRIAGE: it is the carriage in the photo attached at the start of this chat.

LOOK: a real photograph. Hard fluorescent light from above, a rain streaked window with orange lights behind him. His eyes are pin sharp.

NEVER: no text, captions, logos or interface. No graffiti.

SIZE: 16:9 landscape, the largest size and the highest quality you can make. Use the image tool directly. Never use code to crop, resize, upscale, sharpen or join pictures.

Give the image tool this whole message, section by section. Do not shorten it, summarise it or leave a section out. Do not ask me questions and do not offer variations. If something is unclear, make your best version.

After the picture, reply with only this line: SHOT 41_lad_marker_closeup done
```

**2. 46_crew_after_run** (FULL MESSAGE)

```text
SHOT 46_crew_after_run. Make exactly ONE picture: a single image that fills the whole frame. Not a grid, not a contact sheet, not a board, not panels, not several options, not a before and after. No border.

WHAT: the crew after a good run, inside an old Melbourne Comeng suburban train: cream wall panels, scratched stainless steel sliding doors with rounded windows, yellow poles and hanging grips, blue patterned fabric seats, a dark speckled floor and fluorescent tubes. Night and rain outside the glass.

SUBJECT: three mates in their twenties collapsed on a blue bench seat, laughing hard. Hoods and beanies, ink on their hands. The wall and the window behind them are covered in fresh black marker tags: abstract marker scrawl with no readable words, no real names and no numbers.

SAME CARRIAGE: it is the carriage in the photo attached at the start of this chat.

LOOK: a real photograph. Hard fluorescent light from above. Sharp on the faces.

NEVER: no captions, logos or interface. No readable words in the tags.

SIZE: 16:9 landscape, the largest size and the highest quality you can make. Use the image tool directly. Never use code to crop, resize, upscale, sharpen or join pictures.

Give the image tool this whole message, section by section. Do not shorten it, summarise it or leave a section out. Do not ask me questions and do not offer variations. If something is unclear, make your best version.

After the picture, reply with only this line: SHOT 46_crew_after_run done
```

**3. 49_trackside_comeng_pass** (FULL MESSAGE)

```text
SHOT 49_trackside_comeng_pass. Make exactly ONE picture: a single image that fills the whole frame. Not a grid, not a contact sheet, not a board, not panels, not several options, not a before and after. No border.

WHAT: seen from beside the tracks at night in the rain, a Comeng train passing from left to right.

THE TRAIN OUTSIDE: an old Melbourne Comeng suburban train. Fluted stainless steel lower side, a dark blue band along the window line and lit windows. No logos, no numbers, no text.

THE TAGS: fresh white and black tags run along the lower side of the train: abstract marker scrawl with no readable words, no real names and no numbers.

SCENE: wet rails, overhead wires, a red signal in the distance. Nobody in shot.

LOOK: a real photograph. Deep blacks, sodium orange light, long reflections on wet steel. A little speed blur on the train is fine.

NEVER: no logos, captions or interface. No readable words anywhere.

SIZE: 16:9 landscape, the largest size and the highest quality you can make. Use the image tool directly. Never use code to crop, resize, upscale, sharpen or join pictures.

Give the image tool this whole message, section by section. Do not shorten it, summarise it or leave a section out. Do not ask me questions and do not offer variations. If something is unclear, make your best version.

After the picture, reply with only this line: SHOT 49_trackside_comeng_pass done
```

**4. 50_completion_hero** (FULL MESSAGE)

```text
SHOT 50_completion_hero. Make exactly ONE picture: a single image that fills the whole frame. Not a grid, not a contact sheet, not a board, not panels, not several options, not a before and after. No border.

EDIT, do not redraw. Start from THE EMPTY CARRIAGE: the first photo attached in this chat.

CHANGE ONLY THIS: every wall panel, door and window is now covered in fresh black marker tags: abstract marker scrawl with no readable words, no real names and no numbers. Station lights show outside the windows.

KEEP EXACTLY AS IT IS: the camera position, the framing, the picture size, the carriage and every panel, pole, seat, door, window, light and reflection. Nothing moves. Nothing is restyled. Nothing else is added.

NEVER: no people. No captions, logos or interface. No readable words in the tags.

SIZE: the same 16:9 size as the picture you started from. Use the image tool directly. Never use code to crop, resize, upscale, sharpen or join pictures.

Give the image tool this whole message, section by section. Do not shorten it, summarise it or leave a section out. Do not ask me questions and do not offer variations. If something is unclear, make your best version.

After the picture, reply with only this line: SHOT 50_completion_hero done
```

### BATCH 20. Six fleets, side on. 6 pictures.

Reference picture: `ALLCITY_REF_D_carriage`. It helps. Carry on without it if it is not attached.

**1. carriage_xtrap** (template CARRIAGE)

- FLEET: X'Trapolis
- DETAIL: Silver body, blue and white livery, blue doors, large square windows

**2. carriage_xtrap2** (template CARRIAGE)

- FLEET: X'Trapolis, later livery
- DETAIL: The same train with more blue across the body

**3. carriage_hitachi** (template CARRIAGE)

- FLEET: Hitachi
- DETAIL: Older silver corrugated stainless body with deep fluting, small windows, blue doors

**4. carriage_hcmt** (template CARRIAGE)

- FLEET: HCMT
- DETAIL: Modern smooth sided body, pale grey and blue, wide doors, long flush windows

**5. carriage_siemens** (template CARRIAGE)

- FLEET: Siemens Nexas
- DETAIL: Silver body with blue and white bands, rounded window corners

**6. carriage_vlocity** (template CARRIAGE)

- FLEET: VLocity
- DETAIL: Regional train, purple and white, smooth sided, tinted windows

### BATCH 21. Story stills (1 of 2). 4 pictures.

Reference picture: none.

**1. story_10_freshfewd** (template STORY STILL)

- SCENE: A Melbourne trackside wall at night in the rain. A large graffiti piece has been painted straight over an older one. The new work is bright, clean and still wet. The older work shows only at the edges underneath. Overspray haze in the air. One light from the left throws the wet wall into hard relief. In the foreground, out of focus, the back of a young man's shoulder and head as he stands looking at it. This is the one image where graffiti is wanted. No readable words in it.

**2. story_11_the175** (template STORY STILL)

- SCENE: A Melbourne underpass at night. The concrete wall is covered edge to edge in the same three digit number, hundreds of them, layered in black and silver. One much larger version dominates the centre. The number is 175 and it must be readable. Wet concrete floor under one fluorescent tube. No people. Cold and claustrophobic.

**3. story_12_tair** (template STORY STILL)

- SCENE: A man in his late twenties at a payphone against a brick wall outside a suburban Melbourne station at night, seen from behind and to the side so his face does not show. Cheap plain tracksuit, no logos, hood down. Rain on the footpath, station lights behind him. Lonely and wary.

**4. story_13_whitevan** (template STORY STILL)

- SCENE: A plain white panel van parked at night outside a suburban hardware and paint shop, roller door half open, warm light spilling onto wet asphalt. A hooded figure loads flat cartons of spray paint into the back, seen from a distance and from behind. Shot from across the road, half hidden, as if watching from somewhere you should not be. No number plate.

### BATCH 22. Story stills (2 of 2). 3 pictures.

Reference picture: none.

**1. story_14_stylemachine_ext** (template STORY STILL)

- SCENE: A derelict two storey red brick printing works in inner west Melbourne at night. Sawtooth roof, tall steel framed factory windows with most panes broken, a painted sign faded past reading. A chain link fence across the front with a gap cut in it. One room lit inside, haze showing in the beam through a broken window. Wet road, tram wires. Nobody in shot.

**2. story_15_stylemachine_int** (template STORY STILL)

- SCENE: The inside of the same printing works at night. A huge rusted cast iron printing press, three metres tall, stands in the middle of the room. Every wall around it is layered with years of graffiti pieces with no readable words. Broken skylights, shafts of moonlight and one work lamp through dust. Concrete floor, empty cans, drop sheets. No people. Frame it flat and front on with a level floor line, because this is also the last battle background.

**3. story_16_seaps_roof** (template STORY STILL)

- SCENE: A Melbourne rooftop at night, city skyline behind. A young man sits on the parapet with his back to the camera, fully in silhouette against the city lights, holding a phone out behind him toward the viewer. His clothes are folded in a neat stack on an air conditioning unit beside him with his shoes squared up on top. Comic, not explicit, silhouette only.

### BATCH 23. Streets, upgrade (1 of 2). 5 pictures.

Reference picture: `ALLCITY_REF_A_street`. It helps. Carry on without it if it is not attached.

**1. al1** (template STREET)

- PLACE: Burke Road, Camberwell
- SCENE: Victorian and art deco shopfronts, tram wires
- SKYLINE: The tower of the art deco Rivoli cinema
- SIGN: none
- HIDE LEFT: B
- HIDE RIGHT: A

**2. al3** (template STREET)

- PLACE: Ashburton
- SCENE: 1950s strip shops
- SKYLINE: One tall Norfolk Island pine and suburban roofs
- SIGN: none
- HIDE LEFT: C
- HIDE RIGHT: B

**3. bg2** (template STREET)

- PLACE: Boronia
- SCENE: shops at the foot of the hills
- SKYLINE: The Dandenong Ranges close, with red tower lights
- SIGN: none
- HIDE LEFT: A
- HIDE RIGHT: B

**4. gw1** (template STREET)

- PLACE: Glen Iris
- SCENE: village shops, tram wires
- SKYLINE: Freeway lights through the trees
- SIGN: none
- HIDE LEFT: B
- HIDE RIGHT: C

**5. gw2** (template STREET)

- PLACE: Mount Waverley
- SCENE: village shops
- SKYLINE: Suburban roofs and the Dandenong Ranges far off
- SIGN: none
- HIDE LEFT: B
- HIDE RIGHT: A

### BATCH 24. Streets, upgrade (2 of 2). 5 pictures.

Reference picture: `ALLCITY_REF_A_street`. It helps. Carry on without it if it is not attached.

**1. fk1** (template STREET)

- PLACE: Moorabbin
- SCENE: shops facing the highway
- SKYLINE: The clock tower of the Kingston City Hall
- SIGN: none
- HIDE LEFT: C
- HIDE RIGHT: B

**2. pk1** (template STREET)

- PLACE: Oakleigh
- SCENE: shops and cafe awnings beside the station, plane trees
- SKYLINE: The railway behind the shops
- SIGN: none
- HIDE LEFT: A
- HIDE RIGHT: B

**3. hb2** (template STREET)

- PLACE: Burgundy Street, Heidelberg
- SCENE: shops on a hill
- SKYLINE: The Austin Hospital towers
- SIGN: none
- HIDE LEFT: B
- HIDE RIGHT: C

**4. rc2** (template STREET)

- PLACE: Showgrounds
- SCENE: showground pavilion walls and gates
- SKYLINE: The Flemington Racecourse light towers and a dark ferris wheel
- SIGN: none
- HIDE LEFT: B
- HIDE RIGHT: A

**5. nl2** (template STREET)

- PLACE: Parkville
- SCENE: a sandstone university wall, tram wires
- SKYLINE: The elms of Royal Parade and the Royal Melbourne Hospital towers
- SIGN: none
- HIDE LEFT: C
- HIDE RIGHT: B

### BATCH 25. Rooftops, upgrade. 3 pictures.

Reference picture: `ALLCITY_REF_B_rooftop`. It helps. Carry on without it if it is not attached.

**1. al6** (template ROOFTOP)

- PLACE: Camberwell Rooftops
- SCENE: none
- SKYLINE: The Camberwell Town Hall clock tower and the city far off
- SIGN: none
- HIDE LEFT: C
- HIDE RIGHT: A

**2. bg8** (template ROOFTOP)

- PLACE: Ringwood Rooftops
- SCENE: none
- SKYLINE: The Ringwood clock tower, Eastland and the Dandenong Ranges
- SIGN: none
- HIDE LEFT: B
- HIDE RIGHT: A

**3. fk6** (template ROOFTOP)

- PLACE: Frankston Rooftops
- SCENE: none
- SKYLINE: The bay, pier lights and one tall 1970s office tower
- SIGN: none
- HIDE LEFT: C
- HIDE RIGHT: B

### BATCH 26. Lineside walls, upgrade (1 of 2). 5 pictures.

Reference picture: `ALLCITY_REF_C_lineside`. It helps. Carry on without it if it is not attached.

**1. al2** (template LINESIDE)

- PLACE: Hartwell Cutting
- SCENE: a brick and bluestone cutting wall
- SKYLINE: Big garden trees and tiled roofs
- SIGN: none
- HIDE LEFT: C
- HIDE RIGHT: B

**2. cb2** (template LINESIDE)

- PLACE: Lynbrook Bank
- SCENE: concrete wall, new housing estates
- SKYLINE: Pylons
- SIGN: none
- HIDE LEFT: A
- HIDE RIGHT: C

**3. fk2** (template LINESIDE)

- PLACE: Mordialloc Bank
- SCENE: concrete wall
- SKYLINE: Boat masts on Mordialloc Creek and the bay
- SIGN: none
- HIDE LEFT: A
- HIDE RIGHT: B

**4. pk2** (template LINESIDE)

- PLACE: Springvale Bank
- SCENE: the concrete wall of a rail trench
- SKYLINE: Suburban roofs
- SIGN: none
- HIDE LEFT: B
- HIDE RIGHT: C

**5. sd2** (template LINESIDE)

- PLACE: Elsternwick Bank
- SCENE: a brick cutting wall
- SKYLINE: The trees of the Rippon Lea estate
- SIGN: none
- HIDE LEFT: C
- HIDE RIGHT: A

### BATCH 27. Lineside walls, upgrade (2 of 2). 5 pictures.

Reference picture: `ALLCITY_REF_C_lineside`. It helps. Carry on without it if it is not attached.

**1. cg2** (template LINESIDE)

- PLACE: Glenroy Bank
- SCENE: concrete wall
- SKYLINE: A jet on approach
- SIGN: none
- HIDE LEFT: B
- HIDE RIGHT: A

**2. sb2** (template LINESIDE)

- PLACE: St Albans Bank
- SCENE: concrete wall on the plains
- SKYLINE: Pylons
- SIGN: none
- HIDE LEFT: C
- HIDE RIGHT: B

**3. mn2** (template LINESIDE)

- PLACE: Preston Bank
- SCENE: concrete wall
- SKYLINE: The Preston Market sheds and the piers of the elevated railway
- SIGN: none
- HIDE LEFT: A
- HIDE RIGHT: C

**4. wb2** (template LINESIDE)

- PLACE: Altona Bank
- SCENE: concrete wall
- SKYLINE: The Altona refinery tanks and a flare stack
- SIGN: none
- HIDE LEFT: A
- HIDE RIGHT: B

**5. wm2** (template LINESIDE)

- PLACE: North Williamstown Bank
- SCENE: concrete wall
- SKYLINE: The very tall Newport power station chimney and the West Gate Bridge
- SIGN: none
- HIDE LEFT: B
- HIDE RIGHT: C

### BATCH 28. Freeway walls, upgrade. 2 pictures.

Reference picture: `ALLCITY_REF_C_lineside`. It helps. Carry on without it if it is not attached.

**1. al5** (template FREEWAY)

- PLACE: Eastern Fwy at Chandler Hwy
- SCENE: concrete overpass abutment
- SKYLINE: The old iron Chandler Highway bridge over the Yarra and the city skyline
- SIGN: Chandler Hwy
- HIDE LEFT: C
- HIDE RIGHT: A

**2. gw5** (template FREEWAY)

- PLACE: Monash Fwy at Blackburn Rd
- SCENE: concrete abutment
- SKYLINE: The tall slab of the Menzies building at Monash University with its lights on
- SIGN: Blackburn Rd
- HIDE LEFT: B
- HIDE RIGHT: A

### BATCH 29. Dumpsters and rubbish. 3 pictures.

Reference picture: none.

**1. prop_dumpster** (template PROP)

- OBJECT: one large steel commercial dumpster bin on castor wheels, dark blue, both black plastic lids closed, shoulder height, dented and rain streaked

**2. prop_dumpster_open** (template PROP)

- OBJECT: one large steel commercial dumpster bin on castor wheels, dark green, one lid thrown open, flattened cardboard and black rubbish bags heaped above the rim

**3. prop_rubbish_pile** (template PROP)

- OBJECT: a waist high pile of black rubbish bags, flattened cardboard boxes and one broken timber pallet

### BATCH 30. Police officer, one chat, in this order. 6 pictures.

Reference picture: none.
Do all six in one chat and in this order. The five poses are edits of the first picture.

**1. cop_idle** (FULL MESSAGE)

```text
SHOT cop_idle. Make exactly ONE picture: a single image that fills the whole frame. Not a grid, not a contact sheet, not a board, not panels, not several options, not a before and after. No border.

WHAT: one character for a 2D game. He gets cut out of the picture later. The only thing in the picture is one person: a Victoria Police officer on night patrol: a solid man in his thirties in a dark navy uniform with long trousers and black boots, a dark navy equipment vest with the word POLICE in small white letters, and a navy cap with a blue and white chequered band. He carries a black torch in his right hand, switched on.

POSE: standing still, weight on both feet, looking ahead. The torch points at the ground in front of him.

CAMERA: dead flat from the side at standing eye height. He faces right, turned very slightly toward the camera so his chest and face can be read. No view from above.

FRAME: the whole person is inside the frame, from the top of the cap to the soles of the boots, with a clear margin on every side. He is 80 percent of the frame height. The soles of his boots sit on one level line 90 percent of the way down the frame.

BACKGROUND: one flat solid colour, pure magenta #FF00FF, edge to edge. No gradient, no floor, no ground line, no shadow under him and no checkerboard pattern. The magenta does not tint him and does not reflect on him.

LIGHT: night. Warm sodium orange light from the upper left, cold blue fill from the right. Rain on his shoulders and cap.

LOOK: a real photograph of a real person. Not a cartoon, not an illustration, not a 3D render. Pin sharp from head to boots. No blur, no film grain, no vignette.

NEVER: no second person, no scenery, no ground. Nothing in his left hand. No logos, badges with words or number plates. No readable text except the word POLICE on the vest.

SIZE: square, the largest size and the highest quality you can make. Use the image tool directly. Never use code to crop, resize, upscale, sharpen or join pictures.

Give the image tool this whole message, section by section. Do not shorten it, summarise it or leave a section out. Do not ask me questions and do not offer variations. If something is unclear, make your best version.

After the picture, reply with only this line: SHOT cop_idle done
```

**2. cop_walk_1** (template CHARACTER POSE)

- BASE: cop_idle
- CHANGE: he is walking, caught mid stride. His right leg is forward with the heel touching down. His left leg is back on its toe. His arms swing the opposite way to his legs.

**3. cop_walk_2** (template CHARACTER POSE)

- BASE: cop_idle
- CHANGE: he is walking, caught as his legs pass. His right leg is straight under him and takes his weight. His left knee is lifting through beside it. He is at his tallest.

**4. cop_walk_3** (template CHARACTER POSE)

- BASE: cop_idle
- CHANGE: he is walking, caught mid stride. His left leg is forward with the heel touching down. His right leg is back on its toe. His arms swing the opposite way to his legs.

**5. cop_walk_4** (template CHARACTER POSE)

- BASE: cop_idle
- CHANGE: he is walking, caught as his legs pass. His left leg is straight under him and takes his weight. His right knee is lifting through beside it. He is at his tallest.

**6. cop_alert** (template CHARACTER POSE)

- BASE: cop_idle
- CHANGE: he has spotted someone. He leans forward into a run with one knee driving up. His left arm is thrust straight out, pointing ahead. The torch is raised in his right hand. His mouth is open, shouting.

---

## PART 4. CHECK EVERY PICTURE BEFORE YOU SHOW IT

If any line fails, make the picture again before you reply.

Every picture: one picture and not a grid. Full night. No text that the shot did not ask for. No watermark, caption or border. Sharp.

Backdrops: flat and front on with no vanishing point. No people, animals or vehicles. No graffiti, tags or posters. At least 45 percent blank wall at ground level. Two hiding places, one in each half. The landmark is on the skyline and overlaps no wall. Nothing is cut in half at the left or right edge. It looks like that part of Melbourne.

Props: one object and nothing else. Flat pure magenta behind it with no ground, shadow or checkerboard. Dead flat from the side. Nothing cut off.

Train edits: the camera has not moved. The carriage has not changed. The left third of the picture is untouched. No tags on any wall. The people match the earlier pictures in this chat.

Close ups: the middle and left of the surface are blank. The hand and marker sit in the bottom right. No tags anywhere.

Carriages: dead flat side elevation. One carriage with both ends in frame. Clean. A clear dark gap under it.

Characters: one person and nothing else. Flat pure magenta behind him with no ground or shadow. The whole body is in frame. In a pose edit he is the same man in the same clothes at the same size, with his boots on the same line.

---

## PART 5. ZIP

When Steve types `ZIP`, make one zip file of every picture you made in this chat and give him the download link.

- The original files exactly as you generated them. Do not resize, crop, upscale, sharpen, convert or recompress anything.
- No contact sheet, no board, no preview, no montage and no extra files.
- Name each file with its SHOT name, for example bg7.png.
- If you made a shot more than once, include only the last one.
- Under the link, list every file name with its pixel size.
