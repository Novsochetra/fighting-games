# The Fallen Galleries, painted

Zone 3, all of it: world 5040 to 6300 (offset = world x - 5040), with the way he falls into it and the first road of the Lily Moat.
Every stone, pillar, rope, lamp, tree and cloud is cut out of ChatGPT's paintings in `chatgpt/rework/` (every fourth pixel, one
painted pixel to one world pixel). The scripts cut, move, turn, mirror, repeat painted rows, grade, reduce the colours and pack;
none of them draws. The near water is the game's own code, in the brown of `gal-scene.png`, and so are the cracks of the weak slabs.

The owner approved one screen, the split tower at camera 283; it is the measure for all others.

`galleries-newest.png` is the split tower in the real game at 400 ticks, `galleries-newest-fight.png` with the raiders,
`galleries-newest-fallen.png` with both weak slabs gone. The `galleries-sheet*.png` hold only the stones, as the runner lays them.

## Run it again

From `scripts/`, with `PYTHONDONTWRITEBYTECODE=1`:

```
~/flux3-env/bin/python pk_hall_painted.py                  # all of it
~/flux3-env/bin/python pk_hall_painted.py halls light 283  # some parts, and the sheet of one camera
~/flux3-env/bin/python pk_hall_painted.py check            # only the sheets and their checks
```

It gives the same pixels again. Then it lays the stones of the whole zone, from the landing to the moat's near quay, as the game
does, cuts a sheet out of them at the cameras 0, 123, 283, 443, 599, 735 and 876 (`galleries-sheet.png` is 283,
`galleries-sheet-599.png` 599) and says of each where a walked row has a hole, where the ground kit would be seen, where a joint
has become a black lump, and where magenta or purple is left. It prints nothing more when all is well.

The parts hang on each other in one place: the pour of light. After a change to `_fall_light` run `fall landing west vault jars glow`;
after one to `evening-early` run `fall` too, as the storm in the torn corner of the shaft is that plate at column 150.

The places are in the game's lists, and the sheets read them there (`pk_hall_painted_lists.mjs`): `SPLIT_TOWER` and `TOWER_FLOOR`
in `23-preah-khan-gallery-dress.js`, what lies left of the tower in `-gallery-west.js` and right of it in `-gallery-east.js` (their
pictures in `preah-khan-gallery-west-pieces.js` and `-east-pieces.js`), the last tower and the gate in `23-preah-khan-moat-dress.js`,
the lights on the water in `23-preah-khan-gallery-lights.js`, the sky in `preah-khan-gallery-scene.js`, what lives in the air in
`preah-khan-gallery-air.js` and `-drift.js`.

A new piece is saved by `kept()` (`_keep`), which prints its line for the list: `camera` is the offset of the picture's first column
(283 if none is given), `top` the row of its first, `anchor='left'`, `behind=False` and `sink` as it is laid, `zone=MOAT` for the
moat's list and `folder='moat'` for its folder.

## Where each piece comes from

### The fall, the landing and the hall (cameras 0 to 262)

