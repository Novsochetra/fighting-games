# Sambor Prei Kuk: the pieces, for whoever places them

Everything below is in the dress, deck and light lists already (`src/data/backdrops/sambor-prei-kuk-dress*.js`,
`-decks.js`, `-lamps.js`): place it by name. Sizes are w, one picture pixel to one w. Pictures of all of it:
`../sheets/pieces.png`, one sheet a group beside it. Made by `../scripts/sp_dress*.py`, `sp_covers.py`,
`sp_lamps.py`, `sp_life.py`, `sp_decks.py`, `sp_fx.py`, `sp_breakables.py`; `sp_pieces_sheet.py` writes the
sheets and the size list again.

## Spare pieces (2026-12-22)

What no zone places is out of the game, so that no phone loads it: 211 pictures lie in `../spare/`, in the folders they
had, and their names are off the lists. A name below that is not in the lists is one of them (`ls ../spare/dress`). To use
one, copy it back to `assets/backdrops/sambor-prei-kuk/` and put its name on its list. Some scripts start from one of these
stills (`bamboo-clump`, `tower-octagon`, `mo-niche`, `dig-far`, `dig-mid`): copy it back while the script runs, then take
it away again, as `sambor-prei-kuk-pieces.test.js` fails on a picture that nothing loads.

## How to place them

- `[offset, name]` stands it on the ground, `[offset, name, 'top']` on the **highest** deck there (a ledge over
  a deck takes it), `[offset, name, 36]` that many w over the ground, a negative number down the face.
  First in the list is furthest back. Still pieces are drawn under every living or burning one, so a pair of
  oxen or a torch at the same spot always comes out in front of a cart, a tower or a tree.
- Standing pieces carry their own shadow (two rows, one cover) and a few blades or crumbs of their zone: no
  `contact-*` piece is needed. `*-grass*`, `*-thorn`, `*-reeds` have none over the foot: strew them.
- The Dig is dark: use `di-pediment`, `di-colonette`, `di-pedestal`, `root-column-dark` there; the `cv-` stones
  and `root-column` are for daylight.
- The layers already show the eight-sided tower, the palace wall and the fig tower far back. `tower-octagon`,
  `palace-wall`, `tower-fig` are the same things near: one or the other on a screen, not both.
- **On a face:** `[offset, 'wall-niche-moat', -44]`: the number is how far the picture's foot is under the walk
  line. `fall-24|32|48` start at the lip when the number is their own length: `[offset, 'fall-32', -30]`.
- **Hung:** `[offset, 'hang-root', 'hang']` from an underside, `'sky'` from the top of the screen. The engine takes
  the longest of the family that ends 24 clear of the floor: name the family (`hang-root`, `hang-fig`, `hang-creep`,
  `hang-fringe`), not a length. They sway. `hang-root` and `hang-fig` hold on with five rows of knuckles and fingers that lie on the
  stone over the underside (`sp_hang_roots.py`, the roots `fall-fig` too): hang them where that stone is to be seen, never at a hollow's top
  in front of a wall that runs on up behind it.
- **Roots over a rim:** `[offset, 'fi-grip-a']`, `'fi-grip-b'`: laid at the ground, they hang 56 down its face. In front
  of `tree-fig`, `root-column` or a `root-arch-*` they are that tree's.
- `laterite-arch` (160 x 64, under a deck at +48 over -16), `laterite-arch-64` (48 tall) and `-64-low` (40 tall, under the
  causeway at +32) stand in water, no shadow.
- `gateway` has its lintel's top at +72: the Watcher's perch. The Lion Terrace stands its own cut of it, `te-gateway` (90 x 72), with no
  shade under it, so the flags' lip stays lit. `scaffold-ramp` lies on a stair of the ground's own: seven
  treads of 16 w, six rises of 8, its first tread 8 over the ground at its left end.
- `rd-shelter`, `tripod`, `tree-*` have open middles: fighters stay readable behind nothing, all dress is behind them.

## Lamps and their light

Flames are frames of the lamp; the glow is a light picture, laid by the zone's air. `sambor-prei-kuk-lamps.js` has it ready
(`x` the zone offset, `floor` the screen row, 184 less the rise; a third number is its strength, 1 in the
dark, about 0.5 in the sunlit forest, moat, ravine and terrace, where a full glow bleaches the flame):

```js
import {
  candlesLight,
  dayLight,
  lampsOf,
  lanternLight,
  spiritHouseLight,
  torchLight,
} from './sambor-prei-kuk-lamps.js';
const LAMPS = lampsOf([
  ...torchLight(320, 184 - 16),
  ...candlesLight(470, 184),
  ...lanternLight(600, 100),
]);
```

| Lamp                                                          | Place                                                                                       | Light                                |
| ------------------------------------------------------------- | ------------------------------------------------------------------------------------------- | ------------------------------------ |
| `torch`                                                       | ground or `'top'`                                                                           | `torchLight`                         |
| `brazier`                                                     | ground                                                                                      | `fireLight`                          |
| `candles`, `candle`, `oil-lamp`, `of-candles`, `of-oil-bowls` | ground, ledges                                                                              | `candlesLight`, `candleLight`        |
| `wall-niche-moat`, `-fig`, `-dig`, `-ravine`                  | a face                                                                                      | `nicheLight(x, top row)`             |
| `lantern` (swings)                                            | a number: the height of its foot, 28 under its beam; or `'hang'` where 52 is clear under it | `lanternLight(x, row it hangs from)` |
| `lantern-post` (swings)                                       | ground                                                                                      | `lanternPostLight`                   |
| `spirit-house`                                                | the knoll                                                                                   | `spiritHouseLight`                   |
| a hole in the ceiling                                         | -                                                                                           | `dayLight(x, floor)`                 |

A lamp a fighter can stand before takes `lampsBehind([...])` in place of `lampsOf([...])`: its halo is laid on the road under the fighters (plane
`behind`, `src/render/scene/air-behind.js`), so it lights the wall and never bleaches a hero. The Dig's and the Gallery's floor lamps use it.
A lantern's halo swings with its picture only while both start from the same place: give `lanternLight` the very x and row its dress piece hangs from.

### The light they throw on the stone: `lampOn`

The halo is the flame's own; what makes a lamp light its cave is `lampOn` in the zone's `lights` (`22-sambor-prei-kuk-lights.js`), as the
Ravine's cavern was painted. Four uneven amber rings on the wall behind, the stones' edges that face the flame lit, a low pool on its floor,
all of it breathing with the flame. It is made from the laid stone and shows on that stone alone (ground, back walls, still dress), never on the
air, the sky, what lives, burns or breaks: so it has no edge of its own and is never a square.

```js
import { lampOn, shadeOn } from './22-sambor-prei-kuk-lights.js';

lights: [
  ...SHADES,
  lampOn('candles', 138, -16), // the piece, its offset, the rise it stands at
  lampOn('niche', 124, 14), // a niche or `lantern`: the same number as its dress entry, and no floor
  lampOn('torch', 698, 48, { strength: 0.5 }), // in the sun
  lampOn('niche', 279, 14, { reach: 52, floorRise: -16 }), // farther, and with a pool on the floor under it
],
```

