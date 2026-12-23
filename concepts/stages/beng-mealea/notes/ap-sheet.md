# The Ap's sheet: what the code plays, and the lines to change

**Her sheet is in** (`assets/sprites/enemies/ap.png`, drawn by `scripts/bm_ap.py`, 256 x 160, polished 2026-12-23);
the borrowed Djinn is out of the code. This stays as what the code asks of it, for the next time it is
drawn. Her light, ribbon, pool on the floor, marks and everything she looses are drawn apart from the
sheet: **only the head and the hair are on it**, no glow, no arc, no streak. A missing row shows `attack`,
and `boss-kits.test.js` and `ap-kit.test.js` fail.

Units: **s** = sheet pixel, **w** = world pixel, **t** = tick (1/60 s). She faces right.

## Frame and anchor

|               | As it is: 256 x 160, density 1        | Crisper, if she is drawn again: 384 x 240, density 1.5 |
| ------------- | ------------------------------------- | ------------------------------------------------------ |
| anchor        | the middle of her face, **(128, 69)** | the middle of her face, **(192, 104)**                 |
| head          | 53 s tall, crown row 35, chin row 88  | 80 s tall, crown row 53, chin row 132                  |
| hair's end    | row 138 at rest                       | row 207 at rest                                        |
| on the screen | 1 s = 1.5 screen pixels, uneven       | 1 s = 1 screen pixel, as the Naga Raja's               |

She is drawn at scale 1.5, so both are the same size in the game: head 40 w, crown to hair's end 77 w.
**The anchor is her face, not feet**: the game moves that point, turns her round it and hangs the light
behind it, so the face stays on it in every frame, also as the hair flies.

## Body points the code uses (`src/data/ap.js`, `AP_POINTS`; from the anchor)

| Point | units      | on the 256 x 160 frame | For                                              |
| ----- | ---------- | ---------------------- | ------------------------------------------------ |
| face  | 0, 0       | (128, 69)              | light, hurt box, swoop                           |
| mouth | +4.5, -5   | (137, 79)              | the far corner of her lips: the wisps leave here |
| crown | 0, +18     | (128, 33)              | the "!"                                          |
| hair  | +10 .. -35 | x 108-148, y 37-139    | hurt box (`hurtShape` in her type)               |

Her chin is not one point: `src/data/ap-chins.js` has it for every frame, ahead of and below her face, as her head
is turned there (`CHINS` in `bm_ap_eyes.py`), and `ap-chin.js` hangs the ribbon from it.

## The rows, in this order

`idle 16, walk 8, attack 1, hurt 4, ko 9, apSwoop 10, hairLash 13, apWisps 8, lightsOut 9, stoneFall 7, falseLights 8, apCaught 8, apFound 7, yield 12, setOff 2, turn 2, plunge 3, wound 2`

`src/data/enemies/heap-sheets.js` (`AP_STRIPS`) and `moves/ap-moves.js` hold the truth. `attack` and `ko` are
asked for by the tests and never seen: they repeat `idle` 0. What two strips share is one piece of the packed
sheet, so a frame shown again costs nothing.