| Piece in the game                                                                                                                         | Painting                                                                                                                            | Script                                                   |
| ----------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------- |
| `wall/fall-shaft`, rows 62 to 467                                                                                                         | whole stones of `wall-face-2`; the blocked door `wall-things-2`, `-left`                                                            | `_fall_wall`: `_fall_upper`, `_fall_plain`, `_fall_door` |
| `wall/fall-shaft`, its last screen                                                                                                        | `gal-fall`, each course moved until its band of light is one with the rest; its last rows are laid with the landing's               | `_fall_foot`, `_fall_light`, `_scene`, `_behind`         |
| `wall/fall-shaft`, where its walls meet (rows 62 to 108 and 463 to 536); `wall/fall-across`, two stones over the foot of the kit above it | whole stones of `wall-face-2`                                                                                                       | `_fall_across`                                           |
| `wall/fall-stones`, what comes down with him                                                                                              | twelve whole stones of `gal-landing-parts`, `gal-landing`, `-2`, `gal-roofs-2`                                                      | `_fallen`                                                |
| `landing-wall`, one picture for the landing and the hall (offsets 14 to 192)                                                              | whole courses of `gal-landing` in the light they are painted in, the pour among them                                                | `_landing`, `_behind`, `_scene`                          |
| `landing-front`, `hall-front`, one wall cut in two at offset 128                                                                          | `gal-landing`                                                                                                                       | `_west_fronts`                                           |
| `landing-arch`, the inside of the low arch                                                                                                | stones of `gal-landing-parts` and `gal-landing`, dark, lit round the lamp in steps                                                  | `_landing`                                               |
| `drain-lamp-0` to `-2`                                                                                                                    | the lamp on its block of `wall-things`                                                                                              | `_landing`                                               |
| `fallen-slab`                                                                                                                             | `gal-landing`, a broken length of its lowest slabs                                                                                  | `_west`                                                  |
| `pillar-hall-west`                                                                                                                        | `gal-landing-2`, its shaft some rows shorter, in the grain of the pillar of `gal-landing`                                           | `_west_pillars`                                          |
| `pillar-hall-east`, 81 high from row 71, its head's first row twice                                                                       | `gal-landing`, its grain put in by hand                                                                                             | `_west`                                                  |
| `jamb`, the outer wall's edge he comes down past                                                                                          | the left edge of `gal-landing-2`, from row 112 on whole wider stones; in the last screen of the shaft whole stones of `wall-face-2` | `_west_jamb`, `_fall_sides`                              |
| `vault`, `roof-plug`                                                                                                                      | the sheet `gal-landing-parts`; the vault's torn left end `gal-landing`                                                              | `_vault`, `_vault_band`                                  |
| `hide-jars`, the raider's cover                                                                                                           | `gal-landing-parts`, in the brown clay of the split tower's jars, in half tones, with the painting's pits and specks                | `_jars`                                                  |
| `fx/shaft-landing`, the pour's breath                                                                                                     | what the painted pour adds to the same wall without it                                                                              | `_glow`                                                  |
| `gleam-drain`, the lamp on the water                                                                                                      | strokes under the arch of `gal-landing`                                                                                             | `_shown`                                                 |

### The split tower (camera 283)

| Piece in the game                                                  | Painting                                                                     | Script                                      |
| ------------------------------------------------------------------ | ---------------------------------------------------------------------------- | ------------------------------------------- |
| `evening` (sky)                                                    | `gal-scene`; the storm behind its tower, and the low sun, `gal-far`          | `_sky`, `_open_sky`, `_seam`, `_sun`        |
| `evening-early` (sky over the landing, cameras 0 to 235)           | the same, a tenth dimmer, without the sun                                    | `_sky`                                      |
| `evening-court`, `evening-court-ripple` (far wood, pillars, water) | `gal-scene`; what its halls and tower hide, `gal-far`                        | `_court`, `_court_wood`, `_court_water`     |
| their end past column 473, seen from the court alone               | the same row with two pillars broken off and another crown                   | `_court_far`                                |
| their west end, the broken edges and the sun's way on the water    | the same row moved; `gal-court`, the strokes under its arch and in its door  | `_court_end`, `_court_edges`, `_court_path` |
| `split-cell` (beam, back wall) and `split-seat` (pedestal)         | `gal-scene`, 6 rows lower                                                    | `_split`                                    |
| `split-west`, `split-east`, the storeys                            | stones of `gal-tower-2`, course by course                                    | `_tower`, `_courses`                        |
| their mouldings                                                    | `gal-scene`                                                                  | `_mouldings`                                |
| their lowest storey; `low-wall-west`, `-east` beside the pillars   | whole stones of `wall-face-2`                                                | `_walls`, `_halls`                          |
| both halls between their pillars                                   | `gal-scene-2`, each bay in one piece; under the lamp stones of `wall-face-2` | `_bays`, `_halls`, `_walls`                 |
| `low-window`; the flame `oil-bracket-0` to `-2`                    | `gal-scene`, the lit water behind the bars; `gal-scene-2`                    | `_lights`, `_bays`                          |
| four `pillar-...`                                                  | `gal-scene-2`, the shafts some rows shorter                                  | `_pillars`                                  |
| `low-roof-west`, `-east`, `pk-slab`, `pk-slab-b`                   | `gal-roofs-2`, some stones of `wall-face-2`                                  | `_roofs`, `_roof_*`                         |
| `low-heap`, both `low-kerb-...`, `court-first-step`                | `gal-roofs-2` and `wall-face-2`; three tilted stones of the heap `gal-scene` | `_ground`                                   |
| `hoist-loaded`, `hoist-empty`                                      | `wall-scene-c`; the sling round the stone `gal-roofs`                        | `_hoist`, `_load`                           |
| `crane-lintel`, `-wet`: its stone, on the hook and in the bay      | the bare stone of `gal-roofs`                                                | `_load`                                     |
| `crane-lintel-shown-0` to `-3`: that stone on the water            | strokes of the heap on the water of `gal-scene`                              | `_load`                                     |
| `fx/roof-chunks`                                                   | eight small stones of `wall-face-2`; a length of the band of its landing     | `_chunks`                                   |
| `gleam-split`, `gleam-oil`                                         | the light on the water of `gal-scene`                                        | `_light`                                    |
| `gleam-west`, `gleam-east`                                         | heap, pillars, window and tower on the water of `gal-scene`                  | `_light`                                    |
| `fx/split-ray`                                                     | what the beam of `gal-scene` adds to the dark beside it                      | `_light`                                    |

