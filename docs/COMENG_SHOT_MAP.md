# ALL CITY: Comeng insides, shot map and art requests

Build sadeno-36. This is what the game does with the Comeng shots and what to re-render next.

## What arrived

- **01 to 06** are real full size renders. They are sharp and they are in the game as they came.
- **07 to 50** are not full renders. Each file is a panel cut from its batch board and blown up to 1672 x 941. Eleven of them (07, 08, 09, 10, 19 and 25 to 30) were cut across the next panel, so they carry a white line and a slice of another shot.
- For those 44 the game uses the clean panel from the board, enlarged four times. They read well on a phone and go soft on anything bigger.
- **The carriage changes between batches.** Batch 01 is a Comeng: cream panels, stainless doors, bench seats along the walls. Batch 03 is a different train with grey walls and a different seat layout. Turning from the doors to face down the carriage is the one place the player can see the join.

## Update, 29 Nov: the heat renders landed

`ALLCITY_COMENG_HEAT_CURRENT` brought 12 full size renders of the aisle in the right carriage. Seven are in the game from sadeno-36 and the view down the carriage now fills the screen.

| shot in the game | came from |
|---|---|
| `21_heat_00_empty` | heat_current_04 |
| `22_heat_20_distant_passenger` | heat_current_10 |
| `23_heat_35_phone_passenger` | heat_current_05 |
| `25_heat_55_standing_witness` | heat_current_08 |
| `25b_heat_station_crowd` (new, a platform with three on) | heat_current_11 |
| `26_heat_65_two_passengers` | heat_current_01 |
| `27_heat_75_glance` | heat_current_07 |

Spares, not used: 02, 03, 06, 09 and 12.

Still missing from Request A:

- **28, 29 and 30.** The woman turning, staring and the caught close up. These are still the old strips from the other carriage, so the picture changes train when heat goes red.
- **24.** The man on his own, looking up. Shot 27 stands in, which makes the woman appear when he looks.
- **A locked camera.** Every one of the 12 was shot from a slightly different spot, so the view shifts when someone boards or looks up. The game softens it with a quick fade.

## Update, 29 Nov (later): batch A and the render sheet

`ALLCITY_COMENG_FULL_RES_REAL_RENDERS_BATCH_A` brought 13 files named `fullres_01` to `fullres_13`. One is a contact sheet. Two have tags on the walls. Ten are more aisle views, each from a new camera spot and none with anyone looking at the camera. Nothing from it went into the game.

Requests A to D below are now on the render sheet (`RENDER_SHEET.md`, batches 8 and 15 to 19) as one message per shot. Request A changed: all ten heat frames are redone as edits of `21_heat_00_empty`, so the camera is locked by the method and not by asking.

## How the game uses them

35 of the 50 shots are in. Shot numbers and file names are kept, so a re-render drops in under the same name with no change to the game logic.

| shots | job in the game |
|---|---|
| 03 | Facing the doors. Six tag spots and the lean out are picked from here. |
| 05 | Facing the cab end. Two quiet tag spots. Heat drops fastest here. |
| 21 to 30 | Facing down the carriage, and the strip over your shoulder. The game picks the frame from how many people are on and who is looking. |
| 11 to 20 | The close up for each tag spot. The game writes the tag onto the blank part of the surface. |
| 31, 32, 33, 35 to 40 | The lean out. 31 doorway, 32 going out, 33 tagging, 35 to 39 the stanchion coming, 40 back inside. |
| 41 | First two rides open on it. |
| 30, 39, 46, 49, 50 | End cards: caught, hit, car killed, got one on the outside, a good run. |

Not used yet: 01, 02, 04, 06, 07, 08, 09, 10, 34, 42, 43, 44, 45, 47, 48.

## Rules for every re-render

- One image per file. Full size 16:9 landscape. Never cut from a board.
- The same carriage as shots 03 and 05: cream panels, scratched stainless sliding doors with rounded windows, yellow poles and hanging grips, blue patterned bench seats, dark speckled floor, fluorescent tubes.
- Night and recent rain outside. Water on the glass.
- No text, no interface and no meters in the picture. The game draws those.
- No tags on any surface the game writes on.
- Same file name as the shot it replaces.

## Request A: the heat frames, 21 to 30

Mostly done, see the update above. What is left is 24, 28, 29 and 30, and ideally all ten from one locked camera. Use `heat_current_01` as the camera and carriage reference.