Names: `torch` (reach 50), `brazier` 56, `candles` 42 (also `of-candles`, `fi-candles`), `candle` 30, `oil-lamp` 38, `lantern-post` 44,
`spirit-house` 48, and on a wall `niche` 40, `lantern` 46. `strength` 0.9 if left out, right for a cave; 0.4 to 0.6 under open sky. Keep the
light picture (`candlesLight` and so on) as it is. One `lampOn` for a niche over a candle row is enough: two that overlap add up. It needs stone
behind it: over a hole in the back wall nothing is lit. A `glow` or an amber `wash` laid there before can go.

## Shade on the stone: `shadeOn`, never a `wash` of `shade`

A `wash` is a ruled see-through box over sky and wall alike. `shadeOn([from, to], [topRise, bottomRise], alphas, { ends, brow, foot, onWall })`
darkens the laid stone alone, in steps of 7 % traded pixel by pixel, and gives way course by course and stone by stone at its sides
(`ends`, 24 each), its top (`brow`, 10) and its foot (0). `alphas` is one strength or several from left to right (0.2 to 0.45). `ends: [0, 0]` where a
wall or a pier closes it; `onWall: true` lays it on the back walls and the `'behind'` dress before the ground, so piers stay lit. Under `lampOn`,
shade first, lamp after: the order in the list does not matter.

- A painted shade among the dress (`ra-cavern`, `ra-nook`, `ra-hollow-wide`) has `glaze: true` in its list: it shows on the stone behind it alone.
- A back wall open to the sky: `[29, 36, 8, -16, null, { cap: true }]`: its crest is broken into runs a row or two apart, in the light.
- A back wall that ends in the open: `{ ragged: 'left' }`, `'right'` or `'both'` ends it stone by stone, up to 12 px in: give it a column more.
- What can be broken is drawn over the washes and shades, as the fighters are (`propsInLight`).

## Life

`dove` at rest and preening; `dove-off` (unseen until a raider bursts from cover, then up and away to the right);
`hornbill-sit` on a bough; `egret`, `frog`, `dragonfly`, `kingfisher` at water, `kingfisher-dive` as `dove-off`;
`bee-eater` on a dead tree; `oxen` breathing and grazing, `oxen-wary` (a still pair that jolts as a raider leaps: next to
a cover); `monitor`, `hare`, `snake`, `squirrel`, `squirrel-run` (bolts from a hero); `gecko` on a face; `dig-bat` asleep under a ledge; `ants` on their root
(lay it on the ground); `butterfly`, `butterfly-pale`. A zone holds about 40 living and burning pieces.

## Covers

`cover(at, name)` from `22-sambor-prei-kuk-tells.js`, names `cart mound log bricks`, `doorframe canoe laterite blocks`,
`sorting boulders sledge`, `rootmass pinnacle spoil`, `baskets lintels barrel`. Each shakes once before its raider comes up from
behind it. Any of them may also be plain dress as `hide-<name>`.

## Decks (`kind` of a platform)

| Kind                                                                                                                        | For a rise of               | Note                                                                    |
| --------------------------------------------------------------------------------------------------------------------------- | --------------------------- | ----------------------------------------------------------------------- |
| `spBamboo64`, `80`, `112`; `spStone64`, `80`; `spBrick64`, `80`, `112`; `spMoulded80`, `112`                                | 48 over the ground under it | stand on their legs                                                     |
| `spBambooTall64` 64, `spTrestle48`, `64` 40, `spBambooLow64`, `spStoneLow64`, `spBoardwalk112` 32, `spBoardwalk64`, `96` 24 | as named                    |                                                                         |
| `spRopeWalk48`, `64`, `80`, `96`; `spHungSlab48`, `64`                                                                      | any                         | add `hung: n`: n w of rope up to what it hangs from, at most 104 and 96 |
| `spRootBridge64`, `80`, `96`                                                                                                | any                         | the great root; its ends reach 4 w into either bank                     |
| `spRopeBridge32`, `48`, `64`, `96`, `112`                                                                                   | any                         | its hand rope is 24 over the walk                                       |

Breakables of the road (`lakeProps: 'sambor'`): `jar crate basket sack pot gourds`. `fences` are the raiders' palisade,
`fallingPlanks` a loose length of the rope bridge. The basket is round, with a load of bricks (`sp_basket.py`); the crate and the sacks have its
dark edge and shadow.

**The ferry leaves in the forest's gold morning and lands at noon.** `raft-dawn-*` (`sp_zone_raft_dawn.py`, `sp_zone_raft_dawn_mist.py`, placed by
`src/data/backdrops/sambor-prei-kuk-raft-dawn.js`) are the day's own layers in the morning's colours, laid pixel on pixel over them and faded out by how far the
camera has come. Rebuild `raft-dawn-far`, `-mid`, `-water` or `-sky` after `raft-far`, `raft-mid`, `raft-water` or `back-moat`. The scene ends behind a palm a strangler fig has taken
(`raft-trunk-far`, `sp_zone_raft_strangler.py`), which no other zone may repeat. It begins behind a brown tree forked low (`raft-trunk-entry`, `sp_zone_raft_forked.py`),
so that it is not the dark straight trunk by the bell over again; its right limb must cover column 200 of its picture on every row, as the forest's scene is cut there.
The sky changes in three steps, never straight from gold to blue, which is a muddy grey half way: `raft-dawn-sky`, under it `raft-dawn-cream`, under that `raft-dawn-pale`, then `back-moat`. The ruins' broken ends and the old fish weir are `sp_zone_raft_ends.py`, the two far palms `sp_zone_raft_palms.py`,
the first raft's bricks `sp_zone_raft_bricks.py`, the far bank's lit niche `raft-niche` (`sp_zone_raft_niche.py`), all the lotus `sp_zone_raft_lotus_late.py`.
The rafts are `hauled` faster while nobody is there to fight (`src/data/boats.js`), and a lake's `landing` is how near its far bank a fall costs nothing.

## The Moat's own

Listed in `sambor-prei-kuk-dress-moat.js`. Made to its place, fits no other: `mo-bay`, `mo-pier-west|east`, `mo-lip`, `mo-face-court`,
`mo-spout` (`sp_zone_moat_court.py`), `mo-exit-tree|roots|crown` (`sp_zone_moat_exit.py`: the trunk hides the scene change at x 1226,
`cutAt`). Free to use anywhere: `mo-candle-row`, `mo-niche`, `mo-pots`, `mo-incense`, `mo-grass-sway`, `mo-reeds-sway`, `mo-creeper`, all
moving (`sp_zone_moat_stir.py`), `mo-pads`, `mo-lotus-turned` (`sp_zone_moat_plants.py`). The raiders' palisade that breaks is
`sp_zone_moat_palisade.py`, through `sp_breakables.py`. A `seaStrip` with `topple: { look, down }` shows only while that thing stands
(`down: false`) or once it lies there (`true`): what it gives back in the water. A felled wall may close the gap at its far end (`landed`).

