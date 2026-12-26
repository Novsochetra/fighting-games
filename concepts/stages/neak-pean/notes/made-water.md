# Made: water

## How to use it

A zone's `flood` in the spec. All numbers are rises over the road; offsets are from the zone's left wall.

```js
flood: {
  look: 'pools',                      // edge, gallop, pools, conduit, island; none = the causeway's
  glints: 'glints',                   // gold; 'glints-pale' under a roof
  shade: 0.05,                        // how dark under a roof
  levels: [-12, -12, -12, -12],       // may be left out: a zone may have basins alone
  basins: [
    [at(13), at(23), 48],             // full to 48 all the time
    [at(29), at(42), [null, null, 4, 4]], // one for the start and one after each wave; null = dry
    [at(-10), at(8), -12, { look: 'gallop', over: true }],
  ],
}
```

A basin's fourth item: `look`, `glints`, `shade` where they are not the zone's; `over: true`, the water lies
before the ground under it too, as a lake's does (use it where the lake goes on in front of a bank); `falls:
false`, no fall is drawn where it ends over lower water (a zone that hangs a picture of its own there).

- Both ends lie on the zone's blocks (`gridOf`), or the water misses the drawn wall by up to 8 px.
- An end is a wall over the water; or a sill: bed no more than 8 under the level, and lower ground or water
  outside. There a fall is drawn by itself, to the higher of the ground and the water outside.
  `basin-rules.test.js` fails on anything else, as that is an upright edge of water in the open.
- A gap (`moats`, 'air') under a basin is its deep water. A pillar between two gaps is drawn drowned.
- A basin within a block of the end of its zone's own water is stretched to that end, and the next zone's
  water meets the basin's level there.
- It never stands more than 4 over the only floor of a wave still to be fought in it (a deck there counts as
  another floor). It fills or empties at 0.3 px a tick, and waits, 11 px over his floor, for a hero in it.
- A fighter out of his depth is set down on the lowest wall round it, never down into an empty pool beside it.
- Falling water (`fall` of ambient) ends on a basin by itself; over a dry one on its bed.
- A raider's `surfaceIn` spot has to lie in water that is there when the wave starts.

## What lies and swims under the line

Each scene has a first set in `src/data/backdrops/neak-pean-drowned.js`, by the scene's name. A zone adds its own in
its spec, written the same way; both are drawn, and its `floor` and `drifts` go before the shared ones:

```js
flood: {
  levels: [12, 12, 12, 12],
  drowned: {
    things: [
      [606, 'np-sunk-lintel', 216],           // offset of its middle, a piece of dressing, the row of its foot
      [640, 'np-weed-c', 214, 'behind'],      // 'behind': past the piers, seen only through the gaps
    ],
    shoals: [{ x: [580, 650], y: 192, count: 7 }], // to and fro between two offsets, round one row
    floor: { row: 198, spans: [[128, 1280]] },     // a strip of stones, whose silt lies 15 rows lower
  },
},
```

- Any piece of the mission's dressing will do, moving ones too. For the shared ones ask by name: `np-sunk-drum`,
  `-drum-tipped`, `-finial`, `-lintel`, `-jar`, `-stair`, `-blocks`, `-bell`, `-trunk`; `np-weed-a`, `-b`, `-c` (they
  sway); `np-stems-low`, `-mid`, `-deep` (lotus, roots and all); `np-bubbles`.
- Paint them in their own warm light. The water tints them by depth: do not paint them blue or draw them thin.
- A foot row left out is 218, just past the screen's foot. The last row of a picture has to be filled.
- `floor` lies on silt alone at every multiple of 128: end a span there, or behind a wall, and no end shows.
- A shoal: `count` 5 to 8, `ticks` for once to and fro (520), `start` its place in that, `within` how far it may flee.
  `aboard: true` counts from the stern of a gallop's raft, and it races along. Fish show only under the line.
- A gallop's floor goes by at `drifts` (0.55) of its speed, and its things come round every `loop` px (1024).
- A zone with basins alone has no water of its own, so no `drowned`: give it `levels`, or hang the piece in the scene.
- To hide an upright end of a water, stand `np-sunk-blocks` or a weed on it.

## How it is drawn (`src/render/scene/clear-water/`)

A backdrop asks for it with `clearWater: true` beside `flood: true` and `floodLooks: [...]`. Every other flood
is drawn by `scene/flood/` as before; `draw-water.js` picks. In this order:

1. Behind the road: the face, the body, and what lies `behind` (`lake-bed.js`).
2. Over the ground: the wet band, the lake floor, the drowned things.
3. Before all: the shoals (`shoals.js`), the tint in three steps, the light nets, the mirrors, the line, laps, falls.

- **Light nets** end at the sill of the wall that catches them (`sillAt` in `clear-beds.js`): none in a gap or an arch.
  `causticArch(x, width)` lies on the stones just over the line, brightest at its lowest row.
- **The line** is cut into stretches (`line-cuts.js`): bright in the open, `clear-meets` (darker, in steps) wherever a
  wall, post, jar, deck or hull crosses it. The pictures are looked along once each, two a frame, never on a rise.
- **Mirrors** (`clear-mirror.js`) lie only in the open stretches, in strokes of 4 and more px that thin out downward.
- **The tint** is `clear-shore` before a wall and `clear-depth` in the open; both change at the same rows.
- **The notches** beside a basin's walls are filled with the deep of the body (`drawNotch`), not a bright rim.

Cost of a frame in ms, a middle value of the settled readings, on a computer busy with other work:

| Place        | Round 1, calmer | Now without floor, things, shoals, cuts | Now, same minutes |
| ------------ | --------------- | --------------------------------------- | ----------------- |
| edge 480     | 1.12            | 1.37                                    | 1.57              |
| gallop 400   | 0.84            | 1.14                                    | 1.18              |
| causeway 572 | 0.86            | 1.22                                    | 1.32              |
| pools 300    | 0.73            | 1.10                                    | 1.20              |
| conduit 700  | 0.84            | 1.13                                    | 1.14              |
| island 150   | 0.86            | 1.17                                    | 1.29              |

So this round costs 0.05 to 0.2 ms. The first column is from another hour and an older scene: do not compare it.

## Pictures (`assets/backdrops/neak-pean/fx/`, by `scripts/np_water.py`; `weir-*` by `np_water_weirs.py`)

| Name                                                                   | Size                                                   | Row on the line        |
| ---------------------------------------------------------------------- | ------------------------------------------------------ | ---------------------- |
| `[look-]flood-0..3`                                                    | 384 x 104                                              | 8, its far edge        |
| `[look-]flood-back-0..3`                                               | 384 x 26                                               | 4, torn above it       |
| `[look-]clear-line-0..3`                                               | 384 x 16                                               | 8                      |
| `[look-]clear-meets-0..3`                                              | 384 x 16                                               | 8, the line at a thing |
| `[look-]clear-depth-0`                                                 | 384 x 104                                              | 0 is just under it     |
| `[look-]clear-shore-0`                                                 | 384 x 104                                              | the tint before a wall |
| `caustics-0..7`, `caustics-bed-0..7`                                   | 256 x 64, 256 x 6                                      | added, not laid        |
| `glints-0..3`, `glints-pale-0..3`                                      | 512 x 24                                               | added, not laid        |
| `weir-0`, `weir-lip-0..3`, `weir-foam-0..3`                            | 8 x 64, 16 x 12, 36 x 12                               | lip 6, foam 9          |
| `lake-floor-0`, `lake-floor-light-0..7`                                | 512 x 51                                               | silt from row 40       |
| `shoal-fish-0..2`                                                      | 10 x 4                                                 | swim, swim, turning    |
| ring, wade, wake, splashes, lap, surge, rush, wet, mirror, near, reeds | as in `np_water_marks.py`, `np_water_marks_painted.py` | there                  |

The body, face and line are cut from `i-deep`, `np-water-plane-b` and `i-lake` (`np_water_front.py`, `np_water_line.py`). One
file holds every zone's tones and how much is seen under them: `np_water_looks.py` (`LOOKS`, `FAR`, `SHARES`). To make a zone's
water darker or lighter, change it there and run `np_water_front.py`; `tools-look/calm.py` measures the foot of a shot.

Drowned pieces are dressing: `dress/np-sunk-*`, `np-weed-*`, `np-stems-*` and the floor by `np_small_bed.py`, `np-bubbles-*` by
`np_water_sunk.py`, the fish of the shoals and `air-darkfish` by `np_water_fish.py`.

The plain names are the causeway's look.

## Painted anew, 26 December: every splash, wave, wake, jet, fall and spray

No moving water in the mission is drawn by a script any more. Each picture is a piece of a ChatGPT painting in `chatgpt/rework/`,
put on whole pixels in the painter's own eleven inks (`np_spray.py`), cut, packed and set in a loop. Before and after of all of it:
`painted-water.jpg`.

| In the game                                                          | Painting                                                                        | Script                                         |
| -------------------------------------------------------------------- | ------------------------------------------------------------------------------- | ---------------------------------------------- |
| Sovanmacha's wave                                                    | `w-wave`: the great wave of its first row, its curls                            | `np_water_maiden_heave`                        |
| her swell; the veil that takes a blow                                | `w-column`, three standing looks; `w-ball`, row 3                               | the same                                       |
| her columns                                                          | `w-column`, all twelve looks                                                    | `np_water_maiden`                              |
| her jet, the smack of her fin                                        | `w-jet`                                                                         | the same                                       |
| her ball, how it breaks, the threads over her palm, the puddle, foam | `w-ball`                                                                        | the same                                       |
| the small crown on the pools' line (`maidenPlop`)                    | `w-spouts`, its crowns                                                          | the same                                       |
| who bursts out of clear water or dives into it (`jadeSplash`)        | `w-ball`, row 3; its first look from `w-spouts`                                 | `np_water_wash`                                |
| wake and bow spray of the raiders' rafts                             | `w-ball`, its low foam; `d-flood`, its front                                    | the same                                       |
| the Gallop: foam astern; bow wave and fan; great spray; hoof spray   | `g-wake`; `g-bow-b`; `g-sheet-b`; `w-spouts`                                    | `np_water_raft`                                |
| Baray's Edge: the sluice's fall; its spray, the basins' sheets       | `w-falls-b`, crest `w-overflow`; `d-falls`, `w-ball`                            | `np_water_edge`                                |
| the Causeway's weir: two mouths and a spout                          | `w-falls-b`, crest `w-overflow`, feet `w-falls`                                 | `np_water_causeway`                            |
| the Four Pools: what pours from every head; the weir                 | `w-spouts`; `w-falls-b`, crest `w-overflow`                                     | `np_zone_pools_spouts`; `np_water_pools`       |
| the Conduit: curtain, root fall; runnel                              | `w-falls-b`, crest `w-overflow`; `d-falls`                                      | `np_zone_conduit_falls`; `np_water_conduit`    |
| the raft ride: pours, the gate's mouth; gush, surge; tide, column    | `w-falls-b`; `w-gush`; `w-tide`                                                 | `np_water_rides`; `np_water_tide`              |
| the well brims over at the Island                                    | `w-overflow`, in its middle `w-overflow-2`; `w-falls-b`, a plume under the lake | `np_water_overflow`, `np_water_overflow_under` |
| the water running over a wall (`weir-*`)                             | `w-falls-b`, lip and crowns `d-falls`                                           | `np_water_weirs`                               |
| splashes, wade, wake, laps, surge and rush of whoever wades          | `w-wave`, `w-column`, `w-ball`, `d-falls`, `d-flood`                            | `np_water_marks_painted`                       |
| the Island's own wake, the small splash of a fish                    | `w-ball`; `d-falls`, its crowns                                                 | `np_water_small`                               |
| the leaping carp of the lake (`np-fish`)                             | `life-fish-r2b`; `d-falls`, its crowns                                          | `np_water_wash`                                |

- `np_water_pieces.py` holds the pieces they share (a length of falling water, foot, front, low foam, open water), `np_water_join.py`
  puts them end to end.
- `np_water_falls.py` holds every greater fall: eight bundles of threads out of `w-falls-b` (`BODIES`), 64 rows to a round, set side by side with clear gaps (`stream`); its crest,
  its foot on four beats, and six tones for each place (`EDGE`, `CAUSEWAY`, `POOLS`, `CONDUIT`, `CURTAIN`, `WELL`, `FLOOD`, `ISLAND`). To make a place's falls darker, change its row there.
- In the data a fall is `fallOf(name, { x, y, wide, to })` (`neak-pean-air-falls.js`), by its left top corner: one picture that runs down every tick, so it never flickers.
- `w-falls`, whose long bodies are plaited like ropes, gives its feet only. What is small and thin comes from `d-falls` (`np_water_bodies.py`).
- Still a few pixels by code, as small water may be: rings, glints, drips, the hiss of a candle, the refill's roll of foam, and the line.
- The strips' boxes, tells and ticks are as they were: only the pictures and the frames they are cut to changed.

## The falls and the well, cut on 26 December

The orders `water-falls-b.md` and `water-tide.md` are done (`chatgpt/rework/wanted/done/`): `round5/cut-water.md` and its sheet say what each picture became. The orders for Sovanmacha's roll, swell and
veil belong to her own artist.

## What the lake throws up

A zone with a `lake` says `wash: 'jade'`: boat wake, bow spray, leaping fish, splashes and foam in clear water
(`np-fish` in `assets/sprites/lake/`, `jadeSplash` in `assets/sprites/fx/`; wake and spray are the Gallop's own), and the
white day egrets. `egrets: 240` keeps that flock to the lake, so none fly in the drain; a scene that flies its
own birds over the lake can say `egrets: false`. A diver bursts out in `jadeSplash` on any road whose painted
theme says `clearPools: true`. Made by `np_water_wash.py`.

## What I set in the mission's own files

- `src/data/backdrops/neak-pean.js`: `clearWater: true` and `floodLooks`
- `specs/25-neak-pean-*.js`: each flood's `look`; the gallop's `wash: 'jade'` and `egrets: 240`; the conduit's
  `shade` 0.2 to 0.05; the causeway's deep basin `{ look: 'gallop', over: true }`
- `src/art/painted-themes/neak-pean.js`: `clearPools: true`

## The test road

`test/support/basin-road.js`: weirs down to both sides and into the lake, a pool between walls, one that
fills, one that runs dry, one with a pillar in it.

## What a scene can now drop, or should do

- Pools: `causticWall(196, 124)` and `causticWall(740, 92)` in `neak-pean-air-pools-water.js`; the basins light their
  own walls, and the second lies partly over open water.
- Conduit: the pier at 820 (`still('sill', 820, 158)` on the `front` plane) stands before the water, so its foot
  under the line is dry brick red. Hang it on a plane behind the water and it is tinted by itself.
- Causeway: its own silver fish where the shared shoals swim, and any net of light hung in a gap.
- Any scene: ghosts painted into a wall or a back to make the water look deep; name them in `drowned` instead.
- Gallop: the horse's picture in the water (`np-horse-mirror`) is still fine specks. `strokes` in `np_water_marks.py`
  makes broken strokes of a picture.

## Weak

- The line itself is nearly straight: long calm runs, a pixel up or down. Waves of any height are not in it.
- The lake at the edge and the gallop shows only 20 rows, so its three steps lie close together.
- The shoal that races the raft is small and tinted: it reads in motion more than in a still.
- A pool deeper than a wade hides what is painted behind it (its body is opaque): name it in `drowned` or hang it on
  the road's plane.
- On the first frames after a zone comes into view the line runs over some of its things, until all are looked along.
- `flood-surge` and `rush` are painted for this water but no zone calls them yet.
- The refill's roll of foam (`drawRoll` in `np-refill.js`) is a few pixels by code beside the painted burst.

## Round 5: dark, calm and clear

Before and after: `round5/after-water.jpg`. Mean value of the foot (rows 192 to 216) by `tools-look/calm.py`, 34 screens:

| Zone     | Wanted       | Now          | Near white |
| -------- | ------------ | ------------ | ---------- |
| edge     | 0.30 to 0.36 | 0.29 to 0.30 | 0 %        |
| gallop   | 0.30 to 0.36 | 0.35 to 0.36 | 0 %        |
| causeway | 0.30 to 0.36 | 0.29 to 0.36 | 0 %        |
| pools    | 0.30 to 0.36 | 0.29 to 0.33 | 0 %        |
| conduit  | 0.22 to 0.30 | 0.23 to 0.25 | 0 %        |
| island   | 0.33 to 0.38 | 0.33         | 0 %        |

In 8 ticks 7 to 22 % of the foot's pixels change (it was 26 to 36 %), and 2 to 4 % change much.

- No rays, no shafts and no level tint step are left in any `clear-depth` or `clear-shore`.
- Water over a sill hangs in the painter's own threads (`np_water_falls.py`), wet stone between them, and foams only where it strikes.
- The deep inks of a foot are lifted (`paler`), so no dark teeth stand between its foam.
- What of the lake's floor stands out of the water is dull and wet (`AGED` in `np_small_bed.py`), not yellow or brick red.
- The stones beside the raft's bay go down into the drain's own water by rows and end nowhere (`np_zone_conduit_raft.py`).
- The raft's laps on the Island's paving are two foam pixels at rest, and foam only while the raft slips in (`ride/raft-laps.js`).

Still weak:

- The great spray by the raft at 1:900 is two or three flat tones, larger than the painting it is cut from can carry.
- A shaft of light behind the Causeway's great gate (`dress/cw-beam-span`) ends level on the water: the Causeway's own.
- The shoal that races the raft is small and tinted: it reads in motion more than in a still.
- A pool deeper than a wade hides what is painted behind it (its body is opaque): name it in `drowned` or hang it on the road's plane.

## After the second judge — shared water

- The depth steps are broken: level runs of 12 to 40 px a row or three apart, with loose dashes (`ragged` in
  `np_water.py`); on what stands in the water they lie 3 rows lower (`LOWER` in `clear-sheets.js`).
- The drain's water glows: its own three tones and `shore` rows in `np_water_tools.py`; torch light lies on it
  (`CONDUIT_LIFE`), and it has a floor under its drowned pieces.
- A notch in a wall shows the flood's own water from the line down, shaded 3 px into the wall, not a flat bar.
- The causeway's stepping pillars stand on a bed of stones and weed (`neak-pean-drowned.js`).
- `np-sunk-lintel` is a carved beam in flat tones with a row of scrolls and broken ends (`carved_lintel`).

Weak:

- A drowned floor's face under a sunk walk still reads as one flat box where the walk's front ends level over it
  (causeway 2:850, x25-148 rows 184-216): a torn underside on `cw-lip-b` would break it.
- A notch is still a rectangle cut in the wall.