| Strip           | Frame: starts at tick                                                                                      | Shows                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                         |
| --------------- | ---------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `idle` 16       | 9 t each, loops                                                                                            | calm, eyes half closed; a wave of 8 frames runs down her hair twice, a blink in the second. The bob is code                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   |
| `walk` 8        | 6 t each, loops, backwards as she drifts back                                                              | her drift: face tipped forward, hair trailing back, the locks under her chin and beyond it swept back too and swinging a little later than the rest. Seen most of all                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                         |
| `hurt` 4        | 4 t each, holds the last                                                                                   | 0 to 1 the round skull tipped back (`THROWN_BACK` in `bm_ap_dome.py`), one broad lock springing from all along her parting (`springs`) and one lifting off the back of her head (`lifts`, `bm_ap_figure.py`), its under side an arch clear of her brow, which two strands cross (`CROSSING`, the head `struck`); 2 her face comes round in seven eighths, eyes shut, the hair falling before it; 3 three quarters, the last strands still coming down. She is swept back by code                                                                                                                                                                                              |
| `apSwoop` 10    | 0, 10, frame 9 at 18, 24, frame 5 at 28, 32, frame 2 at 36 / **40** 3 to 5 loop to the end / 150, 157, 167 | 0 to 2 hair streams back, eyes open, 9 the way from 1 to 2; full of wind she draws back, and 4 w more in the last 6 t; **3 to 5 the dive**: all hair one streak behind her, a wave running back; 6 she stops and it rears up behind her; 7 to 8 it falls                                                                                                                                                                                                                                                                                                                                                                                                                      |
| `hairLash` 13   | 0, 6, 14, 22, 26, 28, 30, **32**, 34, 42, 48, 56, 70                                                       | 0 stance; 1 to 3 hair lifts and spreads wide, her face turning to profile; 4 gathered low behind; 5 through the bottom of its swing; 6 under her jaw; **7 rising past her chin, where the blow begins; 8 thrown down from her brow to a hero's waist, its ends 86 w before her face**; the locks of 7 and 8 run out to pale ends, the brightest of her hair, with dark gaps between them; 9 follow through, the light going out of them; 10 to 11 it bends and falls; 12 `idle` 6                                                                                                                                                                                             |
| twice (phase 2) | the same frames: 0 to 10, then 5, 4, 3 back the way it came, 4 to 6, **7 at tick 78**, 8 to 12             | no frames of its own                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                          |
| `apWisps` 8     | 0, 8, 18, 27, 38, 48, 58, 68                                                                               | 1 to 2 eyes wide open, hair rising from her crown; 3 lips parted; **at 30 three wisps leave**, straight out of her mouth for 6 t as a spark, then up; 4 held; 5 to 7 calm again                                                                                                                                                                                                                                                                                                                                                                                                                                                                                               |
| `lightsOut` 9   | 0, 8, 12, 15, frame 8 at 19 / frame 4 from 24, seen at 69, 75, 83, 110                                     | 0 to 3 eyes close, her hair folds in and she goes dark; 8 only the lines her light drew, the last of her to go, only ever added as light (`ap-lines.js`); not seen till 69; **4 flares up, eyes wide**; 5 to 7 calm, open to blows                                                                                                                                                                                                                                                                                                                                                                                                                                            |
| `stoneFall` 7   | 0, 10, 25, 35 / 45 to 111 frames 2 to 4 in turn, 8 t each / 111, 130                                       | 0 to 1 eyes wide; 2 to 4 hair lifted off her crown and spread, one wave running down it so it trembles; 5 to 6 it sinks, spent                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                |
| `falseLights` 8 | 0, 16, 30, 46, 61 / frame 3 again at 412, then 414, 418, 426                                               | 0 to 3 eyes close, hair folds in, dark; 4 only her lines, the last of her to go; 5 to 7 relit, her eyes still shut, as `lightsOut` 0 may follow at once                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                       |
| `apCaught` 8    | 0, 6 / 13 to 180 frames 2 to 5 in turn, 8 t each / 180, 190                                                | 0 her head held at the back, the hair flying on; 1 it comes down; 2 to 5 eyes shut tight, one unbroken cane round her head, a shudder; 6 the same cane broken in two at its bend, the halves springing off her; 7 two pieces of it falling                                                                                                                                                                                                                                                                                                                                                                                                                                    |
| `apFound` 7     | 0, 7 / 17 to 150 frames 2 to 5 in turn, 9 t each / 150                                                     | struck out of the false lights, no cane: `hurt` 2 and 3, then dazed: brows knitted over tight lids, her head tipped to one side in 2, level and 2 s lower in 3, to the other side in 4, level again in 5, her hair's ends a frame behind; 6 free. Struck at the edge of the picture she drifts in till all of her is in it (`hangDazed`). Four fireflies circle her crown (`ap-fireflies.js`)                                                                                                                                                                                                                                                                                 |
| `yield` 12      | 10 t each, once                                                                                            | 0 her eyes close; 1 the light of her face turns to cream, 2 the most of it and the shine of her crown, 3 all of it, the green-grey running down her hair lock by lock; 4 to 5 all warm, her hair folding in; 6 to 8 the same head made smaller, its line and rim drawn again and its face drawn by hand at that size, the gold coming into her hair from its sides and its ends up, lock by lock, last under her chin, where it parts and a gap shows from 7 on (or she wears a beard); 9 her face gone into the light, a rim of hair round it with its parting and its point (`bm_ap_small.py`); 10 a gold ember that ends in a point, 11 the bead, neither with a dark line |
| `setOff` 2      | 4 t each, between `idle` and `walk` both ways                                                              | her hair on its way from hanging to trailing. `src/sim/bosses/ap-drift.js` picks the strip by her speed along her facing: she walks only as she goes the way she looks, hangs (`idle`) as she drifts back, and turns round only while her hair hangs                                                                                                                                                                                                                                                                                                                                                                                                                          |
| `turn` 2        | 3 t each, once she has turned round                                                                        | her face from the front (`bm_ap_front.py`), both curtains hanging: 0 the flower still at the old side, 1 at the new. She turns only while her hair hangs, never out of a swoop with it streaming (`ap-turning.js`, `ap-turning.test.js`)                                                                                                                                                                                                                                                                                                                                                                                                                                      |
| `plunge` 3      | 4 t each, loops                                                                                            | takes the place of `apSwoop` 3 to 5 while she falls steeply (`swoop.falls` over 0.7, `ap-drift.js`): face tipped down, a profile of its own (`bm_ap_steep.py`), her eye wide and her lips parted, all hair up behind her along the way she came                                                                                                                                                                                                                                                                                                                                                                                                                               |
| `wound` 2       | with `hairLash` 7 to 9, when a stone stops it                                                              | the ends of her hair alone, 18 s under her face: five locks apart from each other, two run up the edge of a stone and three down it, 0 tight and as pale at the tips as `hairLash` 8, 1 letting go and dimmer. Anchored on that edge, not on her face, and drawn only where there is stone (`hair-at-stone.js`)                                                                                                                                                                                                                                                                                                                                                               |

