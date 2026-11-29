#!/usr/bin/env python3
"""Builds the ALL CITY render sheet: one self contained ChatGPT message per shot.

    python3 tools/render_sheet.py OUT_DIR

Reads the shot rows from docs/RENDER_BRIEF_2.md (so there is one copy of them)
and writes OUT_DIR/sheet.json (the page's data) and OUT_DIR/RENDER_SHEET.md.
The page itself is tools/render_sheet_page.html.

Why it is built this way: ChatGPT ignored rules that lived in a long file. It
returned boards cut into panels, moved the camera between frames and renamed
everything. So nothing here depends on it reading a file or remembering a rule.
Every message carries its own rules, sequences are edits of one locked picture
and the files are sorted on our side when they land.
"""
import json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
BRIEF = os.path.join(HERE, '..', 'docs', 'RENDER_BRIEF_2.md')

# ---------------------------------------------------------------- shared lines
ONE = ("Make exactly ONE picture: a single image that fills the whole frame. Not a grid, not a contact "
       "sheet, not a board, not panels, not several options, not a before and after. No border.")
TOOL = "Use the image tool directly. Never use code to crop, resize, upscale, sharpen or join pictures."
SIZE_WIDE = "SIZE: 16:9 landscape, the largest size and the highest quality you can make. " + TOOL
SIZE_SQ = "SIZE: square, the largest size and the highest quality you can make. " + TOOL
NOQ = ("Give the image tool this whole message, section by section. Do not shorten it, summarise it or leave a section out. "
       "Do not ask me questions and do not offer variations. If something is unclear, make your best version.")

META = {}

def done(sid):
    return "After the picture, reply with only this line: SHOT %s done" % sid

def card(sid, *blocks):
    body = ["SHOT %s. %s" % (sid, ONE)] + [b for b in blocks if b] + [NOQ, done(sid)]
    return "\n\n".join(body)

RULES = ("How this chat works:\n"
         "- I send one shot per message. Each message is complete. Follow it exactly.\n"
         "- One picture per message. Never a grid, a contact sheet or a board.\n"
         "- " + TOOL + "\n"
         "- Do not ask me questions. Do not offer variations.\n\n"
         "Do not make any picture for this message. No title card, no preview, no sample. Reply in words with only the word READY.")

ZIP = ("Make one zip file of every picture you made in this chat and give me the download link.\n\n"
       "Rules:\n"
       "- The original files exactly as you generated them. Do not resize, crop, upscale, sharpen, convert or recompress anything.\n"
       "- No contact sheet, no board, no preview, no montage and no extra files.\n"
       "- Name each file with its SHOT name, for example bg7.png.\n"
       "- If you made a shot more than once, include only the last one.\n"
       "- Under the link, list every file name with its pixel size.")

# ---------------------------------------------------------------- the look
LOOK_NIGHT = ("LOOK: a frame from a big budget crime film shot on location at 2 am, straight after heavy rain. "
              "It is a real photograph. Not a painting, not an illustration, not a 3D render. Striking and moody, never a plain record shot. "
              "Deep clean blacks. Warm sodium orange pools of light against cold blue and teal shadow. "
              "One small accent of coloured light from a source outside the frame (a red rail signal, a green traffic light or a pink neon) bleeding across the wet ground. "
              "Low storm cloud lit from below by the city glow. The wet ground is black glass with long sharp reflections. "
              "Thin mist only in the far distance behind the buildings, so the skyline glows in layers. "
              "Real age on every surface: chipped brick, water stains, rust runs, patched render. "
              "Pin sharp from the ground to the roofline. No blur, no depth of field, no film grain, no vignette, no lens flare.")

LOOK_STILL = ("LOOK: a frame from a big budget crime film shot on location in Melbourne at 2 am. It is a real photograph. "
              "Not a painting, not an illustration, not a 3D render. Striking and moody. Deep clean blacks. Warm sodium orange light against cold blue and teal shadow. "
              "Outdoors the ground is wet with long reflections and the cloud is low and lit from below by the city. Real age on every surface. "
              "Sharp where the eye lands. No film grain, no vignette, no lens flare.")

MELB = ("PLACE CHECK: it must look like that real part of Melbourne. Red brick, rendered concrete, bluestone, corrugated iron, "
        "roller shutters, cast iron verandahs, tram and train overhead wires, paling fences, gum trees, plane trees. Left hand traffic. "
        "Nothing American: no yellow cabs, no fire escapes, no brownstones, no US road signs, no fire hydrants.")

# ---------------------------------------------------------------- backdrops
TYPES = {
    'street': dict(
        wall='buildings', ground='footpath', middle='the shopfronts and walls',
        below='the footpath, then wet road',
        gen='A strip of closed suburban shops at night: shutters down, verandahs or awnings above, one or two street lights. One shop window may be lit.',
        surf='bare brick, plain rendered wall or closed roller shutters', ref='A',
        cover=['a recessed shop doorway set back into the wall, at least one door wide and nearly black inside',
               'the mouth of a laneway between two buildings, two doors wide and the full height of the wall. It is a black opening and nothing inside it can be seen',
               'a loading dock recess with its roller shutter half up, nearly black inside']),
    'lineside': dict(
        wall='wall', ground='walking strip', middle='one long retaining wall',
        below='a narrow walking strip, then rails and wet ballast',
        gen='A long retaining wall beside the railway, with a fence or handrail along its top, overhead wires and one stanchion.',
        surf='bare concrete, brick or bluestone', ref='C',
        cover=['an arched drainage culvert at ground level, big enough to crouch in and nearly black inside',
               'a recessed steel door set deep into the wall, in heavy shadow',
               'a wide buttress standing out from the wall with a deep black gap behind it']),
    'rooftop': dict(
        wall='wall', ground='roof deck', middle='one large blank plant room wall, with a low parapet beside and behind it',
        below='wet roof deck',
        gen='A flat roof deck with one large blank plant room or lift motor room wall. A low parapet, then the skyline.',
        surf='plain rendered or painted wall', ref='B',
        cover=['an open stairwell doorway, one door wide and nearly black inside',
               'a narrow gap between the plant room and a second smaller structure, nearly black inside',
               'a row of large air conditioning units standing on the deck beside the wall, tall enough to crouch behind']),
    'freeway': dict(
        wall='wall', ground='service strip', middle='the concrete wall or abutment',
        below='a gravel service strip, then the wet edge of the road',
        gen='A concrete abutment or sound wall beside or under a freeway overpass. No vehicles.',
        surf='plain concrete', ref='C',
        cover=['the dark gap between two bridge piers, nearly black inside',
               'an emergency phone bay recessed into the wall, in heavy shadow',
               'a large round drainage pipe outlet at ground level, big enough to crouch in and nearly black inside']),
}
PAIRS = [(0, 1), (1, 2), (2, 0), (1, 0), (2, 1), (0, 2)]
STREET_PAIRS = [(1, 0), (2, 1), (0, 1), (1, 2)]   # index 1 is the laneway: every street has one

def cap(s):
    s = s.strip()
    return s[:1].upper() + s[1:]

SIGN_YES = 'One green freeway direction sign reading "%s" in white letters.'
SIGN_NO = 'No road signs.'
TEXT_YES = 'The only readable text in the picture is the sign "%s".'
TEXT_NO = 'No readable text anywhere.'

def plain_roof(scene):
    s = scene.strip().rstrip('.').lower()
    return s.startswith('a flat roof deck with one large blank') or s == 'flat roof, one blank wall'