**Camera, locked for all ten.** First person, standing in the door area of the rear car, facing down the carriage away from the cab. Eye height. 16:9. Nothing moves between frames except the people.

**Must stay in every frame.** A large blank cream wall panel in the left foreground (the game tags it). The end of a bench seat with bare wall under it, lower left (the game tags that too). Yellow poles. Side doors on the right. The end door at the far end of the aisle.

**The same two people throughout.** A man in a beanie and a dark jacket, seated left at mid distance with a phone. A woman in a dark hooded jacket with headphones, seated right and nearer the camera.

| file | HEAT | what changes |
|---|---|---|
| `21_heat_00_empty` | 0 | Nobody on. |
| `22_heat_20_distant_passenger` | 20 | One person seated at the far end, head down. |
| `23_heat_35_phone_passenger` | 35 | The man at mid distance, head down at his phone. |
| `24_heat_45_shift` | 45 | The same man, head up and turned toward the camera. |
| `25_heat_55_standing_witness` | 55 | Stopped at a platform. The man seated. A third person standing at the open doors, getting on. |
| `26_heat_65_two_passengers` | 65 | The man and the woman, both heads down. |
| `27_heat_75_glance` | 75 | The woman looking up at the camera. The man still head down. |
| `28_heat_85_turning` | 85 | The woman turned in her seat toward the camera. |
| `29_heat_redline` | red | The woman staring straight at the camera, hard. |
| `30_caught_witness` | caught | The woman's face close and straight on. This one may move the camera. |

## Request B: the tag close ups, 11 to 20

**Camera.** First person at arm's length from the surface. The right hand holding a chisel tip marker sits in the lower right. 16:9.

**The rule that matters.** The middle and left of the surface is blank, clean and evenly lit, because the game writes the tag there. No existing tags or heavy scratching on it.

**State.** All HEAT. 15 and 19 are the exposed ones.

| file | surface | must stay visible |
|---|---|---|
| `11_tag_cab_side_panel` | cream panel beside the cab door | the cab door window with instrument glow, at the right |
| `12_tag_window_door_panel` | pillar between a side window and the doors | side window left, door glass and yellow grab rail right |
| `13_tag_lower_window_panel` | wall under a side window, near the floor | the window sill above, the floor below |
| `14_tag_stainless_door` | both door leaves | rounded windows, centre seam, the lower half of the leaves blank |
| `15_tag_header_panel` | panel above the doors, looking up | the fluorescent tube above, the top of a window below |
| `16_tag_cab_bulkhead` | bulkhead left of the cab door | the vent grille at the top, the cab door at the right |
| `17_tag_low_behind_seat` | wall under the bench at floor level | the seat base and a seat leg |
| `18_tag_between_windows` | panel between two side windows | both window corners, the seat backs below |
| `19_tag_emergency_panel_risk` | the emergency button plate | the red button, a yellow pole at the left, blank panel under the plate |
| `20_tag_hero_pov` | one large blank wall panel | a door edge at the left, a yellow pole at the right |

## Request C: the lean out, 31 to 40

They came as portrait panels. The game needs them 16:9 landscape so the outside fills the screen.

**Camera.** First person at the open side door of the moving train. For 32 to 39 the camera is outside the door line, looking along the side of the train.

**Must stay visible.** The blue upper band and the fluted stainless lower side of the Comeng. Lit windows. Overhead wire stanchions. Wet ballast and rails.

| file | DANGER, roughly | what it shows |
|---|---|---|
| `31_doorway_safe_inside` | 0 | Inside at the open doorway. Yellow grab handle. Night going past. |
| `32_lean_out_start` | 10 | A sleeve on the door edge. The side of the train running away from the camera. |
| `33_exterior_tag_start` | 20 | A gloved hand and a white paint marker on the fluted side, below the windows. |
| `35_exterior_tag_forward` | 35 | Looking forward along the train. A stanchion a long way off. |
| `36_danger_40` | 40 | The stanchion and trackside cabinets at mid distance. |
| `37_danger_65` | 65 | The stanchion close. |
| `38_danger_80` | 80 | The stanchion very close, streaked with speed. |
| `39_danger_release_now` | red | The stanchion fills the frame. |
| `40_jump_back_inside` | 0 | Back inside, looking at the doorway and the grab handle. |

## Request D: only if the rest comes back well

Full size versions of 41, 46, 49 and 50. They are strips today and sit in a band across the screen.