### The court, the last tower and the gate (cameras 360 to 1000)

| Piece in the game                                                            | Painting                                                                                                                                          | Script                  |
| ---------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------- |
| `fig-door`                                                                   | the scene `gal-court`; the roots that hang in the door `gal-court-parts`                                                                          | `_door`, `_door_cut`    |
| `hide-pediment`, the fallen gable, the raider's cover                        | `gal-court-parts`                                                                                                                                 | `_gable`                |
| `court-west`, `court-east`, with the stair                                   | single stones of `gal-court` and `gal-court-parts` on the game's rows                                                                             | `_east`, `_east_stones` |
| the two low arches in them                                                   | their whole rings, `gal-court-parts`, the halves set farther apart                                                                                | `_east_arches`          |
| `fx/door-sun`, the sun in the door                                           | the light behind the door of `gal-court`                                                                                                          | `_glow`                 |
| `gleam-arch`, the gold under the arch                                        | strokes on the water of `gal-court`                                                                                                               | `_shown`                |
| `last-tower`                                                                 | the sheet `gal-tower-parts`, on the column where the two skies change; the band over its door is one lotus petal of `gal-last-tower`, seven times | `_last`                 |
| the block for the cups in it                                                 | its block between two coping stones of the sheet: a slab and a foot                                                                               | `_last` (`ALTAR`)       |
| `cups-three-0` to `-2`                                                       | three of the wall's oil cups (`wall-things-left`)                                                                                                 | `_last`                 |
| `gleam-cups`, their light on the water                                       | strokes on the water of `gal-last-tower`, which PixelLab made shimmer (`pk_pixellab_light.py`)                                                    | `_shown`                |
| `moat/water-gate`                                                            | `gal-tower-parts`, the ragged dark along its shafts made straight, the stain both posts had only on the right one                                 | `_gate`                 |
| `step-lamp-0` to `-2`, on the steps right of it                              | the oil lamp of `pk_shared_flames.py` (`old/wall/oil-lamp`) in the clay of the two big jars                                                       | `_steps`                |
| `gleam-step-a`, `-b`, their light on the water                               | the lower strokes under the cups of `gal-last-tower`                                                                                              | `_steps`                |
| `build/rework/old/moat/near-quay`, up to offset 1248, for the moat's scripts | whole stones of `gal-last-tower`, two step stones of `gal-tower-parts`                                                                            | `_road`                 |

Five pieces were mended by hand in Pixelize, pixel by pixel in their own colours (`chatgpt/rework/mended/`): `broken-pots`,
`crane-lintel`, `roof-chunk-small`, `roof-chunk-band-torn` (dark dots off its upper edges, one moulding clearer, and one end torn;
`roof-chunk-band` is the same before that end was) and `pillar-hall-east` (grain, one joint and one chip in a shaft that was one flat tone). The scripts read these and no longer cut them.