def backdrop(row, n, slots=False):
    t = TYPES[row['type']]
    pairs = STREET_PAIRS if row['type'] == 'street' else PAIRS
    a, b = pairs[n % len(pairs)]
    sign = row.get('sign')
    if slots:
        here = ' Here: [SCENE].' + (' [SIGN LINE]' if row['type'] == 'freeway' else '')
        text_rule, hl, hr, sky = '[TEXT RULE]', '[HIDE LEFT]', '[HIDE RIGHT]', '[SKYLINE]'
    else:
        scene = row['scene'].strip().rstrip('.')
        here = '' if plain_roof(scene) else ' Here: %s.' % scene
        if row['type'] == 'freeway':
            here += ' ' + ((SIGN_YES % sign) if sign else SIGN_NO)
        text_rule = (TEXT_YES % sign) if sign else TEXT_NO
        hl, hr, sky = t['cover'][a], t['cover'][b], cap(row['skyline']).rstrip('.')
        META[row['id']] = dict(kind='backdrop', type=row['type'], row=row, a=a, b=b)
    return card(
        row['id'],
        "WHAT: a backdrop for a 2D side scrolling game. The place is %s, Melbourne, Australia. Full night, straight after heavy rain." % row['place'],
        "CAMERA: dead flat and front on, like an architect's elevation drawing. The camera is square to the %s. Every horizontal line is perfectly level. "
        "No vanishing point. No road, street or track running away from the camera. No three quarter angle. "
        "If a reference picture was attached at the start of this chat, match its camera and finish only. Never copy its buildings." % t['wall'],
        "LAYOUT, top to bottom:\n"
        "1. Top third: storm cloud and the skyline.\n"
        "2. Middle: %s.\n"
        "3. The ground line is dead level across the full width, 80 percent of the way down the picture. It is where the %s meets the %s.\n"
        "4. Below the ground line: %s." % (t['middle'], t['wall'], t['ground'], t['below']),
        "SCENE: %s%s" % (t['gen'], here),
        "SKYLINE: %s. This sits behind the top of the %s, in the top third, lit the way it is at night. It never overlaps the %s. "
        "Behind the top of the %s there are three layers of depth: near roofs, trees and wires, then dark shapes in the middle distance, then the landmark against the lit cloud."
        % (sky, t['wall'], t['wall'], t['wall']),
        "BLANK WALL: at least 45 percent of the width is blank paintable surface at ground level: %s. Clean and lit from above. "
        "No signs, windows, pipes, bins, lights or plants in front of it. The game paints its own graffiti there." % t['surf'],
        "HIDING PLACES: exactly two, at ground level, reached by walking along the %s. In the left half: %s. In the right half: %s. "
        "Neither is within 8 percent of the left or right edge. Neither sits in the middle of a blank wall." % (t['ground'], hl, hr),
        "SCALE: a standard door is 15 percent of the picture height. Everything keeps that scale.",
        "EDGES: the far left and far right 5 percent are plain continuing wall and sky with nothing cut in half, because the game repeats this picture side by side.",
        LOOK_NIGHT, MELB,
        "NEVER: no people, no animals, no vehicles. No graffiti, tags, stickers or posters. No shop names, brand names, captions, watermarks or signatures. " + text_rule,
        SIZE_WIDE)

START_BACKDROP = ("I am making background art for a 2D game set in Melbourne at night. This chat is for one batch.\n\n"
                  "The picture attached to this message is a finished backdrop from the game. Use it for five things only: the dead flat front on camera, "
                  "where the ground line sits, the sharpness, the night lighting and the finish. Never copy its buildings or its skyline. Every shot is a different place.\n\n" + RULES)

START_PLAIN = "I am making art for a 2D game set in Melbourne at night. This chat is for one batch.\n\n" + RULES

# ---------------------------------------------------------------- props
def prop(sid, obj):
    META[sid] = dict(kind='prop', obj=obj)
    return card(
        sid,
        "WHAT: one object for a 2D game. It gets cut out of the picture later. The only thing in the picture is: %s." % obj.rstrip('.'),
        "CAMERA: dead flat from the side at standing eye height, as if seen from across the road. No tilt, no three quarter angle, no view from above.",
        "FRAME: the whole object is inside the frame with a clear margin on every side. It fills about 80 percent of the frame. Nothing is cut off.",
        "BACKGROUND: one flat solid colour, pure magenta #FF00FF, edge to edge. No gradient, no floor, no ground line, no shadow, "
        "no reflection under the object and no checkerboard pattern. The magenta does not tint the object and does not reflect in it.",
        "LIGHT: night. Warm sodium orange light from the upper left, cold blue fill from the right. The object is wet from rain and a bit grimy, with real wear.",
        "LOOK: a real photograph, not an illustration and not a 3D render. Pin sharp over the whole object. No blur, no film grain, no vignette.",
        "NEVER: no second object, no people, no scenery. No logos, brand names, number plates, stickers or graffiti. No readable text"
        + (" except the word POLICE on the side." if 'POLICE' in obj else "."),
        SIZE_SQ)

PROP_BATCHES = [
    ('Bins and street junk', ['prop_bin_red', 'prop_bin_yellow', 'prop_bin_green', 'prop_skip', 'prop_charity_bin', 'prop_trolley']),
    ('Parked cars and street furniture', ['prop_car_sedan', 'prop_car_ute', 'prop_car_hatch', 'prop_van_white', 'prop_bus_shelter', 'prop_phone_box']),
    ('Stacks and rail gear', ['prop_crates', 'prop_pallets', 'prop_relay_box', 'prop_sleepers', 'prop_cable_drum', 'prop_buffer_stop']),
    ('Roof gear, road gear and the divvy van', ['prop_ac_unit', 'prop_water_tank', 'prop_jersey_barrier', 'prop_drums', 'prop_divvy_van']),
]

# ---------------------------------------------------------------- carriages
def carriage(sid, fleet, detail):
    META[sid] = dict(kind='carriage', fleet=fleet, detail=detail)
    return card(
        sid,
        "WHAT: one Melbourne %s train carriage for a 2D game. %s. If you can look up photos of the real train, match it." % (fleet, cap(detail).rstrip('.')),
        "CAMERA: dead flat side elevation, square on to the side of the train. Both ends are the same height. No perspective at all. "
        "If a reference picture was attached at the start of this chat, match its camera, framing, rail height and light. Draw this train, not the one in the reference.",
        "FRAME: exactly one carriage. Both ends are inside the frame with a small gap and the coupler showing at each edge. "
        "The carriage fills about 90 percent of the picture width. The rails are 75 percent of the way down.",
        "DETAIL: the body panel between the roof line and the skirt is pin sharp. I can count the fluting lines and see the rivets and the door rubbers.",
        "UNDER THE TRAIN: a clear dark gap between the bogies, down to the rails, big enough for a person to crawl into.",
        "SCENE: stabled in a rail yard at night after rain. Wet ballast, overhead wires and one yard light behind. Deep blacks, sodium orange light against cold blue shadow.",
        "NEVER: no people. No graffiti and no dirt streaks over the panels. No logos, no numbers, no readable text. No motion blur.",
        SIZE_WIDE)

START_CARRIAGE = ("I am making art for a 2D game set in Melbourne at night. This chat is for one batch.\n\n"
                  "The picture attached to this message is a finished train carriage from the game. Use it for the camera, the framing, the rail height, "
                  "the lighting and the finish only. Every shot is a different train.\n\n" + RULES)

# ---------------------------------------------------------------- story stills
def still(sid, scene):
    META[sid] = dict(kind='still', scene=scene)
    return card(
        sid,
        "WHAT: a story still for a game set in Melbourne at night.",
        "SCENE: %s" % scene.strip(),
        "PEOPLE: any person is seen from behind, in silhouette or cropped at the shoulders. Never a face in focus.",
        LOOK_STILL,
        "NEVER: no captions, watermarks or signatures. No brand names or logos. No number plates. No readable text unless the scene asks for it.",
        SIZE_WIDE)

# ---------------------------------------------------------------- the Comeng
CAR = ("an old Melbourne Comeng suburban train: cream wall panels, scratched stainless steel sliding doors with rounded windows, "
       "yellow poles and hanging grips, blue patterned fabric seats, a dark speckled floor and fluorescent tubes. Night and rain outside the glass")
MAN = "a man in his thirties in a dark beanie, a dark work jacket and dark pants"
MAN_SEAT = "sitting on the left side of the aisle about halfway down the carriage, facing the camera"
WOMAN = "a woman in her twenties with dark hair tied back, black over ear headphones, a black hooded puffer jacket and black pants"
WOMAN_SEAT = "sitting on the blue bench against the right wall, just before the steel doors, her body angled toward the aisle"

FROM_EMPTY = "EDIT, do not redraw. Start from THE EMPTY CARRIAGE: the first photo attached in this chat."
FROM_LAST = "EDIT, do not redraw. Start from the most recent picture in this chat: the one just above this message."
KEEP = ("KEEP EXACTLY AS IT IS: the camera position, the framing, the picture size, the carriage and every panel, pole, seat, door, window, "
        "light and reflection. Nothing moves. Nothing is restyled. Nothing else is added.")
KEEP_DOORS = ("KEEP EXACTLY AS IT IS: the camera position, the framing, the picture size, the carriage and every panel, pole, seat, window, "
              "light and reflection. Only the doors on the right and what is said above may change.")
CLEAR = ("KEEP CLEAR: nobody and nothing new in the left third of the picture. The big cream wall panel and the seat in the bottom left corner "
         "stay empty and untouched.")
NEVER_IN = "NEVER: no text, captions, meters or interface. No graffiti, tags or stickers. No extra people."

def heat(sid, head, change, keep=KEEP):
    META[sid] = dict(kind='edit', frm='EMPTY' if head is FROM_EMPTY else 'LAST', change=change, doors=keep is KEEP_DOORS)
    return card(sid, head, "CHANGE ONLY THIS: " + change, keep, CLEAR, NEVER_IN,
                "SIZE: the same 16:9 size as the picture you started from. " + TOOL)

