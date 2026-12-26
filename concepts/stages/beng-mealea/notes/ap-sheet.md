# The Ap's sheet: what the code plays, and the lines to change

**She is painted by ChatGPT** (2026-12-26): eleven sheets, `chatgpt/rework/ap-*.png`, asked for in
`chatgpt/rework-29-ap.md` and `rework-30-ap-more.md`. `scripts/bm_new_ap.py` only cuts them: it draws nothing.
Her light, ribbon, pool on the floor, marks and everything she looses are drawn apart from the sheet: **only the
head, the hair and the thorns that hold her are on it**.

Units: **s** = sheet pixel, **w** = world pixel (0.75 w to 1 s, as she is drawn at scale 1.5), **t** = tick (1/60 s).
She faces right. One painted pixel is one sheet pixel.

## How the pictures become her sheet

- `bm_new_ap_cells.py`: the picture in a cell of a sheet, and the middle of her face in it (`SHEETS`), read off the
  painting by eye: her near iris is 3 s behind it and 2 to 3 s over it, her chin 18 s under it.
- `bm_new_ap_inks.py`: her thousands of near colours brought together to ten inks for the hair, ten for the face,
  twelve for flower and thorns and fourteen for the gold. Hair and face have inks of their own, so that the second
  half of the fight can turn the hair to jade and leave the skin (`turnedInks` in `art/ap-colors.js`).
- `bm_new_ap_shots.py`: a picture hung by the middle of her face at (128, 80) of a frame of 256 x 176; where her irises
  are (`IRISES`, for `src/data/ap-eyes.js`) and where her chin ends (`CHINS`, for `ap-chins.js`).
- `bm_new_ap_strips.py`: which picture each frame of each strip shows. The two frames that are not one picture: frame 3
  of `idle` and frame 4 of `stoneFall` wear the face of the picture before them (`looks`), and the last lines of her as
  she goes dark are the pale strands of `ap-dark` 3 alone (`lines`).

**The anchor is her face, not feet**: the game moves that point and hangs the light behind it, so the face stays on it
in every frame, also as the hair flies.

## Body points the code uses (`src/data/ap.js`, `AP_POINTS`; from the anchor)

| Point | units      | For                                              |
| ----- | ---------- | ------------------------------------------------ |
| face  | 0, 0       | light, hurt box, swoop                           |
| mouth | +4.5, -5   | the far corner of her lips: the wisps leave here |
| crown | 0, +18     | the "!"                                          |
| hair  | +10 .. -35 | hurt box (`hurtShape` in her type)               |

## Her light, and the second half of the fight

- The warm light of her end is laid over the court and hardly added to it (`LAID` in `render/fx/ghost-glow.js`):
  gold added onto blue-green stones comes out lime. The hot heart is the bead's own, not the glow's.
- At half her health she plays `apTurns` (no row of its own, `moves/ap-moves.js`): her light draws in, then flares.
  From then on her disc has a jade rim, her ribbon a second strand and the court a knee-high mist
  (`ap-look.js`, `ap-ribbon-light.js`, `fx/ap-mist.js`), and the mist climbs over the ends of her hair
  (`fx/ap-mist-round.js`). Her irises glow (`ap-turned.js`, their places in `ap-eyes.js`) and her frame is painted in
  other inks (`turnedInks` in `art/ap-colors.js`, `recolour.js`), so no second sheet: the two darkest of her hair stay
  blue and sink, jade is only in what shines, and her skin stays cold white. A hue laid over all of her made her the
  color of the court. A flash of white has none of it on it.
- What lies behind her is drawn by `ap-light.js`, what lies over her by `ap-over.js`. Her ribbon hangs over her hair,
  and goes behind her only where it would cross her face or mouth (`isOverFace`). While she lashes it is short and
  held behind her chin (`HELD_BACK` in `ap-ribbon.js`), and the mist round her parts for each blow.
- Out of a swoop her light grows round again over the whole recovery and the ribbon draws in by 0.14 w a link a tick:
  nothing of it may jump.
- The jade goes out of her in the first 10 t of her bow, before the first cream comes into her face: the two make green.
- Her title card is gone (`AP_ARRIVAL.card`) before her first lash.
- She comes in eight steps of 4 t (`GATHERS` in `ap-look.js`): added light goes as she turns solid, nothing dark is
  laid on her. From `AP_ARRIVAL.solid` on the ribbon grows link by link.
- The first four links of the ribbon stay 2, 5, 8 and 11 w under her chin in every state (`UNDER` in `ap-ribbon.js`),
  and the row they keep to tilts with her way down. In the first 8 t of a dive it is laid along that way, its end last.