Two parts bring what other scripts made to the colours of this zone: `_dust` the two splashes (`pkSplashBrown`, `pkPlopBrown`), and `_drain`, which
`_road` calls, the water that runs out under the terrace (`old/galleries/drain-*`, saved in `old/moat/`), from teal to the brown of these pools.

The jars and pots on the split tower's screen are the wall's (`pk_wall_painted_goods.py`), chosen by `look`: 38 on the left roof, 40 on the
heap, 30 in the left hall, 34 on the right roof, no two alike in one view. The roped stone is too pale
here. Left and right of it stand 42 (offset 229 in the hall, 722 by the door, 1116 on the terrace) and 40 (1182,
on the terrace). The tall jar by the door hides the lower
third of its left post, whose chip and head stay seen.

What is left of a broken one is ChatGPT's own (`gal-court-parts`, `pk_wall_painted_shards.py`): the neck of the slim jar for 31 and
33, the foot of the jar with wide shoulders for 39 and 43, of the low pot for 35 and 41, with two of its nine shards beside it. The
script takes them off the magenta, whose light stands as plum inside the pots, and lays them in the tones of the whole pot; a few
pixels of their rims were mended by hand in Pixelize between the two (`chatgpt/rework/mended/broken-pots.png`). Two of one form
are turned over or have other shards. 43 has none at its right, as the hall's floor ends 11 columns past it. Jar 30 has its own
darkest tone as a line over its mouth and left of it, and 31 all round, or they are lost before the pillar and the wall.

## The stones

A stone has eight tones out of the ramp of its kind: the six of `DUSK` and halves between them (`BREAKS` and `HALVES` in
`_roof_stones`). Half of a painted face lies within a twentieth of its middle light, so with wider steps all of its marks go and it
looks like plastic. A measure for it, in windows of 12 by 8 pixels, moved by 2: more than 60 % of one colour in no more than 2 % of them (the
approved wall, `sample-new.png`, has 2.4).

A joint is `JOINT` in `_roof_stones`, L 13 to 14, as in the approved wall; darker is only the hollow right under a roof and the
line round what hangs. Of the stones 3 % are under L 12, of the slabs, which have that dark line, 9 to 11 %.

Lightness (L) in the real game, the mean of a part: the left hall 26 with its window, the right one 28 with its lamp; the tower's
feet 30 to 32, its storeys 33 to 35; the slabs 28 to 29; the far water 25 at its last rows, the near water 21 at its first.

## Why it is as it is

What was looked at in the running game, and what is to be kept when a piece is made anew.

**The way down and the landing**

- They are laid on one layer (`_scene`), so the ride's last picture is the landing's first, to the pixel. One wall stands behind the landing and the hall
  (`landing-wall`), and its light is the painted one.
- No stone is made higher by repeating rows: that leaves upright streaks and teeth along its sides (`FOOT` in `_fall_across`, `ACROSS` in `_behind`).
- No level joint goes from one side to the other. Under the Outer Wall's kit two whole stones reach up over its broken foot, a picture of their own,
  `wall/fall-across`, laid over the seam and behind him (`join` in `preah-khan-wall-rides.js`), as the game draws that kit over the shaft. Two more cross the
  joint under the next course (`ROOF` in `_fall_across`), and two the one where the plain wall ends and `gal-fall` begins (`FOOT`). Behind the kit's lower
  edge lies its joint (`BEHIND_THE_SEAM` in `_fall`).
- Over row 459 the wall's own long stones go out through the screen's left edge; the outer wall's edge begins there as it stands beside the landing
  (`_fall_sides`).
- What falls has no ring round it, only a broken brown line at its foot (`_fallen`, `_chunks`; `_fall` gives the small stones in the dust a dark side). None
  comes to rest left of column 22, no dust lies on the outer wall (`wall` in `preah-khan-wall-rides.js`), and the crumbs raise none. Behind a falling stone
  come none to three single grains, each at its own distance and side (`crumbsOf` in `floor-stones.js`): a chain of dots reads as a string. The grit is single
  grains too (`fall-grains.js`).