HEAT = [
    ('22_heat_20_distant_passenger', 'One person at the far end, head down. Nothing else changes.',
     heat('22_heat_20_distant_passenger', FROM_EMPTY,
          "add one passenger. A person in a grey hoodie sitting at the far end of the carriage near the end door, head down. Very small in the frame.")),
    ('23_heat_35_phone_passenger', 'The man halfway down on the left, head down at his phone.',
     heat('23_heat_35_phone_passenger', FROM_EMPTY,
          "add one passenger. He is %s, %s. His head is down and he is looking at the phone in his hands." % (MAN, MAN_SEAT))),
    ('26_heat_65_two_passengers', 'The same man plus the woman on the right bench. Both heads down.',
     heat('26_heat_65_two_passengers', FROM_LAST,
          "add a second passenger. The man does not change. The new passenger is %s, %s. Her head is down and she is looking at the phone in her lap." % (WOMAN, WOMAN_SEAT))),
    ('27_heat_75_glance', 'The woman has looked up at you. The man has not moved.',
     heat('27_heat_75_glance', FROM_LAST,
          "the woman has lifted her head and is looking straight at the camera. Calm and curious. Nothing else about her changes. The man does not change.")),
    ('28_heat_85_turning', 'The woman has turned toward you, frowning, one headphone off.',
     heat('28_heat_85_turning', FROM_LAST,
          "the woman has turned her shoulders and her head toward the camera and is frowning at it. One hand has pulled a headphone cup off her ear. The man does not change.")),
    ('29_heat_redline', 'The woman is staring hard at you and about to stand.',
     heat('29_heat_redline', FROM_LAST,
          "the woman is staring straight into the camera, hard and angry, leaning forward in her seat and about to stand. The man does not change.")),
    ('30_caught_witness', 'Her face close up, furious, reaching for the red button. The camera may move for this one.',
     card('30_caught_witness',
          "WHAT: the moment the witness catches me. This is the one shot in this chat where the camera moves.",
          "SUBJECT: the same woman as in the most recent picture in this chat, with the same face, hair, headphones and jacket. Her face is close to the camera "
          "and straight on, filling the right half of the frame. She is furious and mid shout. One arm reaches up toward a red emergency button on the wall.",
          "BEHIND HER: the same carriage as THE EMPTY CARRIAGE, running away down the left half of the frame.",
          "LOOK: a real photograph. Hard fluorescent light from above. Her eyes are pin sharp.",
          NEVER_IN, SIZE_WIDE)),
    ('24_heat_45_shift', 'Back to the man on his own. This time his head is up and he is looking at you.',
     heat('24_heat_45_shift', FROM_EMPTY,
          "add one passenger. He is the same man as in the earlier pictures in this chat: %s, %s. His head is up and he is looking straight at the camera. His phone is lowered." % (MAN, MAN_SEAT))),
    ('25_heat_55_standing_witness', 'The train has stopped. Doors open on the right and someone is stepping on. The man is still looking up.',
     heat('25_heat_55_standing_witness', FROM_LAST,
          "the train has stopped at a station. The steel doors on the right are open. Outside them is a lit wet platform at night. "
          "One new person in a dark rain jacket with the hood up is stepping in through the open doors, seen from the side. The man does not change.", KEEP_DOORS)),
    ('25b_heat_station_crowd', 'Same station stop with the woman added on the right bench, looking at you.',
     heat('25b_heat_station_crowd', FROM_LAST,
          "add the woman from the earlier pictures in this chat. She is %s, %s. Her head is up and she is looking at the camera. "
          "The doors stay open. The platform, the man and the person at the doors do not change." % (WOMAN, WOMAN_SEAT))),
]

START_HEAT = ("The photo attached to this message is the inside of an empty train carriage. I will call it THE EMPTY CARRIAGE.\n\n"
              "Every shot in this chat is an EDIT of a picture. It is never a new drawing. The camera never moves. The carriage never changes. Only the people change.\n\n" + RULES)

START_INSIDE = ("The photo attached to this message is the train carriage that every shot in this chat happens in. I will call it THE EMPTY CARRIAGE. "
                "Match its materials and colours exactly: cream wall panels, scratched stainless steel doors with rounded windows, yellow poles, "
                "blue patterned seats, a dark speckled floor and fluorescent tubes.\n\n" + RULES)

def closeup(sid, surface, must, cam='Eye level.'):
    META[sid] = dict(kind='close', surface=surface, must=must, cam=cam)
    return card(
        sid,
        "WHAT: a first person view inside %s. I am standing at arm's length from %s, about to write on it with a marker." % (CAR, surface),
        "CAMERA: first person. %s Square on to the surface. The surface fills most of the frame." % cam,
        "MY HAND: my right hand comes in from the bottom right corner holding a fat black chisel tip marker with the cap off. "
        "The nib points at the surface and has not touched it yet. Dark jacket sleeve. The hand stays inside the bottom right quarter of the frame.",
        "BLANK AREA: the middle and the left of the surface are blank, clean and evenly lit. No tags, no marker lines, no stickers and no heavy scratches. The game writes the tag there.",
        "MUST BE IN THE PICTURE: %s." % must,
        "SAME CARRIAGE: it is the carriage in the photo attached at the start of this chat.",
        "LOOK: a real photograph. Hard fluorescent light from above, warm orange lights and rain outside the glass. Pin sharp on the surface. No blur, no film grain, no vignette.",
        "NEVER: no people except my hand. No text, no signs with readable words, no captions, meters or interface. No graffiti or tags anywhere.",
        SIZE_WIDE)

CLOSE = [
    ('11_tag_cab_side_panel', 'the cream panel beside the cab door', 'the cab door window with the glow of the instruments, at the right edge', 'Eye level.'),
    ('12_tag_window_door_panel', 'the cream pillar between a side window and the doors', 'the side window on the left, door glass and a yellow grab rail on the right', 'Eye level.'),
    ('13_tag_lower_window_panel', 'the wall under a side window, near the floor', 'the window sill above and the floor below', 'Crouched, looking slightly down.'),
    ('14_tag_stainless_door', 'both stainless steel door leaves', 'the two rounded door windows and the centre seam. The lower half of both leaves is the blank area', 'Eye level.'),
    ('15_tag_header_panel', 'the panel above the doors', 'the fluorescent tube above and the top of a window below', 'Looking up at about 30 degrees.'),
    ('16_tag_cab_bulkhead', 'the bulkhead to the left of the cab door', 'the vent grille at the top and the cab door at the right edge', 'Eye level.'),
    ('17_tag_low_behind_seat', 'the wall under the bench seat at floor level', 'the seat base above and one steel seat leg', 'Crouched right down at floor level.'),
    ('18_tag_between_windows', 'the cream panel between two side windows', 'a corner of each window and the tops of the seat backs below', 'Eye level.'),
    ('19_tag_emergency_panel_risk', 'the emergency button plate on the wall', 'the red button on its steel plate, a yellow pole at the left edge and blank cream panel under the plate. No words on the plate', 'Eye level.'),
    ('20_tag_hero_pov', 'one large blank cream wall panel', 'a door edge at the left and a yellow pole at the right', 'Eye level.'),
]

OUTSIDE = ("THE TRAIN OUTSIDE: an old Melbourne Comeng suburban train. Fluted stainless steel lower side, a dark blue band along the window line and lit windows. "
           "No logos, no numbers, no text.")
LOOK_LEAN = ("LOOK: a real photograph at night after rain. Sodium orange lights in the distance, deep blacks, wet steel. "
             "Speed blur on the ground and on anything close to the track is right for this shot. The side of the train stays sharp. No film grain, no vignette.")
NEVER_OUT = "NEVER: no people in view except my own arm. No graffiti or tags anywhere. No text, signs with readable words, captions, meters or interface."

def lean(sid, *blocks):
    META[sid] = dict(kind='lean', blocks=list(blocks))
    return card(sid, *(list(blocks) + [OUTSIDE, LOOK_LEAN, NEVER_OUT, SIZE_WIDE]))

LEAN_A = [
    ('31_doorway_safe_inside', 'Inside at the open doorway. Carriage on the left third and the night going past on the right.',
     lean('31_doorway_safe_inside',
          "WHAT: first person, standing inside the moving train at the open side doorway at night.",
          "FRAME: the left third is the inside of the carriage: cream panel, a vertical yellow grab handle and fluorescent light. "
          "The right two thirds are the open doorway: wet rails and ballast sliding past, overhead wire stanchions and distant orange lights.")),
    ('32_lean_out_start', 'Leaning out. The side of the train runs away on the left. Your sleeve is in the bottom left.',
     lean('32_lean_out_start',
          "WHAT: first person, leaning out of the open doorway of the moving train at night, looking along the outside of the train.",
          "FRAME: the side of the train fills the left half of the frame and runs away to a vanishing point. The right half is wet rails, ballast and the dark. "
          "My arm in a dark sleeve grips the door edge in the bottom left corner.")),
    ('33_exterior_tag_start', 'Gloved hand and a white paint marker on bare fluted steel. No paint on the train yet.',
     lean('33_exterior_tag_start',
          "WHAT: first person, leaning out of the moving train at night with a paint marker against the outside of the carriage.",
          "FRAME: the side of the train fills the frame, seen close and at a shallow angle. My gloved right hand comes in from the right holding a fat white paint marker "
          "against the fluted steel just below the window line.",
          "BLANK AREA: the steel in the middle and the left of the frame is clean and bare. No paint on it yet. The game draws the tag.")),
    ('40_jump_back_inside', 'Back inside. The doorway is on the left third and the yellow handle is close on the right.',
     lean('40_jump_back_inside',
          "WHAT: first person, just pulled back inside the moving train from the open doorway at night.",
          "FRAME: the left third is the open doorway with the night rushing past. The right two thirds are the inside of the carriage: "
          "a yellow grab handle close to the camera, cream panels and a blue seat under fluorescent light.")),
]

