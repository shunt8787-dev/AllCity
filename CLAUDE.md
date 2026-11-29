# ALL CITY

Single file HTML5 canvas game. A Melbourne graffiti RPG for phones. It belongs to Steve.

## Layout
- `game/` is the site. `game/index.html` is the whole game (about 6 MB). `game/screens/` holds the art sheets.
- `docs/HANDOVER.md` is the state of the build. Read it before you change anything.
- `docs/RENDER_BRIEF_2.md`, `docs/COMENG_SHOT_MAP.md` and `docs/PROMPTS.md` are the art requests Steve runs in an image tool.
- `tools/` has the test harness.
- `wrangler.jsonc` tells Cloudflare to serve `game/`. Leave the name as `allcity`.

## Rules that do not bend
1. Run the game and look at screenshots before you ship. `python3 tools/smoke.py` is the minimum. Never ship blind.
2. Never invent roster facts. A new writer goes in as a free agent unless Steve gives the crew and the line.
3. Every ship bumps the visible stamp in `game/index.html` (`build sadeno-N`). Steve reads it to know what is live.
4. Art has to be sharp. One image per render. Anything cut from a grid or contact sheet is rejected.
5. Saved games store array indexes (fonts, tiers, unlocks). Add to the end. Never reorder or filter those lists.
6. Deploy is a push to `main`. Cloudflare builds the Worker `allcity` from this repo and serves `game/` at https://allcity.shunt-309.workers.dev. Every push to `main` goes live within a minute, so push only when Steve says ship.

## Working on index.html
Do not read the file whole. Search for the function, then patch exact strings and report anything that did not match. New art goes on a new sheet. Do not re-encode an existing sheet.

## Writing to Steve
No Oxford commas. No em dashes. Do not start a sentence with "And" or "Then". Avoid hyphens in compound adjectives. Bottom line first. Build small and add only when asked.