- The gap in the vault: every course ends at another column (`AT_THE_BREAK`), so it is no box. Stones sit here and there on the carved band (`SITTING`,
  `ON_THE_BAND`), so its joint is no ruled bar, and the evening on its right end is broken (`NOT_LIT`).
- The plug that shuts the hole is a length of the carved band, wedged between both broken ends at rows 60 to 65 (`PLUG_ENDS`). What is left of it lies
  long side down over stones of its core (`PLUG_CHUNKS`, the ninth row of `roof-chunks`), two rows over the floor, so its carving is seen.
- The ledge is seen under his feet as far as it goes. The jars and the west pillar go into the shade in half tones, with pits, specks and grain; two stones
  behind the big jars are darker, so that the raider who leaps out there is seen.

**The split tower**

- Two values: dim halls, and a lighter tower foot with an edge of its own. The pillars stand out before calm walls, whose stones are ChatGPT's own bays,
  whole, so that the lamp's light lies on the stones round it in painted steps; the game's halo is only its breath.
- The mouldings are thin, jointed and close to the wall, with gold at the split alone, so nobody takes them for a step. Every stone fills its own room
  in its course (`_courses`), so no joint is ruled.
- One water: the far one darkens downward, the near one begins as light and darkens in four steps (`fade`, `lap` and `wet` of `pools.hall` in the theme;
  without a `fade` a pool is plain). It shows the four pillars and the window upright: heap, pillars and bars go five rows at once, one column at the most
  (`HALL_ROCKS`). The lights on it stay before the split, the arch and the stair (`stays` in `glints.js`), or they come round again on every screen.
- The lamp hangs clear over the head of the runner who waits there. The bird stands on the arm, clear of the rope.
- Under the walked stones of both slabs hang two or three broad flat blocks with a broken underside. Cracks follow each slab's own place and take another way in
  every joint (`stone-warning.js`, `BENDS`), brown, not yellow (`STONE_BREAK_COLORS`). Each roof breaks into other stones than its twin (`ROOF_BREAKS`,
  `lies` and `over` in `stone-breaks.js`), and the heap of the left one is long and low, that of the right one short.
- The hoist's stone is one worn block with chipped corners in a sling of two ropes. In the bay it stands behind a broken edge of water (`drawWaterEdge`), with
  a stepped wet line and short strokes of itself before it (`propStoneShown`).
- When the right slab is gone, the wall behind it ends in two broken stones.

**The court, the last tower and the gate**

- Under both arches of the court a course of stones goes on under the water (rows 206 to 216), as the near water shows 15 % of what lies under it and the
  bare fill there has upright edges. The ends of the walls run slantwise under the water for the same reason (`SOONER` in `_west_fronts`, `LATER` in `_east`).
- The roots in the fig door are two unbroken strands that come out of the end of the great root on the lintel and hang clear of the post and of the sun
  (`STEM`, `FURTHER` in `_door_cut`).
- The gold on the near water under the great arch is there only while the sun's path is seen in the arch behind it, cameras 556 to 640 (`seen` of a zone's
  `glow`, `zone-lights.js`).
- Right of the split tower the far wood stands higher and the row of pillars ends in steps; the far gallery ends behind the door's left post (`WEST_END`), so
  no strip of bare sky stands beside either.
- The band over the last tower's door is a row of whole lotus petals (`petals` in `_last`); smaller marks read as letters. The block before the closed door has a
  slab and a foot. The light of its cups and of the two lamps on the steps is `halo-oil`, in flat steps, weak: a stronger one is a round disc on the water.
- The posts of the gate have straight edges, one chip and the evening on their right side, broken and weaker toward the foot (`UNLIT`, `WEAKER`), and no
  two the same stain (`STAIN`). Under the terrace the drain's mouth ends on the pool's row (197), or the lake shines through.

**What bursts and what is thrown up**