def danger(sid, change):
    META[sid] = dict(kind='danger', change=change)
    return card(sid, FROM_LAST,
                "CHANGE ONLY THIS: the same view a moment later. The train has moved forward, so " + change,
                "KEEP EXACTLY AS IT IS: the camera position, the framing, the picture size, the side of the train and the track. Only the stanchion and the cabinets get closer.",
                NEVER_OUT, "SIZE: the same 16:9 size as the picture you started from. " + TOOL)

LEAN_B = [
    ('35_exterior_tag_forward', 'Looking forward along the train. One stanchion a long way off.',
     lean('35_exterior_tag_forward',
          "WHAT: first person, leaning out of the open doorway of the moving train at night, looking forward in the direction of travel. "
          "This picture starts a sequence, so the camera in it is locked.",
          "FRAME: the side of the train fills the right fifth of the frame and runs away ahead to a vanishing point. "
          "The rest of the frame is the track ahead: wet rails, ballast streaked with speed and overhead wires.",
          "THE STANCHION: one steel overhead wire stanchion stands beside the track ahead, left of centre. It is a long way off and small. "
          "Grey trackside signal cabinets stand near its foot.")),
    ('36_danger_40', 'Same view. The stanchion and the cabinets are at mid distance.',
     danger('36_danger_40', "the stanchion and the cabinets are closer. The stanchion is now about a third of the frame height.")),
    ('37_danger_65', 'Same view. The stanchion is close.',
     danger('37_danger_65', "the stanchion is close. It is now about two thirds of the frame height.")),
    ('38_danger_80', 'Same view. The stanchion is very close and streaked with speed.',
     danger('38_danger_80', "the stanchion is very close. It is taller than the frame and streaked with speed.")),
    ('39_danger_release_now', 'The stanchion fills the frame. This is the hit.',
     danger('39_danger_release_now',
            "the stanchion is about to hit the camera. It fills almost the whole frame as a blur of steel and concrete. Only a sliver of the train shows at the right edge.")),
]

TAGS = "abstract marker scrawl with no readable words, no real names and no numbers"
CARDS = [
    ('41_lad_marker_closeup', 'A hooded lad grinning and holding up a marker. Opens the first rides.',
     card('41_lad_marker_closeup',
          "WHAT: a close portrait inside %s." % CAR,
          "SUBJECT: a lad in his early twenties in a dark hood with stubble and rain on his jacket. Half his face is in shadow. He is grinning at the camera "
          "and holding a fat black marker up beside his face. He sits in the centre and right of the frame. The left third is the carriage wall.",
          "SAME CARRIAGE: it is the carriage in the photo attached at the start of this chat.",
          "LOOK: a real photograph. Hard fluorescent light from above, a rain streaked window with orange lights behind him. His eyes are pin sharp.",
          "NEVER: no text, captions, logos or interface. No graffiti.", SIZE_WIDE)),
    ('46_crew_after_run', 'Three mates laughing on the seats with the wall behind them covered in tags.',
     card('46_crew_after_run',
          "WHAT: the crew after a good run, inside %s." % CAR,
          "SUBJECT: three mates in their twenties collapsed on a blue bench seat, laughing hard. Hoods and beanies, ink on their hands. "
          "The wall and the window behind them are covered in fresh black marker tags: %s." % TAGS,
          "SAME CARRIAGE: it is the carriage in the photo attached at the start of this chat.",
          "LOOK: a real photograph. Hard fluorescent light from above. Sharp on the faces.",
          "NEVER: no captions, logos or interface. No readable words in the tags.", SIZE_WIDE)),
    ('49_trackside_comeng_pass', 'From beside the tracks: the train going past with fresh tags along its side.',
     card('49_trackside_comeng_pass',
          "WHAT: seen from beside the tracks at night in the rain, a Comeng train passing from left to right.",
          OUTSIDE,
          "THE TAGS: fresh white and black tags run along the lower side of the train: %s." % TAGS,
          "SCENE: wet rails, overhead wires, a red signal in the distance. Nobody in shot.",
          "LOOK: a real photograph. Deep blacks, sodium orange light, long reflections on wet steel. A little speed blur on the train is fine.",
          "NEVER: no logos, captions or interface. No readable words anywhere.", SIZE_WIDE)),
    ('50_completion_hero', 'The same empty carriage with every surface covered in tags. Camera does not move.',
     card('50_completion_hero', FROM_EMPTY,
          "CHANGE ONLY THIS: every wall panel, door and window is now covered in fresh black marker tags: %s. Station lights show outside the windows." % TAGS,
          KEEP,
          "NEVER: no people. No captions, logos or interface. No readable words in the tags.",
          "SIZE: the same 16:9 size as the picture you started from. " + TOOL)),
]

# ---------------------------------------------------------------- characters (trial)
# The sprites in the game are comic drawings cut from strips of 20 poses.
# The trial renders one enemy the new way: one pose per picture, each pose an
# edit of the first so the person cannot change. Guards only ever use idle,
# walk and alerted, so six pictures replace a whole faction.
COP = ("a Victoria Police officer on night patrol: a solid man in his thirties in a dark navy uniform with long trousers and black boots, "
       "a dark navy equipment vest with the word POLICE in small white letters, and a navy cap with a blue and white chequered band. "
       "He carries a black torch in his right hand, switched on")

def char_base(sid, who, pose):
    return card(
        sid,
        "WHAT: one character for a 2D game. He gets cut out of the picture later. The only thing in the picture is one person: %s." % who,
        "POSE: %s" % pose,
        "CAMERA: dead flat from the side at standing eye height. He faces right, turned very slightly toward the camera so his chest and face can be read. No view from above.",
        "FRAME: the whole person is inside the frame, from the top of the cap to the soles of the boots, with a clear margin on every side. "
        "He is 80 percent of the frame height. The soles of his boots sit on one level line 90 percent of the way down the frame.",
        "BACKGROUND: one flat solid colour, pure magenta #FF00FF, edge to edge. No gradient, no floor, no ground line, no shadow under him and no checkerboard pattern. "
        "The magenta does not tint him and does not reflect on him.",
        "LIGHT: night. Warm sodium orange light from the upper left, cold blue fill from the right. Rain on his shoulders and cap.",
        "LOOK: a real photograph of a real person. Not a cartoon, not an illustration, not a 3D render. Pin sharp from head to boots. No blur, no film grain, no vignette.",
        "NEVER: no second person, no scenery, no ground. Nothing in his left hand. No logos, badges with words or number plates. No readable text except the word POLICE on the vest.",
        SIZE_SQ)

def char_pose(sid, base, change):
    META[sid] = dict(kind='pose', base=base, change=change)
    return card(
        sid,
        "EDIT, do not redraw. Start from the picture you made for SHOT %s. If you made it more than once, start from the last one." % base,
        "CHANGE ONLY THE POSE: " + change,
        "KEEP EXACTLY AS IT IS: the same man, the same face and build, the same uniform, vest, cap and torch. The same camera. He is the same size in the frame. "
        "The soles of his boots stay on the same level line. The same flat magenta background. The same light.",
        "NEVER: no second person, no scenery, no ground, no shadow under him. No readable text except the word POLICE on the vest.",
        "SIZE: the same square size as the picture you started from. " + TOOL)

CHARS = [
    ('cop_idle', 'The officer standing still, side on, facing right. Torch pointed at the ground.',
     char_base('cop_idle', COP, "standing still, weight on both feet, looking ahead. The torch points at the ground in front of him.")),
    ('cop_walk_1', 'Same man mid stride: right leg forward, heel down.',
     char_pose('cop_walk_1', 'cop_idle', "he is walking, caught mid stride. His right leg is forward with the heel touching down. His left leg is back on its toe. His arms swing the opposite way to his legs.")),
    ('cop_walk_2', 'Same man, legs passing: left leg lifting through.',
     char_pose('cop_walk_2', 'cop_idle', "he is walking, caught as his legs pass. His right leg is straight under him and takes his weight. His left knee is lifting through beside it. He is at his tallest.")),
    ('cop_walk_3', 'Same man mid stride the other way: left leg forward, heel down.',
     char_pose('cop_walk_3', 'cop_idle', "he is walking, caught mid stride. His left leg is forward with the heel touching down. His right leg is back on its toe. His arms swing the opposite way to his legs.")),
    ('cop_walk_4', 'Same man, legs passing: right leg lifting through.',
     char_pose('cop_walk_4', 'cop_idle', "he is walking, caught as his legs pass. His left leg is straight under him and takes his weight. His right knee is lifting through beside it. He is at his tallest.")),
    ('cop_alert', 'Same man, spotted you: leaning into a run, pointing, torch up, shouting.',
     char_pose('cop_alert', 'cop_idle', "he has spotted someone. He leans forward into a run with one knee driving up. His left arm is thrust straight out, pointing ahead. The torch is raised in his right hand. His mouth is open, shouting.")),
]