- The ribbon never bends more than 34 degrees from one link to the next (`BENDS` in `ap-ribbon.js`), a link is 6 w long
  as it streams and 4 as it hangs, and streaming a wave runs down it, 4 w wide at its end (`RUNS` in
  `ap-ribbon-light.js`), its last third running out to one pixel: stiffer, it was a lance. From tick 150 it falls 2.4 w
  a tick and hangs by 183 (`ap-ribbon-swoop.test.js`).
- The ring of false lights turns 52 w over the floor (`AP_LIGHTS.over`), and none of its seats is lower than 42 w over the
  ground under it: struck on a raised side of the court she hung there with her face in the stone. What cuts her hair at
  a floor never cuts over her chin (`ap-found.test.js`).
- In a dive the disc and its oval lie along her way (`fallOf` in `ap-streak.js`), its white half as strong while she is
  steep. The streak and the edge of the lash have a jade picture each (`-turned`) for the second half.
- She keeps her face 50 w over whatever is under her as she lashes (`AP_HEIGHT.lash`), so no deck cuts her hair. The
  edge of the blow is an arc at the tips of her hair, drawn halfway between it and the height it strikes at
  (`seenAt`), as from over a deck her hair passes high. Beaten over a ledge, she comes up again in the last of her bow
  (`AP_END.clears`).
- Where her hair still meets a floor it ends in broad locks, each run out to a bent point with its dark line closed
  round it (`hair-on-floor.js`).
- The name of her great move keeps clear of the hearts and the coins (`ap-caption.js`).

## What a later change must keep

- A lash that a stone stops ends on it (`ai.stone`: where, its top, its foot): only the hair that meets its face is cut,
  what is over its top goes on over it, and its edge is lit for 6 t (`stone-struck.js`). The bright edge is left out when
  there is no room for it, she keeps 46 w off a near stone (the ground's; a lintel is over her hair, not in its way), and the chips fall on its far side. Chips and splinters never fly
  over her face: against its pale skin they look like wounds (`ap-lash.js`, `ap-thorns.js`, `ap-chips.test.js`), and the
  leaves of the court fall behind her (`beng-mealea-sanctuary-air.js`).
- Every `at` in `bm_new_ap_strips.py` is even: a pixel of hers is one and a half of the screen, so an odd offset gives
  a line another thickness in the next frame.
- The ends of the full blow (`ap-strike` 1) are 113 s before her face, and it hangs 4 s ahead: `AP_LASH.reach`.
- `apSwoop` starts with her face at least 60 world px from either side of the screen and no higher than y 83
  (`AP_SWOOP.inside`, `AP_HIGHEST` in `data/ap.js`); beaten, she sinks to y 130 (`AP_END.under`), clear of the
  words over the court.
- The way she will come is a run of motes (`ap-way.js`) and the thorns that will catch her light up
  (`ap-thorn-light.js`). No black edge on either.
- The streak behind her is painted at 0, 25 and 45 degrees (`bm_fx_ap_moves.py`); `ap-streak.js` picks one by the
  slope of her flight and puts it out as she levels off.
- The mist is two painted banks (`bm_fx_ap_mist.py`) that slide against each other, half gone over the thorns.
- `HELD_BACK` in `ap-light.js` keeps the stones close behind her darker than her face (`AP_COLORS.palest`). It goes
  as her light flares; the flare itself stands behind her, with only thin rays before her, beside her face.

## The lines to change

1. `assets/sprites/enemies/ap.png`, `packed/ap.png` and `src/data/enemies/atlas/ap.js`: `scripts/bm_new_ap.py`
   writes all three, with `src/data/ap-eyes.js` and `ap-chins.js` (`bm_ap_pack.py` packs them, a minute or two). All enemy sheets together may take 72 MB
   (`enemy-sheet-memory.test.js`), and with hers they take 68.8: a new frame has to be paid for with a shorter
   lock or a frame shared. Not `tools/pack_enemy_sheets.py`: it writes `atlas/index.js` anew and drops the aliases.
2. `src/data/enemies/heap-sheets.js`: `AP_STRIPS` (rows and counts) and the entry `ap` (frame and anchor).
3. `src/data/enemies/moves/ap-moves.js`: `frameAt`, one start for each frame, if a count changes. `yield` is
   spread over the 120 ticks of `yields.ticks` in her type by itself.
4. `src/data/ap.js`, `AP_POINTS`, and `hurtShape` in `types/ghost-bosses.js`, if the face or the mouth moves on
   the frame.
