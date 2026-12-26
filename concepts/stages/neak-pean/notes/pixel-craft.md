# Pixel craft: hand repairs in Pixelize

## FIRST RULE: no hand draws on a fighter (the owner, 26 December, 18:32)

"never use dummy assets for enemies bro i saw you used drawn assets without asking me." So for the boss, every raider, what they throw and what hits:

- The picture is the painter's (ChatGPT) or a real sheet the game already has. Cut it plainly with Pixelize. No redrawn head, face, eye, crown, hand, cloth, scale, board or outline; no "planes", no copying of one pose's face onto another; no figure put together or bent by a script.
- Allowed by hand: taking away single stray pixels and the pink edge of the background, closing a pinhole with the colour beside it. A few pixels in a frame, not more.
- A pose that is weak after a plain cut gets a new painting, ordered at the right size. Until it comes the best painted pose stands in.
- Anything more is shown to the owner first, as a picture before and after, and waits for a yes.
- `sprites/enemies/boarders.png` (spear diver and oar man, waiting and leaping) was seen by the owner and is good: leave it as it is.

## SECOND RULE: close your tabs (the owner, 26 December, 18:56)

"after agent working on pixelize tools they can close the tab bro". Save the picture, then close its tab, before you go on to the next one: `python3 <scratchpad>/tools/px.py "<your agent name>" close_picture '{"picture": 7}' <folder>` (Pixelize 0.12.0; this chat's own `mcp__pixelize__*` tools may not have it yet). It closes only what you opened under the same agent name, and only when the last change is saved. So OPEN with `px.py` too: `px.py "<your agent name>" open_picture '{"path": "/whole/path.png", "as_it_is": true}' <folder>`. What this chat's own `mcp__pixelize__open_picture` opens has no owner, and nobody but the owner of the computer can close it. Leave the tabs of the owner and of other agents open. Before you end, `list_pictures` shows none of yours.

## THIRD RULE: let Pixelize's reviewer look before you call it done (the owner, 26 December, 19:33)

"why don't you use review button for review assets on pixelize tool bro ? that review might help improve the fix". When a sheet or a screen is finished: `px.py "<your agent name>" review '{"picture": 7, "what": "what it is, where it is seen, which art it must match"}' <folder>`. It marks up to six places on the picture and says how to mend each. It costs the owner 3 to 7 cents, so: many small pieces on ONE sheet at true size, or one whole screen at 384x216; ONE review for a part, a second one after the mending at most, never a third.

- Look at every place yourself, then mend it or write in one line why not. It is very good on form (what cannot be read, what looks like something else, toy shapes, a figure lost before its background). It is weaker on colour, as it does not know this lake's colour script: `direction.md` and `approved/` win.
- On a fighter, an animal or a person its marks never allow drawing (FIRST RULE): they only say which painting to order again.
- Its first two reviews today are in `round6/review-causeway-screen.png` and `round6/review-covers.png`, with the words in `round6/reviews.md`.

Everything below holds for scenery and things. For animals and the people of the lake: no new hand work until the owner has seen today's.

The owner, 2026-12-26: Pixelize (http://127.0.0.1:8791/#agents) lets agents work on and edit any 2D pixel art "to ensure has high
quality work". The paintings come from ChatGPT; cutting them to game size left many of them muddy. This round every picture the player
looks at is gone over by hand, pixel by pixel.

`round5/pixel-craft.png`: left, our ruler, the horse (16 colours, whole dark outline, clear planes of light, middle and shade). Middle, the
clay jar as the cutter left it: 20 muddy colours in no order, no outline, black crumbs at the rim, a foot lit red. Right, the same jar after one careful stamp by the lead.
(It is even a little too smooth: old things keep stains, a chip, a dry patch. Clean pixels, never a clean new thing.)

## What to look for, in this order

1. Shape. At game size, is it clear at once what it is? A dark outline all round, one pixel, in the thing's own darkest tone (never pure black), open only
   where light eats it or where it joins its neighbour. No steps of 1, 3, 1, 2 in a slope that should run even.
2. Ends. Nothing cut: a root, twig, rope, leaf, plank or wall that stops at a straight edge gets its real end (thins out, breaks, frays) or goes behind something.
3. Crumbs and holes: islands of one to three pixels, pin holes, a purple or pink rim left from the backdrop, half-clear pixels on solid things.
4. Colours. Toning split one painted colour into dozens (`gl-gate-tree` has 281, `ed-dyke-c` 1220, `np-gold` 3380, the horse 16). In the CUTTER, as its last step, call
   `settled()` of `scripts/np_settle.py` (near 0.03; look, then choose between 0.02 and 0.045): about 16 to 24 for a figure or prop, 24 to 40 for a big piece. Lights stay where they are rare: an
   eye, a flame, a flower. Do this first, then repair by hand, as a hand repair is tied to the pixels under it.
5. Planes. Three to five tones a material, in clusters of three pixels and more; light from the upper left; the shade side leans cool, the light side warm. Lone pixels of another
   tone in the middle of a plane are noise: take them out, or make them a mark that means something (a crack, a chip, moss, a stain).
6. The one spot the eye goes to: a face, an eye, a carving, a knot, the lip of a jar. Give it its best ten pixels.
7. In a strip: `frames` shows how the drawing sits from frame to frame. A foot that slides, a head that jumps, a colour that flickers, an outline that comes and goes: mend it.

## What never to do

- No new figure, animal, prop or plant drawn from nothing. You repair and finish the painter's work, on the painter's pixels. A thing that is wrong as a whole is an order for ChatGPT, or it goes out of the scene.
- No light rim on every edge, no even rounded blocks, no smooth ramps, no gloss: that is the plastic look. Old, matte, chipped, uneven.
- Nothing brighter or louder than before: the calm of this round stays (`round5/decisions.md`).
- Not smaller, not larger, not shifted: size, place, frames and the walked edge stay, as code and other pictures count on them.

## How

1. Tools: load with ToolSearch `select:mcp__pixelize__open_picture,mcp__pixelize__look,mcp__pixelize__draw,mcp__pixelize__frames,mcp__pixelize__save,mcp__pixelize__undo,mcp__pixelize__report,mcp__pixelize__list_pictures`.
   Give the SAME `agent` name in every call (your order says which), so the owner can watch you on the Agents page. In a shell set `PIXELIZE_AGENT="<the same name>"`.
2. `open_picture` with the whole path of the picture in the game and `as_it_is: true`. Note its number: others have pictures open too; work only on yours.
3. `look` at an area of about 40 x 40 with `letters: true`, draw a small part (`stamp` with letters is the best brush; `recolour`, `fill`, `line`, `pixels`), study the before and after, mend or `undo` (only your own steps), go on.
   Use the colours that are in the picture.
4. `save` to a new file under your work folder (never over a file in the game; `overwrite` is not allowed).
5. Lay it in: `~/flux3-env/bin/python np_touch.py take <path under assets/> <your file>` from `scripts/`. It remembers each changed pixel in `touch/`. After any cutter runs again: `np_touch.py lay`; `np_touch.py check` tells what is missing.
   An indexed sheet (all of `sprites/enemies/`) takes only its own colours; after one, run `python3 tools/pack_enemy_sheets.py` from the worktree's root (look first at what it changes: only your sheet may).
6. Look at it in the running game at normal size, next to its neighbours, before you call it done.

## New in Pixelize 0.10.0 (26 December, 14:53): use it

The `mcp__pixelize__*` tools of this chat were loaded before it and do not know the new words. Call the new ones from the shell; both ways
work on the same open pictures, by the same numbers:

    python3 tools/px.py "<your name>" look '{"picture": 7, "area": [0, 16, 255, 31], "tiled": true}' <your folder>/px

It prints the text and the paths of the pictures it shows: Read them.

- `look` with `"tiled": true` repeats a picture or an area (at most 512 x 512) 3 by 3 and names where the seams are. DO THIS FOR EVERYTHING THAT REPEATS, before and after
  your repair: each ground tile and row of a kit (these are packed sheets with clear rows between: give the area of one row or one tile, never the whole sheet), a wall, a kerb, a moulding,
  a plank way, a creeper band, a far shore, a sky, clouds, a strip of water. A seam that shows, a stone cut in two, a mark that repeats so loudly that a player counts it: mend it.
  If only its left and right edges meet in the game, judge only those seams.
- `draw` has two new steps. `copy`: `{"do": "copy", "area": [l, t, r, b], "at": [x, y], "flip": "horizontal"}` lays the painter's own pixels somewhere else, also turned round
  (`flip` may be left out). `flip`: `{"do": "flip", "area": [l, t, r, b], "flip": "horizontal"}`. This is the best way to close a hole, lengthen a root, finish a leaf or break a row of twins with PAINTED
  pixels: copy a piece of the same painting, then fit its edge by hand. Watch the light: it comes from the upper left, so what you flip sideways needs its light and shade put right. Never two equal copies side by side.
- `move` is as before: it shifts all that is drawn in the area, inside the area, and what leaves the area is gone. So give the whole frame as the area, or, for a foot or a head alone, `copy` it to its
  new place (clear pixels of a copy leave what is under them) and clear what stays behind.
- Pictures stay open through a restart of Pixelize, but the undo steps do not: save after each good step. If a call says Pixelize is closed, wait a minute and try again; do not start or stop it, and close no window: the owner and other missions use it too.
- Other missions' pictures are open in the same window. Check the number and the NAME in each answer before you draw.

## Numbers

To find the worst first: `~/ComfyUI-Installs/ComfyUI/ComfyUI/.venv/bin/python3 <scratch>/tools/pixels.py <pictures>` (colours, twins that look alike, crumbs, pinholes, soft pixels, pink, bare outline, longest cut on an edge). Numbers find faults; your eye judges.

The artist of the ground looks with `tiled` at every sky, far band and water strip of the mission too: mends the seams of skies and bands, and lists those of the water strips for the water artist in `round5/polish-ground.md`.
The two judges use `tiled` on every repaired tile, and `frames` on every repaired strip.