# ---------------------------------------------------------------- brief 2 rows
def rows_from_brief(path):
    """Pull every table row out of render brief 2, keyed by the section it sits in."""
    sec, sub, out = '', '', {}
    for line in open(path, encoding='utf-8'):
        s = line.strip()
        if s.startswith('### 2.5'): sec, sub = 'A', ''
        elif s.startswith('### 2.6'): sec, sub = 'B', ''
        elif s.startswith('### 2.7'): sec, sub = 'C', ''
        elif s.startswith('## PART 3'): sec, sub = 'props', ''
        elif s.startswith('## PART 4'): sec, sub = 'police', ''
        elif s.startswith('## PART 5'): sec, sub = 'skip', ''
        elif s.startswith('## PART 6'): sec, sub = 'carriages', ''
        elif s.startswith('## PART 7'): sec, sub = 'stills', ''
        elif s.startswith('## PART 8'): sec, sub = 'skip', ''
        elif s.startswith('**') and sec == 'B':
            sub = s.strip('*').lower()
        if s.startswith('| `') and sec not in ('', 'skip'):
            cells = [c.strip() for c in s.strip('|').split('|')]
            cells[0] = cells[0].strip('`')
            out.setdefault((sec, sub), []).append(cells)
    return out

def unq(s):
    s = s.strip()
    return None if s.lower() in ('', 'none') else s.strip('"')

def backdrop_rows(tables):
    rows = {'A': [], 'B': [], 'C': []}
    for c in tables[('A', '')]:
        rows['A'].append(dict(id=c[0], place=c[1], type=c[2], scene=c[3], skyline=c[4], sign=unq(c[5])))
    for c in tables[('B', 'streets')]:
        rows['B'].append(dict(id=c[0], place=c[1], type='street', scene=c[2], skyline=c[3]))
    for c in tables[('B', 'rooftops')]:
        rows['B'].append(dict(id=c[0], place=c[1], type='rooftop', scene='a flat roof deck with one large blank plant room wall', skyline=c[2]))
    for c in tables[('B', 'lineside')]:
        rows['B'].append(dict(id=c[0], place=c[1], type='lineside', scene=c[2], skyline=c[3]))
    for c in tables[('B', 'freeways')]:
        rows['B'].append(dict(id=c[0], place=c[1], type='freeway', scene=c[2], skyline=c[3], sign=unq(c[4])))
    for c in tables[('C', '')]:
        scene, sign = c[3], None
        m = re.search(r',\s*sign\s+"([^"]+)"', scene)
        if m:
            sign, scene = m.group(1), scene[:m.start()] + scene[m.end():]
        rows['C'].append(dict(id=c[0], place=c[1], type=c[2], scene=scene, skyline=c[4], sign=sign))
    return rows