## The Ravine's own

Its landmark is `ravine-prasat`, a square brick tower with a corner fallen, laid course by course (`sp_zone_ravine_prasat*.py`), its door cut from a painting (`by-hand/ravine-prasat-door.png`). The far
tower with the eyes stands on a mesa painted into the gorge (`sp_zone_ravine_mesa.py`), so both layers move at 0.3: move one, move the
other. `ravine-fig-far` is the next zone's tower, small in the haze: bare earth-brown brick, its crown fallen, no tree on it. The leaning tower's two timbers are strips of their own
(`sp_zone_ravine_props.py`; `shores` in `sambor-prei-kuk-topples.js` names one for each shore). `ra-hare`, `ra-wood`
and `ra-ants` are the road's small things without its black (`sp_zone_ravine_small.py`).

Made by `../scripts/sp_zone_ravine.py [gorge arch roof eyes prasat promise front bridge planks lookout dress cover teeth]`, listed in
`sambor-prei-kuk-dress-ravine.js`.
Loose rock cut out of the ground's own painting: `ra-stone`, `ra-stones-low`, `ra-stones-wedge`, `ra-stones-flat`, `ra-crag`,
`ra-slab-fall`, and the round `ra-boulder-lit`. `ra-scaffold` is `scaffold-ramp` with its poles let into the rock (same place, same
number). `ra-shelter` is the raiders' ochre cloth over a pole, on the ground under their lookout, the deck `spRaLookout64` on two stands
of three thin poles (`sp_zone_ravine_lookout.py`). Moving: `ra-sand-24|32|40` (its number is the
fall; stand it on the ground under a lip), `ra-devil`, `ra-grass-sway`, `ra-thorn-sway`, `ra-thorn-low-sway`. `sp_breakables.py` takes
the loose bridge length from `sp_zone_ravine_bridge.py`.

To break a wide rock face (negative number: how far its foot is under the walk line): `ra-split-a`, `-b` tall split blocks,
`ra-fault-a`, `-b` a crack aslant, `ra-seep-a`, `-b` a dry stain, `ra-ledge-a`, `-b` a ledge with straw on it. Behind a fire in a zone
`hollows`: `ra-hollow-wide`, `ra-nook`, `ra-cavern`, laid `'behind'` (cool wall, amber round the flame), with `ra-glow`, `ra-glow-small`,
`ra-glow-flame` for its light: clean steps, no dither. `ra-candles` on their brick step, `ra-pool` under them, `ra-brazier` with a dark
bowl. Noon shadows, laid from their left edge: `ra-cast-crown`, `-tree`, `-deck`, `-tower`. The sand runs in spells
(`sp_zone_ravine_sand.py`). `hide-sledge` is drawn in `sp_zone_ravine_sledge.py`, the flying white egret of all zones in
`sp_painted_birds.py`. A felled wall may name its thickness (`THICK`), `HOLES` and an `UNEVEN` walk line for its bridge.

Every loose stone goes through `planed` (`sp_zone_ravine_planes.py`): a lit face, a blue-teal side past a broken arris, a dark foot and
lit-edged cracks. Turn a stone round before it, never after, or its sun changes sides. `hide-boulders` is made so too (maker `cover`,
no longer in `sp_covers.py`). `ra-return` is the broken end of a cave that opens to the air, laid `'behind'`; `ra-split-tree` the
lightning's tree with the hornbill's bough (`sp_zone_ravine_snag.py`). Grass for unlike neighbours: `ra-grass-sway`, `ra-grass-b-sway` (turned), `ra-grass-fan-sway` (low),
`ra-grass-tall-sway` (in seed), `ra-thorn-low-b-sway` (turned). `teeth` wears two square stones of `fringe-sp-ravine.png` to a point.

Where straw or stone stops in the open: `ra-hem-r-a|b` droops over a right end, `ra-hem-l-a|b` over a left one (number: 24 under the
walk line of that end). `ra-crest-cave`, `ra-crest-arch` are bare shaded rock behind a step, `ra-lookout-wall` the
rock heaped round the raiders' fire bowl, its shade stone by stone (`sp_zone_ravine_lookout_wall.py`). `ra-split-c` is broken across, so it never answers `-a`. `ra-wash` is the last water under the rope bridge, `ra-grass-dun-sway`
the quiet tall tuft, `ra-stump-b` the stump with its far side in steps. `ra-exit-fig` (with `ra-exit-crown`) hides the line the scene
changes on: it is listed in the fig zone's road too, at 1452 less. The glows in `fx/` are stored indexed; `dress` writes them as RGBA.

Only the hollow under the brick yard keeps its candles, so no two lit ones stand side by side on the road in. The first cleft (-88) is a
monitor's den in blue-teal rock, `ra-den` laid `'behind'` (`sp_zone_ravine_den.py`) and `ra-den-monitor` half out of it (`sp_painted_small.py`). The hollow under the
road out is lit by the day (`sp_zone_ravine_day.py`): `ra-day-crack` in its roof, `ra-hollow-day` the shaft on its wall (laid `'behind'`),
`ra-day-dust` the motes in it, `ra-day-heap` the rock that fell and `ra-day-sprout` the seedling behind it. The five belong together: move
one, move all. The jar that stood there is a spare, `ra-water-jar` (`sp_zone_ravine_water.py`). The arch's floor is at 0, so that its lip is 48, as high as a raider hops (`sambor-prei-kuk-lips.test.js`).

A lamp on a ledge that ends beside it takes `floorRise: -60`, or its pool
of light runs on through the air. `shard` in `sp_zone_ravine_stones.py` is `block` with its straight right side broken off: use it
wherever that side shows. `sp_zone_ravine_leaves.py` fills the fork of the small leafy tree in `ravine-near.png`, which read as eyes. `stir` and `ends` start from the spares `ra-thorn`, `ra-thorn-low` and `root-column-dark`.
`ra-wash` has 16 frames, two glints and a ring (`sp_zone_ravine_wash.py`). Three of `ra-scaffold`'s poles stand on stones (`SEATS`).

The gorge is touched up after it is painted: `sp_zone_ravine_gorge_wall.py` lays ledges, a crack and scree on its shaded wall (flat, it
read as a waterfall) and steps the near rim's end; `sp_zone_ravine_gorge_tone.py` takes its orange down to terracotta, so only a flame is
orange, and its plum darks to brown and blue-teal. `ravine-arch-view` moves at 0.97 (a few columns against the arch, so its upper corners
are open) and keeps bare sand behind `ra-hare`. Under the rope bridge the side gorge goes down in three ledges (`sp_zone_ravine_drop.py`).
`ra-cave-end`, `ra-let-in-a|b` and `ra-column` (the trunk lit by day and lamp) are in `sp_zone_ravine_ends.py`.

The raiders' sacks (`rd-sacks` and the `sack` that breaks) are drawn in `sp_sacks.py`, which lays those three pictures and nothing else.

## Sizes