The strike frames are bold. No strip needs a strike after a slash: every one has its times.

## How she is drawn to read on the dark court

- Hair in eight blue-green tones, bluer than the stones (`bm_ap_inks.py`): the middle of a lock (`#265d79`,
  `#397896`) is lighter than the wall behind it, the deepest tone lies only on the side turned from the light.
- A thin pale line just inside her outline, wherever the hair faces the upper left (`bm_ap_rim.py`): it follows
  the shape of the drawn frame, goes out toward a tip and is paler where a lock is broad. Round the whole of her it is
  a step paler still, with a dimmer one down her far side: her hair is nearly as blue as the court.
- The light of a blow is in the hair that strikes (`flashes`, `bm_ap_flash.py`): it begins on the outer edge of each lock,
  broadens toward the tip and leaves the last of it all pale; the creases between them open into dark gaps and they lay
  their shade on the hair under them (`bm_ap_mass.py`). Without it they were one mid-blue slab, as light as the stones.
- Every upright head has the same round crown with four combed strands and the band of light of `idle` (`bm_ap_round.py`).
- A lock ends in a point of its own, no two side by side as long, and the cane lies whole over all of her hair, which is
  cleared outside it row by row (`pressed` in `bm_ap_thorns.py`).
- Six painted heads and three drawn over them: `turned` (seven eighths, `bm_ap_faces_tipped.py`), `front`
  (`bm_ap_front.py`) and `lifted` (only the crown of the cap, so floating hair springs from her scalp).
- Her cap is a round skull with a parting (`bm_ap_dome.py`): every strand bends from it, also as her hair is thrown.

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
- A champei flower at her temple, five petals round a gold heart (7 px), is on every frame that shows it. `swept` in `bm_ap_edges.py` takes the dark
  crumbs of a pixel or two out of the finished frame; do not draw a detail that small in the hair.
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
- Every `at` in `bm_ap_strips.py` and `bm_ap_shots.py` is even: a pixel of hers is one and a half of the screen,
  so an odd offset gives a line another thickness in the next frame. The flower is stamped after the head is
  bent, never bent with it, and on an even column and row.
- The rooted hair (`ROOTED`) is `parted`: its middle lock has one tip, not two.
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

1. `assets/sprites/enemies/ap.png`, `packed/ap.png` and `src/data/enemies/atlas/ap.js`: `scripts/bm_ap.py`
   writes all three, with `src/data/ap-eyes.js` and `ap-chins.js` (`bm_ap_pack.py` packs them, a minute or two). All enemy sheets together may take 72 MB
   (`enemy-sheet-memory.test.js`), and with hers they take 68.8: a new frame has to be paid for with a shorter
   lock or a frame shared. Not `tools/pack_enemy_sheets.py`: it writes `atlas/index.js` anew and drops the aliases.
2. `src/data/enemies/heap-sheets.js`: `AP_STRIPS` (rows and counts) and the entry `ap` (frame and anchor).
3. `src/data/enemies/moves/ap-moves.js`: `frameAt`, one start for each frame, if a count changes. `yield` is
   spread over the 120 ticks of `yields.ticks` in her type by itself.
4. `src/data/ap.js`, `AP_POINTS`, and `hurtShape` in `types/ghost-bosses.js`, if the face or the mouth moves on
   the frame.