- Everything thrown up on a floor is brown (`debris` of the theme, `rubbleDust`, `burstLooks` of the zone, `addZoneBurst`, the `...Stone` strips under feet,
  `STONE_FEET` in the moat, which begins on the same stones). The ring of a drop is no lighter than the pool's own strokes (`poolRings`), and splashes no
  lighter than the evening on the stones (`crest` and `cup` of `pools.hall.wade`), but for one drop of each.
- Clay breaks into clay (`goods-pieces.js`). The looks 30 to 43 stand on the Outer Wall too: who changes one changes both zones.
- The roller's stone is the road's (`road-screen.md`), in this zone's dust (`pkShardsBrown`).
- The dust a raider throws up out of a cover (`dust-burst-stone-0..5`) and the dust a broken stone drives over the floor to both sides (`dust-ring-0..8`)
  are PixelLab's (`pixellab/dust`, `pk_pixellab_dust.py`; words and seeds in `pixellab/orders.md`). The burst is only a shade off the dark stones (`DUSK`):
  in paler tones its strokes look like planks. It is one low torn lick for one picture, then a narrow grainy heap (`SETTLES`), half a tone lighter as it
  is thrown up (`RISING_DUSK`) than while it sinks on the jar's lip (`SETTLED_DUSK`), and what lies beside the lip falls past it: 6 pictures in 24 ticks. Its
  foot is cut along a torn cloud's (`torn_foot`), as the fallen pediment slopes and a level foot hangs over it like a slab. It is drawn behind the raider
  (`DUST_TELL` in `preah-khan-weather.js`). The halves of the ring are set nearer to the middle than they are painted (`RING_NEARER`), so that none hangs past
  the end of a ledge, and from its fifth picture on it falls apart into clumps (`RING_ENDS`).
- What a slab strikes out of the floor (`stone-burst-0..8`) and what pours out of the roof (`stone-spill-0..8`) are PixelLab's too
  (`pk_pixellab_stone_dust.py`), in the ring's tones. The burst is one uneven heap that falls in on itself, no higher than 23 rows, so that the fallen stone
  is seen behind it. The spill is four streams of dry dust; their smooth heads lie under the Outer Wall's low torn dust (`TORN`). From its fifth picture on
  the streams break up, fall and thin out into grains (`TRICKLES`), and none falls past the floor (`until` in `render/scene/breaking/break-dust.js`).
- What goes down with him through the foot of the hall (`wall/gap-puff-0..6`, `pk_pixellab_roof_dust.py`) is two of those torn clouds, one off each lip of
  the hole, in the brown of its stones: they thin, sink and fall to grains.

## Light, life and water of the whole zone

- What is painted is what is seen: no wash, haze or grade lies over the new stone. The game adds only a breath to a painted light
  (`shaft-landing`, `split-ray`, the halo of each oil lamp) and the strokes on the water (`ON_WATER`).
- The sun in the door hangs in the far layer (`parallax` 0.25) and comes and goes with the camera: `seen: [500, 576, 650, 770]` of a
  light sprite (`light-sprites.js`), so it stands in the open door at the last fight and nowhere else.
- The near water turns to the moat's between cameras 880 and 960, late and on the empty road: `poolTurn` of the scene
  (`pool-colors.js`).
- The ground kit under the zone is the bare fill up to offset 1120 and up to the quay in the moat's list (`materials`), or its
  leaf heaps and petals were seen between the painted stones.
- Drips fall from the finished undersides: offsets 56, 489, 752 and 848. Grit runs from the vault at 114, down to the step's row 136, and at 194. The smoke of the
  three cups rises at 1034.
- The hidden raider behind the gable leaps to `cover + tuft`: the `tuft` in `23-preah-khan-tells.js` is a rule of play, not only a
  tuft. It is `[-9, 6]` so that he lands at offset 791.

## Not out of a painting of this zone

- The water under the terrace, the splashes and the two lamps on the steps: `court-screen.md`, "Still from a script".
- The ration's crate at 444, the raiders and the birds are the game's.
- Pots at 407, 722 and 1182 count as sack and basket, for their loot and their sound.
