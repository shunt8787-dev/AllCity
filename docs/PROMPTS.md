# ALL CITY render prompts

Paste these into ChatGPT. Each block in a grey box is one message.

## How to run a session

1. Start a new chat. Paste the STYLE LOCK first and attach the matching image from the `refs` folder.
2. Ask for one image per message. Never ask for several at once.
3. Start a fresh chat every five images. Quality drifts in long chats.
4. When one comes back wrong, use a FIX line from the end of this file. Do not explain at length.
5. Download each image at full size. A screenshot or a thumbnail is useless to the game.

The game now measures every backdrop after it lands, so the exact shape of the image matters less than it did. Flat, sharp and blank walls matter most.

One decision for you. The backdrops in the game are currently two different looks: photoreal night scenes and painted daytime scenes. The trains, Giant, Bunnings and the story stills are all photoreal night, so the lock below goes that way. If you would sooner have the painted daytime look, tell me and I will rewrite the lock.

---

## 1. STYLE LOCK (first message of every chat)

```
You are making background art for a 2D side scrolling game set in Melbourne,
Australia. Every image in this chat follows these rules. Confirm you
understand, then wait for my first request.

LOOK: photoreal, cinematic, night. Recent rain, wet ground with reflections.
Warm sodium street light against cold blue shadow. Crisp focus across the
whole frame. No blur, no depth of field, no motion blur, no film grain, no
haze over the subject, no vignette.

PLACE: Melbourne only. Red brick, rendered concrete, bluestone, corrugated
iron, roller shutters, tram and train overhead wires, paling fences, milk
bars. No American details: no yellow cabs, no fire escapes on shopfronts, no
brownstones, no US road signs.

NEVER: no people, no animals, no moving cars, no text overlays, no captions,
no borders, no watermark, no signature. No graffiti unless I ask for it,
because the game paints its own.

ONE IMAGE PER REPLY. Never a grid, never a contact sheet, never several
options in one picture.

Widest landscape size you can make, highest quality setting.

I have attached a reference image. Match its camera, lighting and finish.
```

Attach `refs/ref_street.png` for streets, `refs/ref_station.png` for lineside, `refs/ref_rooftop.png` for rooftops, `refs/ref_carriage.png` for trains.

---

## 2. LEVEL BACKDROP (the 22 that need redoing, then any others)

Swap the two parts in square brackets. The place list is in `PLATES_TO_RERENDER.md`.

```
Make the game backdrop for [PLACE NAME].

CAMERA: dead flat and front on, like an architect's elevation drawing. The
camera is square to the buildings. Every horizontal line in the buildings is
perfectly level. No vanishing point. No road or lane running away from the
camera. No three quarter angle.

LAYOUT, top to bottom:
- top third: night sky and skyline
- middle: the buildings
- a level footpath running the full width, its top edge about 85 percent of
  the way down the image
- bottom strip: wet road

SCALE: a standard door is about 15 percent of the image height. Keep every
door and shutter in the image to that same scale.

WALLS: at least half the width of the image is blank paintable surface at
street level: bare brick, plain rendered wall or closed roller shutters.
Leave them clean. No posters, no signs, no windows, no pipes and no bins in
front of those surfaces.

EDGES: the far left and far right 5 percent of the image are plain
continuing wall and sky, with nothing cut in half, because the game repeats
this image side by side.

SCENE: [ONE LINE ABOUT WHAT IS THERE]
```

Scene lines by type:

- Street: `a strip of closed suburban shops at night, shutters down, awnings above, one street light`
- Lineside: `a long concrete retaining wall beside the railway, tracks and overhead wires above it, weeds at its base`
- Rooftop: `a flat rooftop with one large blank plant room wall, air conditioning units to the side, city skyline behind`
- Freeway: `a concrete freeway abutment wall under an overpass, a green road sign gantry above, no vehicles`

---

## 3. TRAIN CARRIAGE (six fleets are too soft)

```
Make one Melbourne [FLEET NAME] train carriage for a 2D game.

CAMERA: dead flat side elevation. Square on to the side of the train. Both
ends of the carriage are the same height. No perspective at all.

FRAMING: exactly one carriage. Both ends are inside the frame with a small
gap and the coupler showing at each edge. The carriage fills about 90
percent of the image width. Rails at about 75 percent of the way down.

DETAIL: the body panel between the roof line and the skirt must be pin
sharp. I need to count the fluting lines, see the rivets and the door
rubbers.

The train is clean. No graffiti, no dirt streaks covering the panels.
Stabled in a rail yard at night, wet ballast, overhead wires and one yard
light behind.
```

Fleet names and one line each:

- `X'Trapolis`: silver body, blue and white livery, blue doors, large square windows
- `Hitachi`: older silver corrugated stainless body with deep fluting, small windows, blue doors
- `HCMT`: modern smooth sided body, pale grey and blue, wide doors, long flush windows
- `Siemens Nexas`: silver body with blue and white bands, rounded window corners
- `VLocity`: regional train, purple and white, smooth sided, tinted windows

---

## 4. GRAFF PIECE FROM A PHOTO

Start a separate chat for these. Do not use the style lock. Attach one photo per message.

```
Redraw the graffiti piece in this photo as a clean digital illustration.

Keep the same letters, the same name, the same colours and the same letter
shapes. Do not correct the spelling. If you cannot read the name, tell me
and stop.

OUTPUT: the piece only, on a fully transparent background, PNG. No wall, no
bricks, no ground, no sky, no shadow on a surface, no glow plate behind it,
no caption, no border, no signature.

Bold outline, flat fills with simple shading and highlights. Keep the
drips, arrows, stars and any character that is part of the piece. Letters
sit level and read left to right. Wide and low. Trimmed tight to the
artwork. One piece, one image.
```

---

## 5. STORY STILL

Use the style lock, then:

```
Make a story still for the game. This one may include a person.

Any person is seen from behind, in silhouette or cropped at the shoulders.
Never a face in focus.

SCENE: [PASTE THE SCENE FROM THE STORY BRIEF]
```

---

## 6. FIX LINES

Paste one of these as the next message when an image comes back wrong.

- Angle is off: `Regenerate. The camera is not flat on. Every horizontal line in the buildings must be perfectly level, with no vanishing point.`
- It made a grid: `Regenerate as one single image. No grid, no panels, no variations.`
- It added writing: `Regenerate with no text overlay, caption, watermark or signature anywhere.`
- It is soft: `Regenerate at the highest quality setting with crisp focus across the whole frame. No blur, no depth of field, no haze.`
- Walls are busy: `Regenerate with the street level walls and shutters completely blank. No graffiti, posters, signs, pipes or bins on them.`
- Edges are cut: `Regenerate so the far left and far right edges are plain wall and sky, with no building, pole or sign cut in half.`
- Scale is off: `Regenerate with every door about 15 percent of the image height and the footpath about 85 percent of the way down.`
- Looks American: `Regenerate as Melbourne, Australia. Remove anything American.`

## 7. CHECK BEFORE YOU SEND IT TO ME

Paste the finished image back into the chat with this:

```
Check this image against my rules and answer each with pass or fail:
1. flat front on, no vanishing point
2. one image, not a grid
3. no text, watermark or signature
4. sharp across the whole frame
5. street level walls blank
6. left and right edges not cutting anything in half
7. no people or vehicles
8. looks like Melbourne
List every fail, then regenerate fixing only those.
```

## Naming and sending

Name each file with the code from the list (`bg0`, `cl1`, `carriage_hitachi` and so on). Zip them and send the zip.