The heaps of brick (`fi-bricks`, `di-bricks`, `ra-bricks`, `te-bricks`, `mo-heap`) are each cut from other paintings (`sp_dress_heaps.py`): no two alike.

<!-- sizes -->

- **Dry Forest, on the ground** (`sheets/zone-forest.png`): `fo-bamboo` 23x49, `fo-branch` 46x20, `fo-cycad` 36x29, `fo-earth` 34x15, `fo-fern` 20x20, `fo-grass-low` 14x16, `fo-grass-tall` 26x40, `fo-grass` 22x28, `fo-honey` 22x19, `fo-leaves-low` 45x13, `fo-leaves` 41x15, `fo-log` 59x21, `fo-mound` 33x36, `fo-seedling` 39x30, `fo-stone-low` 20x13, `fo-stone` 29x19, `fo-stump` 28x34, `fo-termites` 35x27.
- **Moat and Causeway, on the ground** (`sheets/zone-moat.png`): `mo-bricks` 54x30, `mo-candles` 29x15, `mo-colonette` 48x26, `mo-grass` 31x19, `mo-laterite` 36x18, `mo-lotus` 29x28, `mo-pot-wide` 21x16, `mo-pot` 20x18, `mo-reeds` 22x32, `mo-rope-post` 17x26, `mo-slab` 49x14, `mo-stack` 19x32, `mo-stakes` 20x26.
- **The Ravine, on the ground** (`sheets/zone-ravine.png`): `ra-basket` 29x21, `ra-boulder` 71x43, `ra-branch` 40x23, `ra-bricks` 55x21, `ra-bridge-post` 16x40, `ra-grass` 23x22, `ra-jar` 23x24, `ra-pale-stones` 31x17, `ra-rock-low` 23x13, `ra-rock` 40x24, `ra-rope` 17x22, `ra-stump` 36x37, `ra-table` 82x48, `ra-thorn-low` 26x17, `ra-thorn` 46x29.
- **Fig Ruin, on the ground (the grips hang over a rim)** (`sheets/zone-fig.png`): `fi-bricks` 68x26, `fi-candles` 28x15, `fi-colonette` 31x36, `fi-fern` 33x33, `fi-figs` 28x14, `fi-finial` 26x30, `fi-grip-a` 104x61, `fi-grip-b` 104x61, `fi-leaves` 34x17, `fi-lotus-brick` 24x19, `fi-nest` 35x32, `fi-root-loop` 28x30, `fi-sapling-heap` 42x38, `fi-seedling` 24x19, `fi-tools` 30x23.
- **The Dig, on the ground** (`sheets/zone-dig.png`): `di-basket` 28x16, `di-baskets` 64x15, `di-bench` 50x14, `di-bricks` 38x24, `di-colonette` 30x22, `di-gourds` 21x22, `di-hoes` 32x27, `di-leaf-stone` 22x20, `di-lintels` 35x32, `di-pedestal` 33x28, `di-pediment` 44x32, `di-rope` 18x24, `di-shoring` 47x42, `di-soil` 34x16, `di-stump` 36x28, `di-table` 46x28, `di-windlass` 39x30.
- **Lion Terrace, on the ground** (`sheets/zone-terrace.png`): `te-bricks` 48x21, `te-candles` 27x15, `te-colonette` 39x23, `te-finial` 19x19, `te-garland` 21x30, `te-grass` 26x19, `te-incense` 32x25, `te-plinth` 49x31, `te-pry-bar` 27x30, `te-rope` 20x30, `te-rubble` 42x20, `te-slab` 22x29.
- **the raiders' camps** (`sheets/zone-camp.png`): `rd-bench` 35x32, `rd-gourds` 38x29, `rd-panel` 44x32, `rd-roll` 23x14, `rd-sack` 18x17, `rd-sacks` 45x26, `rd-shelter` 76x46, `rd-stakes-short` 32x36, `rd-stakes` 50x36, `rd-tarp-bricks` 42x32, `rd-tent-small` 58x34, `rd-tent` 78x42, `rd-tools` 30x32, `rd-tripod` 31x36, `rd-washing` 68x36, `rd-wood` 29x22, `rd-yoke` 46x25.
- **offerings, and fallen carvings** (`sheets/zone-gifts.png`): `cv-beads` 40x15, `cv-colonette` 30x22, `cv-finial` 26x30, `cv-lintel` 60x32, `cv-pedestal-side` 30x26, `cv-pedestal` 33x28, `cv-pediment-half` 44x30, `cv-pediment` 44x32, `of-candles` 34x18, `of-fruit` 25x18, `of-garland-stone` 25x26, `of-incense` 21x28, `of-krama-stone` 28x26, `of-lotus` 24x20, `of-oil-bowls` 36x10, `of-pots` 32x24, `of-spirit-house` 36x57.
- **what a raider hides behind** (`sheets/zone-covers.png`): `hide-barrel` 44x42, `hide-baskets` 60x44, `hide-blocks` 44x46, `hide-boulders` 64x44, `hide-bricks` 56x44, `hide-canoe` 92x40, `hide-cart` 99x46, `hide-doorframe` 58x44, `hide-laterite` 39x44, `hide-lintels` 36x46, `hide-log` 68x42, `hide-mound` 50x48, `hide-pinnacle` 55x48, `hide-rootmass` 78x43, `hide-sledge` 52x44, `hide-sorting` 53x54, `hide-spoil` 66x44.
- **on a face, over a lip, in the water** (`sheets/zone-walls.png`): `fall-24` 18x24, `fall-32` 18x32, `fall-48` 18x48, `fall-dry-24` 18x24, `fall-dry-32` 18x32, `fall-dry-48` 18x48, `fall-fig-24` 18x24, `fall-fig-32` 18x32, `fall-fig-48` 18x48, `laterite-arch-64-low` 64x40, `laterite-arch-64` 64x48, `laterite-arch` 160x64, `wall-crack-a` 9x26, `wall-crack-b` 11x38, `wall-crack-c` 8x16, `wall-crack-d` 30x10, `wall-drain` 14x17, `wall-fern-a` 11x13, `wall-fern-b` 15x17, `wall-fern-c` 11x14, `wall-gallery` 41x44, `wall-leaf-niche` 24x24, `wall-moss-a` 26x7, `wall-moss-b` 40x10, `wall-niche-dig` 20x18, `wall-niche-fig` 20x18, `wall-niche-moat` 20x18, `wall-niche-ravine` 20x18, `wall-root-a` 24x20, `wall-root-b` 32x32, `wall-root-c` 19x14, `wall-root-d` 34x41.
- **hung from an underside or the sky** (`sheets/zone-hanging.png`): `hang-creep-24` 22x24, `hang-creep-32` 22x32, `hang-creep-48` 22x48, `hang-creep` 22x72, `hang-fig-104` 26x104, `hang-fig-32` 26x32, `hang-fig-48` 26x48, `hang-fig-72` 26x72, `hang-fig` 26x128, `hang-fringe-24` 44x24, `hang-fringe-32` 44x32, `hang-fringe` 44x48, `hang-root-24` 22x24, `hang-root-32` 22x32, `hang-root-48` 22x48, `hang-root-72` 22x72, `hang-root` 22x104.
- **landmarks and big works** (`sheets/zone-great.png`): `bamboo-clump` 85x130, `bamboo-tall` 98x178, `brick-pyramid` 45x50, `capstan` 55x42, `gateway` 90x75, `kapok` 118x137, `laterite-wall` 160x51, `north-gate` 75x98, `palace-wall-tall` 283x66, `palace-wall` 254x50, `palms` 96x147, `root-arch-a` 54x43, `root-arch-b` 47x47, `root-arch-c` 47x44, `root-column-dark` 31x51, `root-column` 31x51, `rope-drum` 48x40, `scaffold-ramp` 120x62, `shell-scaffold` 94x115, `sledge-load` 93x43, `stone-frame` 73x86, `termite-tower` 69x106, `tower-fig` 115x142, `tower-lone` 59x106, `tower-octagon` 130x160, `tower-old` 80x134, `tower-small` 105x120, `tower-stump` 70x115, `tree-fig` 201x178, `tree-nests` 79x119, `tree-round` 159x111, `tree-snag` 66x128, `tree-tall-a` 176x201, `tree-tall-b` 142x166, `tree-tall-c` 118x162, `tripod` 41x74, `wheel-spoked` 37x36.
- **what burns** (`sheets/zone-lamps.png`): `brazier` 24x31, `candle` 13x15, `candles` 34x21, `lantern` 26x28, `lantern-post` 40x46, `oil-lamp` 21x20, `spirit-house` 76x62, `torch` 21x47.
- **what lives**, every creature cut from a painting and none drawn by a script (`sheets/zone-life.png`; `sp_life.py`, `sp_painted_birds.py`, `sp_painted_small.py`): `ants` 44x15, `bee-eater` 16x26, `butterfly` 8x8, `butterfly-pale` 8x8, `dove` 13x18, `dragonfly` 16x12, `egret` 20x26, `frog` 14x10, `gecko` 16x24, `hare` 12x14, `hornbill-sit` 17x26, `kingfisher` 12x16, `monitor` 34x14, `oxen` 57x41, `snake` 30x11, `squirrel` 12x10.
- **decks/** (`sheets/decks.png`): `sp-bamboo-112` 116x51, `sp-bamboo-64` 68x51, `sp-bamboo-80` 84x51, `sp-bamboo-low-64` 68x35, `sp-bamboo-tall-64` 68x67, `sp-boardwalk-112` 116x35, `sp-boardwalk-64` 68x27, `sp-boardwalk-96` 100x27, `sp-brick-112` 116x51, `sp-brick-64` 68x51, `sp-brick-80` 84x51, `sp-hung-slab-48` 50x120, `sp-hung-slab-64` 66x120, `sp-moulded-112` 116x51, `sp-moulded-80` 84x51, `sp-root-bridge-64` 72x44, `sp-root-bridge-80` 88x44, `sp-root-bridge-96` 104x44, `sp-rope-bridge-112` 118x32, `sp-rope-bridge-32` 55x32, `sp-rope-bridge-48` 55x32, `sp-rope-bridge-64` 76x32, `sp-rope-bridge-96` 118x32, `sp-rope-walk-48` 50x120, `sp-rope-walk-64` 66x120, `sp-rope-walk-80` 82x120, `sp-rope-walk-96` 98x120, `sp-stone-64` 68x51, `sp-stone-80` 84x51, `sp-stone-low-64` 68x35, `sp-trestle-48` 52x43, `sp-trestle-64` 68x43.
- **fx/** (`sheets/fx.png`): `dapple-a` 64x9, `dapple-b` 46x8, `dust-strip` 256x24, `dust-trickle` 7x34, `dust-wisp` 88x12, `glare` 96x96, `glint-row` 40x3, `halo-candle` 18x18, `halo-day` 110x80, `halo-fire` 72x72, `halo-lamp` 34x34, `halo-torch` 56x56, `motes-a` 72x120, `motes-b` 100x70, `pool-day` 64x10, `pool-lamp` 44x8, `pool-torch` 76x11, `ring-0` 14x5, `ring-1` 24x7, `ring-2` 36x9, `shaft-a` 102x176, `shaft-b` 120x190, `shaft-day` 74x190, `shaft-short` 71x96, `sparkle` 13x13, `wash-lamp` 44x48, `wash-torch` 60x74, `water-wash` 72x40.

<!-- /sizes -->

## The Dig's own

`dig-spill-down|up` lie on the stairs at col 5 and col 37, `dig-lump*` in the footing at col 41.5: each is cut to that spot and fits no other.
`dig-lintel` (60 x 50) is `cv-lintel` toned to the store's light, on the brick that holds it up, and `dig-core` (44 x 41) the facing fallen
from the old footing (`sp_zone_dig_store.py`); `dig-course`, `dig-crack`, `dig-crack-low` go anywhere in its ground. A `timberProps` or `fallingBlocks`
entry with `crumbs: true` comes down in bricks and rolling dust; `look: 'b'` is the second footing's face. The light wells' brick and day go on up into
both rides from the same script (`sp_ride_wells.py`): move a hole in the Dig's roof and run `sp_rides.py fall hoist` again.
Its bare piers are laid brick by brick (`sp_zone_dig_masonry.py`, `sp_zone_dig_piers.py`), as tall as both rides pass them, so a pier is one
picture in the zone and in the ride. The rides have the zone's shade and day baked in: after changing the wash in `22-sambor-prei-kuk-dig-lights.js`
or a `day(...)` in `sambor-prei-kuk-dig.js`, set `WASH` and `BEAMS` in `sp_ride_mouths.py` to match, then rebuild the two rides.
The lump and its crack are `sp_zone_dig_lump.py`, the broken recess it leaves `sp_zone_dig_scar.py` (`dig-lump-scar`: bigger than the lump all round,
so keep their feet on one row), the bricks under the store's oil lamp `sp_zone_dig_lamps.py` (`dig-lamp-foot`), its creepers `sp_zone_dig_vines.py`,
the hole in the roof `sp_zone_dig_hole.py`. `sp_zone_dig_front.py` keeps the near stones off the pool and both drains: its comment has the columns.
The hoist's brick is `sp_ride_well_brick.py`, the sleeping hole beside it `sp_ride_bunk.py`.
What is seen in the raiders' openings on both rides is `sp_ride_hollow.py`: a lit jamb and sill, a back wall in blue-teal shade and one thing
in each (`baskets`, `coil`, `root`, `candle`). No opening is ever left a flat dark shape. Its rope is `sp_rope_coil.py`, as the second trestle's is.
The pool's second trestle, `decks/sp-trestle-48-b` (`spTrestleMended48`), is made out of the first by `sp_zone_dig_trestle.py`: run it after `sp_decks.py`.
The lump's own brick is lit by the lamps round it (`LAMPS` in `sp_zone_dig_lump.py`), or its colour jumps as it leaves the wall: move the
brazier or the candles over it and run that script again. The gecko beside it is `gecko-wary`, which runs up out of its way (`darts`).
A lantern's light is `halo-lantern`, hollow where the clay hangs, so its rim and flame are not bleached; `halo-lamp` is for a bare flame.
The pool's `dig-pool-mirror` and `dig-pool-lamp` hold the lantern's image: move the lantern and move both.
The day behind the store is `dig-far-shaft` (`sp_zone_dig_far_shaft.py`), its own layer between the far and the middle one: few tones close to each
other, so it stays the one calm place there. Nothing leans across it any more (`unbraced` in `sp_zone_dig_layers.py`).
The first hoist's three openings are hacked into the earth, never framed (`sp_zone_dig_hoist_cuts.py`, out of the fall's `sp_ride_fall_kit.py`):
cloths, bricks, ropes. `low()` of `sp_ride_hoist.py` keeps the colours the wall has, so a cut changed moves no other stone.
Below ground a moth gives a raider away (`MOTH_TELL`, `dig-moth`), and bats sleep under the Gallery's ledge (`dig-bat`), both
`sp_painted_small.py`; the one dove down there is the sleeper painted into the Gallery's wall.

## What topples

The moat's shell, the ravine's tower, the fig's pier and the terrace's piers are bare brick laid one brick at a time
(`sp_mason.py`, `sp_mason_wear.py`), one file each: `sp_zone_moat_shell.py`, `sp_zone_ravine_tower.py`, `sp_zone_fig_pier.py`,
`sp_zone_terrace_pier.py`; `sp_topples.py <look>` writes the fall, the bridge and the rubble from it. **No door, niche, lintel,
pilaster, cornice or capital on any of them**: richness is the broken crown, the facing gone over a raw core, putlog holes,
cracks, stains, moss and roots. A shore is a strip of its own with its timber painted in, one
for each (`shore`, `shores` in `sambor-prei-kuk-topples.js`): put its `at` on the side the thing leans to, 20 to 80 from the edge.
The fig's pier leans on a shore of its own (`sp_zone_fig_shore.py`); its roots are grown over the finished brick, bedded and mossed
(`sp_zone_fig_pier_roots.py`), so no course line cuts them, standing, falling or lying.
The terrace's right pier is its own wall (`sp_zone_terrace_pier_right.py`), and each pier lies down as its own rubble
(`sp_zone_terrace_rubble.py`; `leftRubble` in `sambor-prei-kuk-topples.js` for the one that falls left).
Nothing is cut out of the terrace's face behind the hoist: `hoist-opening-shaft` holds only the shade it throws there
(`sp_zone_terrace_hoist_shade.py`), so after changing `te-face` run `opening()` of `sp_ride_hoist.py` too.
The game draws that rubble over the zone's dress, so its picture is cut clear of whatever stands on the flags
(`sp_zone_terrace_clear.py`): move an offering or a tool there and in the dress together, then run `sp_topples.py terracePier`.
The sanctuary's three upper niches and the breach in its crown are laid by hand after the strip's colours are found
(`sp_zone_terrace_niches.py`); run `sp_zone_terrace_gold.py` after `sp_layers_east_terrace.py base`. The words of a boss
whose road is as red as its name get a dark edge all round with `edgedText` on its type (`stone-bosses.js`).
The noon clouds are laid by rule, clear of the towers' crowns (`sp_zone_terrace_clouds.py`), as is the face's broken ledge
(`sp_zone_terrace_ledge.py`). The lions' teal is calmed to a grey-blue (`calmed` in `sp_lions_shades.py`), as the game turns them round.

## The Fig Ruin's floor

The cellar under it is `dress/fi-cellar` (`sp_zone_fig_hole.py`), lit by the `SIFTED` lamp of `22-sambor-prei-kuk-fig-lights.js`. The floor over it lies
in five pieces (`fall-floor-0` to `-4`), with the hole they leave (`fall-hole`, in the zone's own brick bond) and the dust out of their cracks
(`fall-puff-*`): `sp_zone_fig_floor.py`, then `sp_rides.py fall` for `fall-hole-shaft` and `fall-shaft`, which go on in the same bond.
`FIG_FLOOR` in `sambor-prei-kuk-fig-fall.js` says when each piece starts to go; the one under a hero holds until the drop
(`breaks`, `src/render/ride/broken-floor.js`). The shaft's roots are `sp_ride_fall_roots.py`, its lamplit room `sp_ride_fall_room.py`,
and the raiders' cuts low in it `sp_ride_fall_cuts.py` (on `sp_ride_fall_kit.py`): each a hole with ragged sides, snapped timbers, a root over it and its own
contents, never a framed panel. `fall_shaft` keeps the colours `fall-shaft.png` already has (`in_its_colours`), and the candle is lit last
(`sp_ride_fall_candle.py`). `sp_zone_fig_break.py` draws what goes with it: three chunks of paving turning (`fall-chunk-*`), the dust ring
(`fx/fi-ring-*`) and the slanted day (`fx/fi-fall-beam`), all placed in `src/data/backdrops/sambor-prei-kuk-fig-fall.js`.
Small things of the zone's own: the step out of the pit `fi-step` (`sp_zone_fig_step.py`), the candle rows `fi-candles` (four frames,
`sp_zone_fig_candles.py`), the baskets of spoil `fi-baskets` (`sp_zone_fig_baskets.py`).
The ledge at the fig tower (`sp_zone_fig_ledge.py`): `fi-ledge-prop` 64x42 behind it, `fi-ledge-grip` 64x44 over its two lips (no wider than the
stone, its lit brick bare between) and the nest in a root's fork, `fi-nest-fork` 37x33. Faces that are not one more lit niche
(`sp_zone_fig_niches.py`): `fi-recess` 27x21 (no lamp), `fi-slit` 17x27 and `fi-niche-broken` 30x25 (one small lamp each, `halo-lamp` at 0.45 or less,
not `nicheLight`). `fi-facing` 56x46 (`sp_zone_fig_facing.py`) is fallen facing with laterite in it, for a wide bare wall. `fi-pediment` 44x30,
and `fi-gourds` 21x22 are quieter copies of `cv-pediment-half` and `di-gourds` (`sp_zone_fig_calm.py`).
`fx/fi-seep-top` lies on the seep's own top line and breaks it (`sp_zone_fig_seep.py`, which knows what stands in the water: run it again when
a pier or a bank moves); the same script draws the falling leaf `fx/fi-leaf-*`, a `seaTrails` trail with `falls`.
The lamp before the fall stands in a niche a fig root holds shut round, `fi-root-niche` 60x74 (`sp_zone_fig_hold.py`), with `fi-seedling` on its top.
The camp's own deck is `decks/sp-root-stage-64` (`spRootStage64`, `sp_zone_fig_stage.py`): boards on living roots. The small things of
`sp_zone_fig_small.py`: `fi-fig-heap` and `fi-fig-few` (figs with no leaves, by the monkey that throws them), `fi-shelf` (a niche's shelf)
and the small dragonfly `fi-dragonfly` (`sp_painted_small.py`). `fi-tower-stump` is a quieter copy of `tower-stump` (`sp_zone_fig_calm.py`). The day through the roof's gap is
`fx/fi-gap-day` (`sp_zone_fig_gap_day.py`), a beam laid behind the fighters (`GAP_DAY`): before them it bleached them. The near ruin's doorways are
`breached` (walled up with the tower's own brick, whole down to the sixth course so no foot ends in the air, broken through below) and `plain_frame`
(`sp_zone_fig_doors.py`, the fallen beam over it `sp_zone_fig_beam.py`); the two kapoks in `fig-mid` are bowed and barked by `sp_zone_fig_trunks.py`, and both
layers keep their colours when built again (`stored_again` in `sp_layers_east_fig.py`). The leaning pier's shore is a round timber on a
low footing stone (`sp_zone_fig_shore.py`); its ledge is too short for it to lie on, so an `over` strip shows it go into the seep and stay there
(`sp_zone_fig_shore_over.py`, `overFrame` in `topple-shores.js`). `fi-blind-arch` 72x66 (`sp_zone_fig_blind_arch.py`, its rings `sp_zone_fig_blind_rings.py`) is a walled-up arch of plain
brick for the wide face under the road in. The wood's low gold between the pier and the camp is laid on `fig-far` and `fig-mid` by
`sp_zone_fig_gold.py`; the dusty day that keeps a hero clear of the shaft's brick on the way down is `sp_zone_fig_follow_light.py` (`fall-shaft`).
The near ruin's corner stones are plain stepped brick on purpose (`sp_zone_fig_corners.py`): the painted ones read as seated figures.
Bushes of the far, mid, near and tower plates are cut out by `leaves_only` and ended by `leafy_ends` (`sp_layers_east_plants.py`), so none has a
straight side.

## The Old Moat's ferry

**One landmark for the whole west: the Moat's round tower.** `sp_zone_raft_round_tower.py` draws it again for each distance, in its own pixels:
`raft_tower()` 64x84 stands in `raft-mid`, and `far_tower(share, air)` 42x54 is **the forest's**, ready as the layer picture `raft-tower-far.png`
(gold haze 0.3; call `far_tower` with your own haze to bake it into `forest-far`). Keep it at 42 wide or less there, so it grows zone by zone (42, 64, 105).
The old angular tower (`sp_zone_raft_tower*.py`) is no longer drawn by the raft; only its helpers are used, by the forest's own script.

The great kapok, the pod tree and the far snag are grown by rule (`sp_zone_raft_trees.py`, leaves in `sp_zone_raft_leaves.py`), and what a painting lit from the right is turned round first
(`sp_zone_raft_sun.py`). The far bank's face is one picture, `dress/pass-bank` (`sp_zone_raft_bank.py`): its `STEPS` follow the zone's `ground`.
The water the rafts push is `fx/raft-bow-*`, `raft-drops-*` and `raft-slap-*` (`sp_zone_raft_spray.py`), placed by `FERRY_SPRAY` in
`src/data/backdrops/sambor-prei-kuk-raft-air.js`. The raiders' canoe is drawn (`sp_zone_raft_hull.py`, `sp_zone_raft_canoes.py`; `sp_rides.py canoes`
writes all three): `sp-canoe`, `sp-canoe-empty` with its paddle laid in the hull, `sp-canoe-wreck`. Whoever stands in it is drawn before its hull
(`inside: true` in `src/data/boats.js`, `src/render/scene/boat-riders.js`), and up to `crew` raiders of a wave share one. Raiders aboard slow the ferry to `laden` of its pace (`src/data/boats.js`), so every wave is fought under way.
The far bank's hedge never repeats: every bush is listed by hand (`sp_zone_raft_hedge.py`, drawn by `sp_zone_raft_bushes.py`). The foam at the
islets' feet is a layer's `flow`, `raft-isles-foam` (`sp_zone_raft_lap.py`). A zone's `splash` names the sheet a body falling into its lake throws up
(`spMoatSplash`), and a `quiet` boat is lapped in uneven runs. A bird a size down: `kingfisher-small` (`sp_painted_birds.py`).
Dress pieces stand by their middle, raised over the ground right under it: move `pass-bank` when its width or that ground changes.
`pass-pinnacle` is bare brick, one face, no opening in it, laid brick by brick like the stumps (`sp_zone_raft_pinnacle.py`), then `sp_zone_raft_wet.py`. The embankment's lamp is `raft-lamp`, four frames, the `flow` of `raft-ruins`
(`sp_zone_raft_lamp.py`, after `sp_zone_raft.py raft-ruins`; its place is `LAMP` in `sp_zone_raft_outline.py`). The red stones of the ruins and the
islets get their lit edge and cracks from `sp_zone_raft_stones.py`. Nothing rises between the pod tree and the far landing (no islet, no door frame), so that the round tower stands clear: `sp_zone_raft_husk.py` and `FAR` in `sp_zone_raft_trees.py` are spare; a crown's shade on a trunk
is `crown_shade` in `sp_zone_raft_flank.py`, with the great trees' shaded side, their knots and far roots. The bush, roots and creepers on the embankment's step are
`sp_zone_raft_lip.py`; the far landing's post, its rope and its warm timber `sp_zone_raft_moor.py` (`sp_rides.py landings`). The torch's glow is the raft's own, `fx/raft-torch*` (`sp_zone_raft_light.py`): red, as it is added onto
teal stone. The fish between the seed lotus and the tall stump is `raft-leap` (`sp_zone_raft_leap.py`), the log raft's jar and rope `sp_zone_raft_load.py` (then
`sp_zone_raft_mirror.py`). The frog's leaf, in every zone, is `sp_frog.py`.
The pod tree's pods swing: `sp_zone_raft_isles.py` cuts them out of `raft-isles` into `raft-pods-held` and its `flow`, `raft-pods` (`sp_zone_raft_pods.py`), so all
three are saved together. `raft-niche` holds the candles' light on the bank's stones too, cut from `pass-bank`: redo it after `sp_zone_raft_bank.py` (its chips and
creeper are `sp_zone_raft_niche_age.py`). The round tower's brick is turned off pink as `raft-mid` is folded (`off_salmon` in `sp_layers_west_raft.py`); redo `raft-dawn-mid` after it.
A lake that `laps` has its surface run on 16 px under both landings (`src/render/scene/lake.js`), so nothing shows between a landing's last leg and the lake's end.

## The Moat's own

Its two covers, the brick heap on the court wall and the far stump of the road in are `sp_zone_moat_stacks.py`; the water and all it gives back
`sp_zone_moat_water.py` over `sp_zone_moat_mirror.py`; the near lotus `sp_zone_moat_lily.py`; the ruin, low wall and lit hut of `moat-near`
`sp_zone_moat_far.py`, its overgrown palace wall `sp_zone_moat_wall.py` and its shore turf `sp_zone_moat_bank.py`; the flying palace wall on the gate
platform is `mo-palace-gate` (`sp_zone_moat.py`), low, so the raiders' own boards on bamboos pass over it untouched
(`decks/sp-moat-stage-160`, `spMoatStage160`, `sp_zone_moat_stage.py`): nobody stands on the wall, it is holy; the view in the
north gate's door `sp_zone_moat_gate.py`; `moat-tower-late` is the tower in the ravine's dust, which takes over as the camera leaves;
it keeps three quarters of its red and its shaded side (`sp_zone_moat_tower.py late`), and a little of the same dust lies on `north-gate`
(run `sp_zone_moat_gate.py` after `sp_dress_sets.py`); the far tower with the broken top in `moat-mid` is `sp_zone_moat_shard.py`; the egrets
far over the moat are `mo-skein-0..3` (`sp_painted_birds.py`), white, since three dark birds made a face on the white cloud;
`mo-slab-west|east` (`sp_zone_moat_small.py`) are a stone of each coping slipped in its bed, `mo-shell-shade` (a `seaStrip`) what the standing
shell throws on the water; the clouds of `back-moat` (the raft's sky too) `sp_layers_west_clouds.py`. A cover that stands before a deck's legs says
`front: true` in `22-sambor-prei-kuk-tells.js`, or it jumps in front of them as it shakes. The jar, crate and pot every zone breaks are drawn in
`sp_jars.py`, and `sp_edge.py` gives all that breaks its brown and teal edge.

The road in's low arch with the lit water in it and the coping stone in its dip are `sp_zone_moat_road.py`. What must be gone before a wall
lands on it says `flees` in the dress (`egret-wary`, its frames from `sp_painted_birds.py`, and `dragonfly-wary`): it leaves as the wall gives
way. A felled wall may say how its bricks darken once it lies (`shaded_under`) and lay its own loose bricks on it (`strewn`), as the Moat's does.
`mo-nest-tree` is `tree-nests` with its right limbs broken off and weathered to grey, so the tower and its door behind are seen; `mo-fern`
is the fern for hot light.

The sugar palm over the broken span is `sp_zone_moat_palm.py`, in three pictures that stand by one spot (`PALM` in the dress): `mo-palm` its
ringed trunk, `mo-palm-crown` its head in the wind (cut from the painting `sp-moat-mid`, mended in `by-hand/moat-palm-crown.png`), `mo-palm-foot` its root fibres. `moat-mid` has no
palms, so that this one has clear sky at its back. The shell stands on two timbers of its own, `topples/sp-moat-timber` and `sp-moat-bamboo`
(`sp_zone_moat_shores.py`, `shores` of the shell): standing in the water, knocked loose, afloat. Small and free to use: `mo-hare` (`sp_painted_small.py`), `mo-dove` (a dove
settled, looking left, `sp_painted_birds.py`),
`mo-oil-lamp`, `mo-tread-chips` and `mo-tread-moss` for a tread's end (`sp_zone_moat_small.py`); `mo-culvert-flame` is the live flame of the
candle in the culvert's niche (`sp_zone_moat_stir.py`).

## The Dry Forest's own

Its pieces are `FOREST_PIECES` (`src/data/backdrops/sambor-prei-kuk-dress-forest.js`), each from its own script: the raiders' tent
`sp_zone_forest_tent.py`, their cook fire `sp_zone_forest_fire.py`, the candle ends in the tunnel `sp_zone_forest_stubs.py`, the bushes behind
the spirit house `sp_zone_forest_brush.py`, the myna `sp_painted_birds.py` (`fo-myna`), the tied oxen in shade `sp_zone_forest_oxen.py` (from `oxen`:
run it again after them). The dead tree and the bridge it makes take their wood from `sp_zone_forest_bark.py`; `sp_topples.py tree` writes both, and
the chips in `sp_zone_forest.py` hold the same colours. The slit between the crowns in `forest-mid` is closed by `roofed()` in
`sp_zone_forest_eaves.py`. `outlined()` in `sp_zone_forest_ink.py` pads by one: without it a piece as tall as its picture got its outline at the
other end. The bricks under the watch scaffold stand before its legs (`front: true`), their dove up on its planks.

Since polish round 3: the far tower and its light on the water `sp_zone_forest_tower.py` (`forest-mirror`, the `flow` of `forest-far`), the
shrines beside it `sp_zone_forest_shrines.py`; the bank by the door and its slung jar `sp_zone_forest_rise.py` (`fo-rise` 136x50, placed `'behind'`
with raise -2, its ledge 13 up; `fo-tap-jar` 15x26), the hauled-up canoe and its stake `sp_zone_forest_canoe.py` (`fo-canoe` 84x30), the creek's
niche and paper lantern `sp_zone_forest_lamps.py` (`fo-niche` 26x22, `fo-lantern-post` 40x46: both keep flame and frame plain in their glow, so
they may stand in any cave), the monitor `sp_painted_small.py` (`fo-monitor` 46x30, on its stone), the smaller bee-eater `sp_painted_birds.py`
(`fo-bee-eater` 14x22). Inside the tent is `sp_zone_forest_tent_in.py`; the brace of every trestle deck is redrawn by `sp_decks_brace.py`, and the
cloth of `hide-bricks` by `sp_zone_forest_cloth.py`, each called by its owner's script. The ration crates of the road wear `crate` of
`src/art/painted-themes/sambor-prei-kuk.js`; `frames` gives the far birds, bats, kites and `butterflies` their painted beats
(`src/data/backdrops/sambor-prei-kuk-wings.js`).

Since round 4 the forest's own prop is the great resin tree `sp_zone_forest_resin.py` (`fo-resin-tree` 96x172, `'behind'`, 8 rows sunk), and its
decks are held by what stands there, no two alike: `sp_zone_forest_shelves.py` (`spFoLanding48` off a bank, `spFoPerch64` round the resin tree,
`spFoLookout48` on the last trunk; the two rope swings and the tall scaffold are gone). The far tower is the raft's `far_tower` on a bank of its own
(`sp_zone_forest_tower.py`), a pale bamboo clump past the mid layer's last trunk closes the slits of sky, the rolled mat `rd-roll` is
`sp_zone_forest_roll.py`, the liana over the gully `sp_zone_forest_liana.py`, the bamboo that sways `sp_zone_forest_sway.py` (from `bamboo-clump`),
and the dead tree's dust `sp_zone_forest_dust.py` (`fx/deadwood*`, laid out in `src/data/deadwood-fall.js`).

Last round: the spirit house with a life of its own in every flame is `fo-spirit-house` (`sp_zone_forest_vigil.py`, 8 frames; `spirit-house` is
no longer placed), the bricks let fall in the camp `fo-spill` (`sp_zone_forest_spill.py`), the grey stone of the creek deck `fo-mass-l`. The shade a
crown lays on its own trunk (`tree-tall-a..c`) is `sp_zone_forest_trunks.py`, called by `sp_trees.py`; the uneven feet of the light in the far wood
`sp_zone_forest_panes.py`, called by the eaves; the rope and damp of every zone's breakable crate `sp_zone_forest_lashing.py`, called by `sp_jars.py`.