def chunks(lst, n):
    """Split into runs of at most n, as even as possible."""
    k = -(-len(lst) // n)
    size = -(-len(lst) // k)
    return [lst[i:i + size] for i in range(0, len(lst), size)]

# ---------------------------------------------------------------- assemble
REF_NAMES = {'A': 'REF A street', 'B': 'REF B rooftop', 'C': 'REF C lineside', 'D': 'REF D carriage', 'E': 'REF E empty carriage'}

def build():
    tables = rows_from_brief(BRIEF)
    bd = backdrop_rows(tables)
    groups, counter = [], {t: 0 for t in TYPES}

    def backdrop_batches(rows, label):
        out = []
        for t in ('street', 'rooftop', 'lineside', 'freeway'):
            mine = [r for r in rows if r['type'] == t]
            parts = chunks(mine, 6) if mine else []
            for i, part in enumerate(parts):
                shots = []
                for r in part:
                    shots.append(dict(id=r['id'], hint="%s. Behind it: %s." % (r['place'], r['skyline'].rstrip('.')), text=backdrop(r, counter[t])))
                    counter[t] += 1
                name = {'street': 'Streets', 'rooftop': 'Rooftops', 'lineside': 'Lineside walls', 'freeway': 'Freeway walls'}[t]
                title = "%s, %s" % (name, label) + ("" if len(parts) == 1 else " (%d of %d)" % (i + 1, len(parts)))
                out.append(dict(title=title, ref=TYPES[t]['ref'], start=START_BACKDROP, shots=shots))
        return out

    groups.append(dict(title='Stand in backdrops', why='These 12 levels still borrow another line’s backdrop.', batches=backdrop_batches(bd['A'], 'stand ins')))

    objs = {c[0]: c[1] for c in tables[('props', '')] + tables[('police', '')]}
    pb = []
    for title, ids in PROP_BATCHES:
        pb.append(dict(title=title, ref=None, start=START_PLAIN,
                       shots=[dict(id=i, hint=cap(objs[i]).split('. ')[0].rstrip('.') + '. On flat magenta.', text=prop(i, objs[i])) for i in ids]))
    groups.append(dict(title='Cover props and the divvy van', why='Every hiding place and the police van are drawn by code until these land.', batches=pb))

    groups.append(dict(title='Train: who is watching', why='All ten heat frames redone as edits of one empty frame, so the camera cannot move.',
                       batches=[dict(title='Heat frames, one chat, in this order', ref='E', start=START_HEAT,
                                     note='Do all ten in one chat and in this order. Each one builds on the picture before it.',
                                     shots=[dict(id=i, hint=h, text=t) for i, h, t in HEAT])]))

    groups.append(dict(title='Daytime backdrops redone at night', why='32 levels are still painted daytime scenes.', batches=backdrop_batches(bd['B'], 'night redo')))

    close = [dict(id=i, hint=cap(s) + '. Hand and marker bottom right.', text=closeup(i, s, m, c)) for i, s, m, c in CLOSE]
    groups.append(dict(title='Train: close ups, leaning out and cards', why='These are still small board panels blown up.', batches=[
        dict(title='Tag close ups (1 of 2)', ref='E', start=START_INSIDE, shots=close[:5]),
        dict(title='Tag close ups (2 of 2)', ref='E', start=START_INSIDE, shots=close[5:]),
        dict(title='Leaning out: doorway and tagging', ref=None, start=START_PLAIN, shots=[dict(id=i, hint=h, text=t) for i, h, t in LEAN_A]),
        dict(title='Leaning out: the stanchion, one chat, in this order', ref=None, start=START_PLAIN,
             note='Do all five in one chat and in this order. Each one builds on the picture before it.',
             shots=[dict(id=i, hint=h, text=t) for i, h, t in LEAN_B]),
        dict(title='Ride cards', ref='E', start=START_INSIDE, shots=[dict(id=i, hint=h, text=t) for i, h, t in CARDS]),
    ]))

    cars = [dict(id=c[0], hint="%s. %s." % (c[1], cap(c[2]).rstrip('.')), text=carriage(c[0], c[1], c[2])) for c in tables[('carriages', '')]]
    groups.append(dict(title='Train carriages', why='Every fleet but the Comeng is soft on the panel you paint.',
                       batches=[dict(title='Six fleets, side on', ref='D', start=START_CARRIAGE, shots=cars)]))

    st = [dict(id=c[0], hint=c[1].split('. ')[0].rstrip('.') + '.', text=still(c[0], c[1])) for c in tables[('stills', '')]]
    parts = chunks(st, 4)
    groups.append(dict(title='Story stills', why='The hunt chapters are text only.',
                       batches=[dict(title='Story stills (%d of %d)' % (i + 1, len(parts)), ref=None, start=START_PLAIN, shots=p) for i, p in enumerate(parts)]))

    groups.append(dict(title='Night backdrops, upgrade', why='These 25 already work. Redo them last, for landmarks and hiding places only.', batches=backdrop_batches(bd['C'], 'upgrade')))

    more = ['prop_dumpster', 'prop_dumpster_open', 'prop_rubbish_pile']
    groups.append(dict(title='Added: more to hide behind', why='Dumpsters and rubbish for the laneways. New in issue 2.', batches=[
        dict(title='Dumpsters and rubbish', ref=None, start=START_PLAIN,
             shots=[dict(id=i, hint=cap(objs[i]).split('. ')[0].rstrip('.') + '. On flat magenta.', text=prop(i, objs[i])) for i in more])]))
    groups.append(dict(title='Added: character trial', why='One police officer rendered as a real person, one pose per picture. If he lands well the other guards and the player follow. New in issue 2.', batches=[
        dict(title='Police officer, one chat, in this order', ref=None, start=START_PLAIN,
             note='Do all six in one chat and in this order. The five poses are edits of the first picture.',
             shots=[dict(id=i, hint=h, text=t) for i, h, t in CHARS])]))

    n = 0
    for g in groups:
        for b in g['batches']:
            n += 1
            b['n'] = n
    return groups

def flat(groups):
    recs = []
    for gi, g in enumerate(groups):
        for b in g['batches']:
            base = dict(g=gi + 1, gt=g['title'], gw=g['why'], b=b['n'], bt=b['title'], ref=b['ref'], note=b.get('note', ''))
            attach = (' Attach %s to this message.' % REF_NAMES[b['ref']]) if b['ref'] else ''
            recs.append(dict(base, k='start', id='START', hint='Send this first and wait for READY.' + attach, text=b['start']))
            for s in b['shots']:
                recs.append(dict(base, k='shot', id=s['id'], hint=s['hint'], text=s['text']))
            recs.append(dict(base, k='zip', id='ZIP', hint='Send this last and send me the zip it makes.', text=ZIP))
    for grp, items in FIXES:
        for when, text in items:
            recs.append(dict(k='fix', gt=grp, id=when, text=text))
    return recs

FIXES = [
    ('Any shot', [
        ('It made a grid or several pictures', 'Redo the same shot as one single picture. No grid, no panels, no variations.'),
        ('It added writing', 'Redo the same shot with no text, caption, watermark or signature anywhere.'),
        ('It is soft or blurry', 'Redo the same shot at the highest quality with crisp focus across the whole frame. No blur, no depth of field, no haze.'),
        ('It is daytime or dusk', 'Redo the same shot as full night after rain. Dark sky, sodium street light, wet ground.'),
        ('It asked a question instead', 'Do not ask. Make your best version of that shot now.'),
    ]),
    ('Backdrops', [
        ('The street runs away from you', 'Redo the same shot. The camera is not flat on. Every horizontal line must be perfectly level, with no vanishing point.'),
        ('The walls are busy', 'Redo the same shot with the ground level walls and shutters completely blank. No graffiti, posters, signs, pipes or bins on them.'),
        ('Something is cut in half at an edge', 'Redo the same shot so the far left and far right edges are plain wall and sky with nothing cut in half.'),
        ('No hiding places', 'Redo the same shot with the two hiding places from my message at ground level, one in each half.'),
        ('Landmark wrong or missing', 'Redo the same shot with the landmark from my message on the skyline, behind the roofline, in the top third.'),
        ('Landmark too big', 'Redo the same shot with the landmark smaller and further away. It must not overlap any wall.'),
        ('Looks American', 'Redo the same shot as Melbourne, Australia. Remove anything American.'),
        ('There are people or cars', 'Redo the same shot with no people, no animals and no vehicles.'),
    ]),
    ('Props', [
        ('It has ground, shadow or scenery', 'Redo the same shot with the object alone on flat pure magenta #FF00FF. No ground, no shadow, no scenery.'),
        ('It drew a checkerboard', 'Redo the same shot on flat pure magenta #FF00FF. Do not draw a checkerboard.'),
        ('Part of it is cut off', 'Redo the same shot with the whole object inside the frame and a clear margin on every side.'),
        ('It is at an angle', 'Redo the same shot dead flat from the side at standing eye height. No three quarter angle.'),
    ]),
    ('Train edits', [
        ('The camera moved or the carriage changed', 'Redo the same shot. Start again from the same picture as before. Keep the camera, the framing and the carriage exactly as they are. Change only what my message said.'),
        ('A person changed clothes or seats', 'Redo the same shot. The people keep the same clothes, the same seats and the same faces as in the earlier pictures in this chat.'),
        ('Someone is in front of the left wall', 'Redo the same shot with nobody and nothing new in the left third of the picture.'),
        ('It drew tags on the walls', 'Redo the same shot with no graffiti, tags or stickers anywhere.'),
    ]),
]

def check(groups, recs):
    tables = rows_from_brief(BRIEF)
    want = [c[0] for k, v in tables.items() for c in v]
    shots = [r for r in recs if r['k'] == 'shot']
    ids = [r['id'] for r in shots]
    assert all(r['text'].startswith('Redo') or r['text'].startswith('Do not ask') for r in recs if r['k'] == 'fix')
    assert len(ids) == len(set(ids)), 'duplicate shot ids'
    missing = [w for w in want if w not in ids]
    assert not missing, 'brief rows not in the sheet: %s' % missing
    comeng = [i for i in ids if re.match(r'\d\d', i)]   # the Comeng shots start with their number
    assert len(comeng) == 33, len(comeng)
    assert len(want) + 33 + len(CHARS) == len(ids), (len(want), len(ids))
    for r in recs:
        assert '—' not in r['text'] and '–' not in r['text'], r['id']
        if r['k'] == 'shot':
            assert r['text'].startswith('SHOT %s. Make exactly ONE picture' % r['id']), r['id']
            assert r['text'].rstrip().endswith('SHOT %s done' % r['id']), r['id']
            assert 'SIZE:' in r['text'] and 'NEVER:' in r['text'], r['id']
            assert '%s' not in r['text'] and '%d' not in r['text'], r['id']
    return len(ids), len({r['b'] for r in recs if 'b' in r}), len(want)

def markdown(groups, recs, link):
    L = ["# ALL CITY render sheet", "",
         "The run sheet for every render the game is waiting on. It replaces the lists in `RENDER_BRIEF_2.md` and the requests in `COMENG_SHOT_MAP.md` as the thing Steve runs.", ""]
    if link:
        L += ["**The page Steve uses:** %s" % link, ""]
    n = sum(1 for r in recs if r['k'] == 'shot')
    L += ["**The file Steve uploads to ChatGPT:** `docs/ALLCITY_RENDER_MASTER.md`. One file with the same 138 shots. He types `BATCH 1`, then `NEXT` for each picture, then `ZIP`. "
          "It writes each template once and each shot gives only what changes. The build proves that every shot filled by the file's own rules equals the full message on the page. "
          "The page is the fallback when a chat will not follow the file: its messages are complete and need no file.", "",
          "## Why it is built this way",
          "ChatGPT ignored rules that lived in a long file. It returned boards cut into panels, moved the camera between frames, drew tags on the walls and renamed everything `fullres_01`.",
          "So nothing depends on it reading a file or remembering a rule:", "",
          "- **One message per shot and every message is complete.** It carries its own camera, layout, look and never list.",
          "- **Sequences are edits of one locked picture.** The ten heat frames are edits of the empty carriage frame that is already in the game. The stanchion run is edits of its first frame.",
          "- **Props come back on flat magenta.** We cut them out here. A drawn checkerboard is the usual failure when you ask for transparency.",
          "- **Sorting happens here.** Whatever names come back, the files are matched to shots by what is in them.",
          "- **Every file is measured on arrival:** pixel size, sharpness, grid lines and flat camera.", "",
          "## How Steve runs a batch",
          "1. New ChatGPT chat for each batch.",
          "2. Attach the reference picture the batch names to the START message. Send START and wait for READY.",
          "3. Send each shot, one per message.",
          "4. Send ZIP. Send the zip to Claude.", "",
          "## Batches in run order (%d shots)" % n, "", "| batch | what | reference | shots |", "|---|---|---|---|"]
    for g in groups:
        for b in g['batches']:
            L.append("| %d | %s | %s | %s |" % (b['n'], b['title'], REF_NAMES[b['ref']] if b['ref'] else 'none', ', '.join('`%s`' % s['id'] for s in b['shots'])))
    L += ["", "The 38 graff pieces are not in the sheet. Each needs one of Steve's photos and they keep their own prompt in `PROMPTS.md`, section 4.", "",
          "## References",
          "Full size copies are in `docs/render_refs/`.", "",
          "- REF A street, REF B rooftop and REF C lineside are batch 01 backdrops. REF C also serves the freeway walls.",
          "- REF D carriage is the Comeng yard render.",
          "- REF E empty carriage is `21_heat_00_empty` as it sits in the game (heat_current_04). The tag spots on that view are measured on it, so edits of it need no new measuring.", "",
          "## When renders land",
          "- Heat frames: line each edit up with REF E, then paste only the people onto REF E so the carriage is pixel locked across all ten.",
          "- Props: key the magenta, trim and put them on a new sheet. Swap them into `coverD` and `vanD`.",
          "- Backdrops: new sheet, new `PLATE_META`, measure the two hiding places into `nooks`.",
          "- Close ups and lean out shots: repack the `fp_` sheets and measure each `tr` and `q` again.", "",
          "## One message of each kind", ""]
    seen = set()
    kinds = [('backdrop', 'bg7'), ('prop', 'prop_bin_red'), ('heat edit', '26_heat_65_two_passengers'), ('close up', '14_tag_stainless_door'),
             ('carriage', 'carriage_hitachi'), ('zip', 'ZIP')]
    for label, sid in kinds:
        r = next(x for x in recs if x['id'] == sid)
        L += ["### %s (`%s`)" % (label, sid), "", "```", r['text'], "```", ""]
    L += ["## Rebuilding", "`python3 tools/render_sheet.py OUT_DIR` writes `sheet.json` and this file. The page is `tools/render_sheet_page.html` and reads `sheet.json` from beside it.", ""]
    return "\n".join(L)

# ---------------------------------------------------------------- the one file master
# The same shots as the page, packed into one file ChatGPT can read whole:
# each template is written once and each shot gives only what changes.
BD_NAME = {'street': 'STREET', 'rooftop': 'ROOFTOP', 'lineside': 'LINESIDE', 'freeway': 'FREEWAY'}
REF_FILE = {'A': 'ALLCITY_REF_A_street', 'B': 'ALLCITY_REF_B_rooftop', 'C': 'ALLCITY_REF_C_lineside',
            'D': 'ALLCITY_REF_D_carriage', 'E': 'ALLCITY_REF_E_empty_carriage'}

def templates():
    T = {}
    for t in TYPES:
        T[BD_NAME[t]] = backdrop(dict(id='[SHOT]', place='[PLACE]', type=t, scene='', skyline='', sign=None), 0, slots=True)
    T['PROP'] = prop('[SHOT]', '[OBJECT]')
    T['TRAIN EDIT'] = heat('[SHOT]', '[START FROM]', '[CHANGE]')
    T['CLOSE UP'] = closeup('[SHOT]', '[SURFACE]', '[MUST]', '[CAMERA]')
    T['LEAN OUT'] = lean('[SHOT]', '[SHOT LINES]')
    T['STANCHION EDIT'] = danger('[SHOT]', '[CHANGE]')
    T['CARRIAGE'] = carriage('[SHOT]', '[FLEET]', '[DETAIL]')
    T['STORY STILL'] = still('[SHOT]', '[SCENE]')
    T['CHARACTER POSE'] = char_pose('[SHOT]', '[BASE]', '[CHANGE]')
    return T

def shot_slots(sid, full_text):
    """(template name, ordered slot values) for one shot. Template None means the message is written out whole."""
    m = META.get(sid)
    if not m:
        return None, [('FULL MESSAGE', full_text)]
    k = m['kind']
    if k == 'backdrop':
        r = m['row']; scene = r['scene'].strip().rstrip('.')
        return BD_NAME[m['type']], [('PLACE', r['place']), ('SCENE', 'none' if plain_roof(scene) else scene),
                                    ('SKYLINE', cap(r['skyline']).rstrip('.')), ('SIGN', r.get('sign') or 'none'),
                                    ('HIDE LEFT', 'ABC'[m['a']]), ('HIDE RIGHT', 'ABC'[m['b']])]
    if k == 'prop':
        return 'PROP', [('OBJECT', m['obj'].rstrip('.'))]
    if k == 'edit':
        return 'TRAIN EDIT', [('START FROM', m['frm']), ('CHANGE', m['change'])] + ([('KEEP', 'DOORS')] if m['doors'] else [])
    if k == 'close':
        return 'CLOSE UP', [('SURFACE', m['surface']), ('CAMERA', m['cam']), ('MUST', m['must'])]
    if k == 'lean':
        return 'LEAN OUT', [('SHOT LINES', '\n\n'.join(m['blocks']))]
    if k == 'danger':
        return 'STANCHION EDIT', [('CHANGE', m['change'])]
    if k == 'carriage':
        return 'CARRIAGE', [('FLEET', m['fleet']), ('DETAIL', cap(m['detail']).rstrip('.'))]
    if k == 'pose':
        return 'CHARACTER POSE', [('BASE', m['base']), ('CHANGE', m['change'])]
    if k == 'still':
        return 'STORY STILL', [('SCENE', m['scene'].strip())]
    raise ValueError(k)

def fill(T, sid, name, slots):
    """Fill a template exactly the way the master file tells ChatGPT to. Used to prove the master loses nothing."""
    v = dict(slots)
    if name is None:
        return v['FULL MESSAGE']
    msg = T[name].replace('[SHOT]', sid)
    if name in BD_NAME.values():
        t = TYPES[[k for k, n in BD_NAME.items() if n == name][0]]
        msg = msg.replace('[PLACE]', v['PLACE']).replace('[SKYLINE]', v['SKYLINE'])
        msg = msg.replace(' Here: [SCENE].', '') if v['SCENE'] == 'none' else msg.replace('[SCENE]', v['SCENE'])
        sign = None if v['SIGN'] == 'none' else v['SIGN']
        msg = msg.replace('[SIGN LINE]', (SIGN_YES % sign) if sign else SIGN_NO)
        msg = msg.replace('[TEXT RULE]', (TEXT_YES % sign) if sign else TEXT_NO)
        return msg.replace('[HIDE LEFT]', t['cover']['ABC'.index(v['HIDE LEFT'])]).replace('[HIDE RIGHT]', t['cover']['ABC'.index(v['HIDE RIGHT'])])
    if name == 'PROP':
        msg = msg.replace('[OBJECT]', v['OBJECT'])
        return msg.replace('No readable text.', 'No readable text except the word POLICE on the side.') if sid == 'prop_divvy_van' else msg
    if name == 'TRAIN EDIT':
        msg = msg.replace('[START FROM]', FROM_EMPTY if v['START FROM'] == 'EMPTY' else FROM_LAST).replace('[CHANGE]', v['CHANGE'])
        return msg.replace(KEEP, KEEP_DOORS) if v.get('KEEP') == 'DOORS' else msg
    if name == 'CLOSE UP':
        return msg.replace('[SURFACE]', v['SURFACE']).replace('[CAMERA]', v['CAMERA']).replace('[MUST]', v['MUST'])
    if name == 'LEAN OUT':
        return msg.replace('[SHOT LINES]', v['SHOT LINES'])
    if name == 'STANCHION EDIT':
        return msg.replace('[CHANGE]', v['CHANGE'])
    if name == 'CARRIAGE':
        return msg.replace('[FLEET]', v['FLEET']).replace('[DETAIL]', v['DETAIL'])
    if name == 'CHARACTER POSE':
        return msg.replace('[BASE]', v['BASE']).replace('[CHANGE]', v['CHANGE'])
    if name == 'STORY STILL':
        return msg.replace('[SCENE]', v['SCENE'])
    raise ValueError(name)

NEEDED = "needed"
HELPS = "helps"

def master(groups):
    T = templates()
    # prove it: every shot, filled by the master's own rules, equals the message on the page
    for g in groups:
        for b in g['batches']:
            for s in b['shots']:
                name, slots = shot_slots(s['id'], s['text'])
                assert fill(T, s['id'], name, slots) == s['text'], 'master does not rebuild %s' % s['id']
    L = []; add = L.append
    add("# ALL CITY RENDER MASTER, ISSUE 3"); add("")
    add("## STEVE: HOW TO USE THIS"); add("")
    add("1. Open a new ChatGPT chat. Upload this file. If the table says to attach a picture, upload that too.")
    add("2. Type `BATCH 1` and wait for READY.")
    add("3. Type `NEXT` for each picture.")
    add("4. Type `ZIP` when the batch is finished. Send the zip to Claude.")
    add("")
    add("One chat per batch. Upload this file again in each new chat. If a picture is wrong, type `REDO` and say what is wrong. The test batch passed, so run the rest in order and send each zip as it finishes.")
    add("")
    add("Issue 3 changes one thing: ChatGPT is told never to draw a picture for the `BATCH` command. That is what cost `cb6` in batch 1. No shot has changed since issue 2.")
    add("")
    add("To redo one shot: new chat, upload this file and the batch's picture, type `BATCH 1` (or whichever batch it is in), then type the shot name, for example `cb6`.")
    add("")
    add("| batch | what | pictures | attach |"); add("|---|---|---|---|")
    for g in groups:
        for b in g['batches']:
            need = any((META.get(s['id']) or {}).get('frm') == 'EMPTY' or 'THE EMPTY CARRIAGE: the first photo' in s['text'] for s in b['shots'])
            att = "nothing" if not b['ref'] else "`%s` (%s)" % (REF_FILE[b['ref']], NEEDED if need else HELPS)
            b['_need'] = need
            add("| %d | %s | %d | %s |" % (b['n'], b['title'], len(b['shots']), att))
    add(""); add("---"); add("")
    add("## PART 1. CHATGPT: READ ALL OF THIS BEFORE YOU ANSWER"); add("")
    add("You are making art for ALL CITY, a 2D game set in Melbourne at night. Steve is on a phone and types short commands. You do the rest from this file."); add("")
    add("### Commands"); add("")
    add("- `BATCH n`. This command never makes a picture. No title card, no preview, no sample. Read the templates that batch names in PART 2 and read the batch in PART 3. Reply in words with only: `READY. Batch n, N pictures. Type NEXT.` "
        "If the batch says a reference picture is needed and none is attached, reply with only: `Attach the picture named in the batch and type BATCH n again.`")
    add("- `NEXT`. Make the next picture in the batch that you have not made yet. One picture. Reply with only the done line the message ends with. After the last picture in the batch add: `Batch finished. Type ZIP.`")
    add("- A shot name, for example `bg7`. Make that shot.")
    add("- `REDO` and what is wrong. Make the last shot again and fix only that fault. An edit starts again from the same picture it started from before.")
    add("- `ZIP`. Follow PART 5.")
    add(""); add("### Rules that never bend"); add("")
    add("1. One picture per command. Never a grid, a contact sheet, a board, panels or several options in one picture.")
    add("2. " + TOOL)
    add("3. Build the message the way this file says and give the image tool the whole message. Never shorten it, summarise it or leave a section out.")
    add("4. Never ask Steve a question. Never offer variations. If something is unclear, make your best version.")
    add("5. In an edit the camera never moves and the carriage never changes.")
    add("6. Full night in every picture. Never daylight and never dusk.")
    add("7. Keep each reply to the one line the command asks for.")
    add(""); add("### Reference pictures"); add("")
    add("Steve may attach one picture with this file.")
    add("- `ALLCITY_REF_A_street`, `ALLCITY_REF_B_rooftop` or `ALLCITY_REF_C_lineside`: a finished backdrop from the game. Use it for five things only: the dead flat front on camera, "
        "where the ground line sits, the sharpness, the night lighting and the finish. Never copy its buildings or its skyline. Every shot is a different place.")
    add("- `ALLCITY_REF_D_carriage`: a finished train carriage from the game. Use it for the camera, the framing, the rail height, the lighting and the finish only. Every shot is a different train.")
    add("- `ALLCITY_REF_E_empty_carriage`: the inside of an empty train carriage. This file calls it THE EMPTY CARRIAGE. It is the picture the train edits start from and the carriage every inside shot happens in. "
        "Match its materials and colours exactly.")
    add(""); add("### How to build the message for a shot"); add("")
    add("1. Find the shot in its batch in PART 3. It names a template.")
    add("2. Copy that template from PART 2, all of it.")
    add("3. Replace every [SLOT] with what the shot gives for it. The notes under each template say how.")
    add("4. A shot marked FULL MESSAGE has no template. Its message is written out whole in the batch. Use it exactly as it is.")
    add("5. Give the finished message to the image tool.")
    add(""); add("---"); add(""); add("## PART 2. TEMPLATES"); add("")
    add("Notes for the four backdrop templates:")
    add("- [SHOT] is the shot name. [PLACE] and [SKYLINE] come from the shot.")
    add("- [SCENE] comes from the shot. If the shot says `SCENE: none`, delete the words `Here: [SCENE].`")
    add("- [SIGN LINE], in the FREEWAY template only. If the shot has a sign, write: `%s` If its sign is none, write: `%s`" % (SIGN_YES % 'the sign text', SIGN_NO))
    add("- [TEXT RULE]. If the shot has a sign, write: `%s` If its sign is none, write: `%s`" % (TEXT_YES % 'the sign text', TEXT_NO))
    add("- [HIDE LEFT] and [HIDE RIGHT]. The shot gives a letter for each. The letters are listed under each template.")
    add("")
    def block(name, notes):
        add("### TEMPLATE %s" % name); add(""); add("```text"); add(T[name]); add("```"); add("")
        for n in notes: add("- " + n)
        add("")
    for t in ('street', 'rooftop', 'lineside', 'freeway'):
        c = TYPES[t]['cover']
        block(BD_NAME[t], ["Hiding place A: %s" % c[0], "Hiding place B: %s" % c[1], "Hiding place C: %s" % c[2]])
    block('PROP', ["[OBJECT] comes from the shot.", "For `prop_divvy_van` only, end the NEVER section with: `No readable text except the word POLICE on the side.`"])
    block('TRAIN EDIT', ["[START FROM]. If the shot says EMPTY, write: `%s`" % FROM_EMPTY, "If the shot says LAST, write: `%s`" % FROM_LAST,
                         "[CHANGE] comes from the shot.", "If the shot says `KEEP: DOORS`, replace the whole KEEP EXACTLY AS IT IS section with: `%s`" % KEEP_DOORS])
    block('CLOSE UP', ["[SURFACE], [CAMERA] and [MUST] come from the shot."])
    block('LEAN OUT', ["[SHOT LINES] are the WHAT, FRAME and other sections the shot gives. Put each one in as its own section."])
    block('STANCHION EDIT', ["[CHANGE] comes from the shot."])
    block('CARRIAGE', ["[FLEET] and [DETAIL] come from the shot."])
    block('STORY STILL', ["[SCENE] comes from the shot."])
    block('CHARACTER POSE', ["[BASE] and [CHANGE] come from the shot."])
    add("---"); add(""); add("## PART 3. THE BATCHES"); add("")
    for g in groups:
        for b in g['batches']:
            add("### BATCH %d. %s. %d pictures." % (b['n'], b['title'], len(b['shots']))); add("")
            if b['ref']:
                add("Reference picture: `%s`. %s" % (REF_FILE[b['ref']], "It is needed. Do not start without it." if b['_need'] else "It helps. Carry on without it if it is not attached."))
            else:
                add("Reference picture: none.")
            if b.get('note'): add(b['note'])
            add("")
            for i, s in enumerate(b['shots']):
                name, slots = shot_slots(s['id'], s['text'])
                if name is None:
                    add("**%d. %s** (FULL MESSAGE)" % (i + 1, s['id'])); add(""); add("```text"); add(s['text']); add("```"); add("")
                    continue
                add("**%d. %s** (template %s)" % (i + 1, s['id'], name)); add("")
                for k, v in slots:
                    if '\n' in v:
                        add("- %s:" % k); add(""); add("```text"); add(v); add("```")
                    else:
                        add("- %s: %s" % (k, v))
                add("")
    add("---"); add(""); add("## PART 4. CHECK EVERY PICTURE BEFORE YOU SHOW IT"); add("")
    add("If any line fails, make the picture again before you reply."); add("")
    add("Every picture: one picture and not a grid. Full night. No text that the shot did not ask for. No watermark, caption or border. Sharp.")
    add("")
    add("Backdrops: flat and front on with no vanishing point. No people, animals or vehicles. No graffiti, tags or posters. At least 45 percent blank wall at ground level. "
        "Two hiding places, one in each half. The landmark is on the skyline and overlaps no wall. Nothing is cut in half at the left or right edge. It looks like that part of Melbourne.")
    add("")
    add("Props: one object and nothing else. Flat pure magenta behind it with no ground, shadow or checkerboard. Dead flat from the side. Nothing cut off.")
    add("")
    add("Train edits: the camera has not moved. The carriage has not changed. The left third of the picture is untouched. No tags on any wall. The people match the earlier pictures in this chat.")
    add("")
    add("Close ups: the middle and left of the surface are blank. The hand and marker sit in the bottom right. No tags anywhere.")
    add("")
    add("Carriages: dead flat side elevation. One carriage with both ends in frame. Clean. A clear dark gap under it.")
    add("")
    add("Characters: one person and nothing else. Flat pure magenta behind him with no ground or shadow. The whole body is in frame. "
        "In a pose edit he is the same man in the same clothes at the same size, with his boots on the same line.")
    add(""); add("---"); add(""); add("## PART 5. ZIP"); add("")
    add("When Steve types `ZIP`, make one zip file of every picture you made in this chat and give him the download link."); add("")
    for line in ZIP.split('\n'):
        if line.startswith('-'): add(line)
    add("")
    out = "\n".join(L)
    assert '—' not in out and '–' not in out
    return out

if __name__ == '__main__':
    out = sys.argv[1]
    link = sys.argv[2] if len(sys.argv) > 2 else ''
    os.makedirs(out, exist_ok=True)
    groups = build()
    recs = flat(groups)
    n, nb, nbrief = check(groups, recs)
    with open(os.path.join(out, 'sheet.json'), 'w', encoding='utf-8') as f:
        f.write('[\n' + ',\n'.join(json.dumps(r, ensure_ascii=False) for r in recs) + '\n]\n')
    with open(os.path.join(out, 'RENDER_SHEET.md'), 'w', encoding='utf-8') as f:
        f.write(markdown(groups, recs, link))
    with open(os.path.join(out, 'ALLCITY_RENDER_MASTER.md'), 'w', encoding='utf-8') as f:
        f.write(master(groups))
    print('shots %d (brief %d + comeng 33 + characters %d)  batches %d  records %d' % (n, nbrief, len(CHARS), nb, len(recs)))
    for g in groups:
        print(' ', g['title'], [(b['n'], len(b['shots']), b['ref']) for b in g['batches']])
