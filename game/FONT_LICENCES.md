# ALL CITY — default alphabet attribution

The alphabets in `fonts/` are rendered from open licence typefaces. All are either
SIL Open Font License 1.1 or Apache License 2.0. Both permit embedding and bundling
in commercial products at no cost.

The game ships rendered glyph atlases, not the font files themselves, so the OFL
redistribution clause does not strictly bite. This notice is included anyway because
attribution is the decent thing and costs nothing. Keep it with the build.

No font here is sold, sublicensed or distributed as a font. Reserved Font Names are
not reused: the atlases are named by slot (`piece1`, `hand2`) rather than by typeface.

| Slot | Typeface | Licence |
|---|---|---|
| `hand1` | Sedgwick Ave Display | OFL |
| `hand2` | Sedgwick Ave | OFL |
| `hand3` | Permanent Marker | Apache 2.0 |
| `hand4` | Rock Salt | Apache 2.0 |
| `hand5` | Caveat Brush | OFL |
| `hand6` | Rubik Marker Hatch | OFL |
| `throw1` | Rubik Bubbles | OFL |
| `throw2` | Bagel Fat One | OFL |
| `throw3` | Modak | OFL |
| `throw4` | Lilita One | OFL |
| `throw5` | Passion One | OFL |
| `piece1` | Rubik Beastly | OFL |
| `piece2` | Rubik Wet Paint | OFL |
| `piece3` | Rubik Spray Paint | OFL |
| `piece4` | Rubik Distressed | OFL |
| `piece5` | Rubik Puddles | OFL |
| `piece6` | Rubik Iso | OFL |
| `piece7` | Rubik Burned | OFL |
| `piece8` | Rubik Vinyl | OFL |
| `piece9` | Rubik Dirt | OFL |
| `piece10` | Rubik Storm | OFL |
| `piece11` | Rubik Microbe | OFL |
| `piece12` | Rubik Maze | OFL |
| `piece13` | Bungee Shade | OFL |
| `piece14` | Bungee Inline | OFL |
| `roller1` | Anton | OFL |
| `roller2` | Bungee | OFL |
| `roller3` | Titan One | OFL |
| `roller4` | Bowlby One | OFL |
| `roller5` | Alfa Slab One | OFL |

Sources: github.com/google/fonts. Licence text for each sits in that repository
alongside the font, under `ofl/<name>/OFL.txt` or `apache/<name>/LICENSE.txt`.

## Added from your uploads

| Slot | Typeface | Licence |
|---|---|---|
| `piece15` | Maelstrom | 1001Fonts FFC (free commercial) |
| `piece16` | Lexographer | Divide By Zero, use for anything |
| `roller6` | Transuranium | Tepid Monkey, commercial allowed |

The other sixteen fonts in that upload are personal-use or demo licences and are NOT in the build.
See the evaluation sheet for which ones need buying.

---

# Private tier — personal use only

`PRIVATE_FONTS` in `index.html` controls these. It is currently **true**.

These twenty five are personal-use or demo licences, or came with no licence
at all. Fine for a build you play yourself and hand to mates. **Not** fine for a
public download, a store page, anything monetised, or general distribution.

**To make a clean build:** set `const PRIVATE_FONTS=false;` in `index.html` and
delete `screens/fonts_private_sheet.webp` and `screens/fonts_private2.webp`. The
alphabets drop back to the 33 open licence ones, the picker loses those chips,
and no request is ever made for the two sheets. Nothing else changes.

If a player had picked one, their selection falls back to the per-spot rotation
rather than breaking.

| Slot | Typeface | Author / source |
|---|---|---|
| `throw6` | Amex Huick | Productype |
| `throw7` | Whoa Sauce | Billy Argel |
| `throw8` | Street Echos | Cikareotype |
| `throw9` | Bolobolu | unknown, no licence supplied |
| `throw10` | Vandal Wupz | Sipanji x Figuree |
| `piece17` | Aero Vault | 1001Fonts FFP |
| `piece18` | Street Eagle Graffiti | Cikareotype |
| `piece19` | Fast Blaze | Figuree Studio |
| `piece20` | Ghelisyah | Alit Design |
| `piece21` | Blime | Nirmana Visual |
| `piece22` | The Jacatra | Docallisme HAS, donationware |
| `roller7` | Grandover | Lettera Studio |
| `hand7` | Chase Zen Jackulator | Chung deh Tien |
| `hand8` | Salem Street | Mofr |
| `hand9` | Urban Starblues | Prioritype |
| `hand10` | Onedrips | Prioritype |

Purchase links are in the original download folders. Vandal Wupz (`throw10`) and
Fast Blaze (`piece19`) are the two most worth buying if this ever goes public.

## Added in sadeno-31 (second private sheet, `screens/fonts_private2.webp`)

| Slot | Typeface | Author / source | Licence as supplied |
|---|---|---|---|
| `throw11` | Throw-up Font | no author in the file, signed graffitifiend.com, 2007 | none supplied |
| `piece23` | Graffonti 3D Drop | xero harrison, fontvir.us | none supplied |
| `piece24` | Graffonti (flat, from Atomic Bomb) | xero harrison, fontvir.us | none supplied |
| `piece25` | RaseBasic | Matthew "Raseone" Napolitano, Graffiti Fonts | free version, personal non commercial use only |
| `piece26` | ReskaGraf | Zitoun, Zitfonts | none supplied |
| `piece27` | WildStyle Basic | Matthew "Raseone" Napolitano, Graffiti Fonts | free version, personal non commercial use only |
| `piece28` | Whoa! | Johan Waldenstrom | none supplied |
| `hand11` | RapScript | Matthew "Raseone" Napolitano, Graffiti Fonts | free version, personal non commercial use only |
| `hand12` | Slanger | Matthew "Raseone" Napolitano, Graffiti Fonts | free version, personal non commercial use only |

Notes on these nine:

- The four Graffiti Fonts faces came with an EULA. The free versions are for
  personal non commercial use, and the EULA does not allow the font software to
  be served over the internet or converted without consent. The game ships
  rendered letter sheets and no font files, but that is still a use the free
  licence does not clearly cover. Commercial licences are sold at
  graffitifonts.com. Buy them or switch the private tier off before this goes
  public or earns money.
- "None supplied" means the zip had no licence text. Treat those as personal
  use until the author says otherwise.
- Graffonti Gradient Fill was in the same upload and is not in the build. It
  has the same letter shapes as the other two Graffonti faces, so it would only
  add a duplicate chip.
- `throw11`, `piece27` and `piece28` have no numbers. The game borrows digits
  from the next alphabet in the same row.
- `throw11` only runs when a writer picks it. It is left out of MIXED.

