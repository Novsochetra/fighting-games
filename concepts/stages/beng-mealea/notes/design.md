# Beng Mealea: the design to build

This is the one design every builder follows. `plan.md` is the story and the mood; where the two
differ, this file wins, because the user asked for bolder ground than the plan's flat maps. Facts
about the code are in the `code-*.md` notes beside this file, facts about the paintings in
`art-*.md`.

## The bar

The user's own words: high quality, great composition, every detail of the scene matters, every
pixel of art matters, great use of colour, the scene must feel alive, do not be lazy. Their target
picture is `concepts/stages/tile-reference/5-user-terrain.webp` in the main checkout: stacked
terraces at many heights, ragged hanging undersides, bridges, tunnels lit by lamps, water, a far
temple, warm light on cool shade. Match its density, depth, height variety, colour and life. Copy
nothing of its layout.

What the user threw out before, so it must never come back:

- flat ground for a whole screen, and any stretch with nothing on it,
- a tile grid or a seam one can see, a stone cut through by a cell's edge,
- a thing drawn from above, in three-quarter view or in perspective (doors are 3/4 on purpose),
- a picture cut off by its own edge, a thing that hangs from empty air, a gap or an overlap where
  two pieces meet,
- a flat black hole: an opening shows what is behind it,
- blurred or mixed pixel sizes, averaged outlines, pink rims, boxed light halos,
- ladders, and anything that reads as one (rungs between two posts).

A temple is a holy place: guardians, hoods and offerings stand whole behind the fight, nobody
strikes or stands on them, no carved face or figure is shown, no skulls, bones or blood.

## Every screen holds this

1. **One focal point**, named below, that the eye meets first: the brightest, warmest or tallest
   thing, set off-centre, with the ground leading to it.
2. **Three heights or more** a fighter can stand on, and no run of level ground longer than nine
   blocks without a step, a deck over it, a hollow under it or a thing on it.
3. **A second road** over or under the first in most screens, reached at both ends.
4. **An underside**: ground that ends in the air, with a ragged fringe, roots or slab ends, and
   something seen through it (water, columns, rubble in shade, a lamp).
5. **Five planes**: sky or back plate, far, middle, near, the play plane, and now and then a dark
   front piece. The band behind a fighter's body stays calm and paler than he is.
6. **Warm on cool**: the zone's sunlit tone on tops and left faces, its cool shade under and
   behind, and at least one small warm accent (a lamp, a candle, marigolds, a red krama, new
   timber).
7. **Four things that move or more**, on different planes and at different speeds.
8. **Story in small things**: who was here, what they were doing when the hero came.
9. No surface bare for more than three blocks; no piece of dressing repeated within one screen
   unless it is turned into a set (a row of posts, a line of lamps).

## The clock: colour from zone to zone

The colour of the light is the time of day. One light, always from the upper left.

| Zone              | Time               | Sunlit tone                      | Shade                    | Warm accents                             | The feeling                       |
| ----------------- | ------------------ | -------------------------------- | ------------------------ | ---------------------------------------- | --------------------------------- |
| Naga Causeway     | morning, washed    | pale green-gold on blue-grey     | jade-green               | laterite bank, marigolds, candles, fire  | clean air, the whole road in view |
| The Moat Crossing | the same, brighter | gold on open water, white glints | deep jade                | bamboo, lamp, red krama                  | open, exposed, the temple grows   |
| The Rubble Field  | noon under leaves  | leaf gold in shafts              | deep moss and blue-green | honey-gold new timber, lamps, red leaves | huge, green, down                 |
| Gallery Roofs     | late afternoon     | strong amber gold, long light    | cool violet-free blue    | the sun itself, tarps, krama on a line   | high, warm, wide, then a chill    |
| The Passages      | under the roofs    | blue-white shafts                | slate-blue               | the raiders' clay lamps in pools         | listening                         |
| Block hoist       | day ends           | slate to blue-jade               | deep slate               | lamps, then none, then fireflies         | up and out                        |
| Fallen Sanctuary  | blue hour          | silver-aqua rim on blue-jade     | deep blue-green          | five court lamps, until she comes        | nobody, then somebody             |

Rich colour, not grey: every zone's plate and tiles are pushed until the sunlit tone and the shade
are clearly two colours, not two greys. No pure black, no purple or pink, no emerald near the
hero's `#24be59`.

Two timbers all the way: **new** timber is honey-gold with tan rope and holds; **old** timber is
silver-grey with lichen and drops. Two lights: **amber** is a raider's lamp and is true; **pale
jade** is hers and may lie.

## Grid and limits

- A block is 16 w. Columns are counted from the first world column past the zone's left wall
  (`colsFrom`, as Sambor's kit file does), so a zone's pieces sit on the tiles. Screen = 24 columns.
- Rise 0 is the road line (row 184). Rows 0 to 28 are under the HUD, and rows 28 to 46 on the left.
- Walks up 8. Jumps onto 32 easily, 48 at most; a deck is at most 56 over a footing within 48.
  Jumps a gap of 40 with ease.
- Walked ground from -16 to +80, decks up to +112.
- A lower road is always the ground; the upper road is a deck over it (`roof: true`), at least 48
  clear between the floor and the deck's underside.
- The last wave of a zone is fought on 112 w or more of level ground, and so is the boss.
- The road stays under the Bayon's 7476 w: the causeway is 2.75 screens.

## The zones

Rises are in w. "c" is a column. The builder of a zone may move things by a few blocks to make a
better picture, but keeps its big idea, its focal points and its beats.

### 1. Naga Causeway (2.75 screens, 66 columns)

**Big idea: a stone road on columns over deep water, broken twice, with a ruined gate house
standing on it.** High road over the stones, low road over things that float.

- **Screen 1. Focal: the whole fallen temple across the water, framed by the first naga hood.**
  c-18 to 4 the bank at 0: rust-red laterite kerb, wet grass, its edge undercut and hanging over
  the water with roots. Preah Khan's rest house behind, the spirit house with candles. c5 to 7 a
  stone stair 8, 16, 24. c8 to 20 the causeway at 24, a slab on round columns with air, water and
  the columns' reflections under it. The raiders' bamboo lookout over it, a deck at 72 on posts,
  c10 to 13. The sledge with the roped block (hides a raider) c15. The naga rail runs behind.
- **Screen 2. Focal: the ruined gate house on the cross-shaped terrace, a slinger on its roof.**
  c21 to 25 the first breach, open water: two broken columns stand in it, tops at 16 and 24; low
  on the water a new bamboo pontoon (-4) with loot, a heron. c26 a step at 32. c27 to 41 the
  terrace at 40, its ends overhanging the water. The gate house: side eaves at 72 (c29 to 30, c38
  to 39), roof at 96 (c31 to 37). He runs through it under the roof, or over it. Its back door is
  open and shows sky and water. Naga hoods with marigolds at the terrace's two corners. The Pole
  Vaulter comes over the breach behind the hero.
- **Screen 3. Focal: the ferry stage, the gong and the raft on its rope.** c42 to 44 a stair down
  32, 24, 16. c45 to 48 the second breach with the **old grey span** at 16; one bare column (top 8) stays under it. c49 to 59 the raiders' camp at 16: a fire, roped carved stones, a new-timber
  loading deck at 56 (c51 to 55) with crates on it, the bamboo stack (hides a raider) c57. The
  thorn fence c60. c61 a tread at 8, c62 to 65 the timber stage at 0.

Moves: mist on the far water, glints, mirrored columns that ripple, egrets that take off, a
buffalo wallowing, dragonflies, lotus leaves that rock, candle flames, camp smoke, reeds in front.

### 2. The Moat Crossing (2 screens, a lake zone)

**Big idea: one raft on one rope, the temple growing ahead.** The raft is 144 w long. It is not
Phnom Da's roofed ferry and not Sambor's pair of brick rafts: a long open work raft of honey-gold
planks on bamboo with a post and a pulley block, carved stones roped at one end as cover.

- **Screen 1. Focal: the temple filling the sky over open water.** Egrets lift off ahead. Two
  dugouts come alongside from the right.
- **Screen 2. Focal: one length of the old causeway alone in the water, a slinger on it, then the
  outer gate at the far stage.** Two raiders leap down onto the deck as it passes, if the engine
  can do it; else they come by dugout. A drifting balk of old timber sweeps the deck. A buffalo
  with an egret on its back close by.

The temple really grows: two far strips of different size cross over as he sails.

### 3. The Rubble Field (3 screens, 72 columns)

**Big idea: two roads. The raiders' new timber road runs over a sea of mossy fallen blocks, and
the old floor of the temple runs under it.** The only zone with no sky: a roof of leaves, giant
pale trunks, shafts of gold.

- **Screen 1. Focal: the lone stone doorframe, and through it the first giant tree.** c0 to 4 the
  stage at 0 and the outer gate. c5 to 8 a plank ramp 8 to 32. c9 to 21 the boardwalk, a deck at
  48 on posts; under it the rubble floor falls 0, -8, -16 and climbs again, with roots, ferns, a
  puddle, a lamp and loot. The first Sawyer kneels by the next span. The plank stack (hides a
  raider) c14 on the deck. c22 to 25 the **old grey span** at 48, over the low road.
- **Screen 2. Focal: a silk-cotton tree standing on the corner of a gallery, its roots down over
  the stones like poured wax.** c26 to 39 a paved court at 0 under the raiders' high deck at 64,
  striped light through the boards, the slinger and loot on the deck, raiders who drop from it.
  The leaning gable stone (hides a raider) c33. c40 to 46 great fallen blocks climb 16, 32, 48,
  with a hollow under them where a lamp burns.
- **Screen 3. Focal: the small library, whole, candles on its porch, and the block swinging past
  it.** c44 to 57 its terrace at 32; the derrick swings a roped block over it on a beat. The block
  cart (hides a raider) c55, a plank shelf on ropes at 88 with loot. c58 to 65 **the run of old
  spans** at 32 over a pit (floor -16, loot, block steps out): each drops after the hero. c66 to
  71 new treads 40, 48, 56, 64 inside the bamboo scaffold, up to the broken end of the gallery.

Moves: sun shafts that breathe, leaf dapple, falling leaves, butterflies over puddles, drips, the
swinging block, sawdust, squirrels, a monitor lizard on a block, lamps, swaying lianas in front.

### 4. Gallery Roofs (3 screens, 72 columns)

**Big idea: he runs on the ridges of stone vaults at four heights, and the fallen bays let him see
down into the dark he will fall into.** The brightest, warmest zone; the bays are cool cuts in it.

- **Screen 1. Focal: the great heap and its ring of trees against the gold sky.** c0 to 11 the
  first roof at 64: roof stones carved like tiles, a ridge of leaf finials. A bamboo watch deck at
  112 on its frame c2 to 5. The tarp lean-to (hides a raider) c8. c12 to 17 the first fallen bay:
  the vault's corbelled lips overhang it on both sides, a fallen trunk (holds) crosses at 64,
  below is the gallery floor at 0 in blue shade with a shaft of day, loot, block steps out on both
  sides, and far inside **one pale light that drifts away to the right**.
- **Screen 2. Focal: the giant fig astride the roof.** c18 to 31 the second roof, the highest, at
  80; the fight passes in front of the fig's legs (c21 to 27), a stone held in its roots is a ledge
  at 112 with loot. Two cracked capping stones c29 to 30 break under a dive, a thrown raider or
  a hero who stays on them.
  c32 at 64, c33 to 37 a lower side roof at 48 with the krama drying on a line. c38 to 41 the
  second bay under an **old grey span**, floor at 0.
- **Screen 3. Focal: the sun low behind the watch tower, and the lamp that lights by itself.** c42
  to 57 the third roof at 64, the roof camp: water jars (hide a raider), a slinger on a tower
  stump at 96, a thorn fence c58. c59 to 71 the ridge cracks and **gives way** (fall, c64 to 68).

Moves: a sea of treetops that sways, swifts, squirrels, tarps and krama in the wind, roof camp
smoke, long light shafts, dust in the light, the pale light in the bays, hanging roots.

### 5. The Passages (3 screens, 72 columns)

**Big idea: blue dark, white shafts, amber lamps: three pools of light to read, and hers.**
Two levels here too: the gallery floor and the broken ledge of an upper cornice.

- **Screen 1. Focal: the shaft of day on the heap he fell onto, bats bursting out of it.** c0 to 2
  the heap 16, 8, 0. c3 to 14 the outer gallery at 0 under a vault at 112 with gaps; the cornice
  ledge at 64 c6 to 12 with a lamp raider; the fallen gable (hides a raider) c9. c15 to 21 **the
  flooded stretch**: floor -16 under water, a plank walk at 8 on stone stubs with a gap; her light
  waits over loot. Wading is slow.
- **Screen 2. Focal: a hall of pillars, a lamp behind each second one.** c22 to 23 steps 8, 16.
  c24 to 36 the cloister hall at 16; a walkway at 72 on the pillars c26 to 33; the timber prop
  holding a cracked lintel c30; the crib of blocks (loot) c25. Half way through the lamps gutter,
  her light goes by behind the pillars, two raiders turn and run. c37 to 42 **the squeeze**: the
  vault comes down to 48 over the floor, dust, shadows, stones fall; the first stays as a step.
- **Screen 3. Focal: the empty niche with fresh marigolds, and the hoist in its shaft of blue.**
  c43 to 56 the inner gallery at 32: the last camp, thorns at both ends (c44, c57), a barricade, a
  shelf at 80, crates (hide a raider) c51. c58 to 61 down 24, 16, 8, 0. c62 to 71 the hoist hall at
  0, open above; the hoist c64 to 69.

Moves: shafts with motes, drips and rings in puddles, lamp flames and pools that breathe, lamps
that gutter near her, bats, roots that sway, trickling dust, water light on the wall.

### 6. Block hoist (the ride, three screens up)

Slate and roots and shoring, lamps with raiders' tools beside them, the counterweight passing, a
side tunnel where a raider cuts in, roots as thick as a man, then no more lamps, blue in the light,
fireflies, one pale light across the mouth, the rim. Unlike the other hoists of the sequel it ends
at night's edge and grows quieter as it climbs.

### 7. The Fallen Sanctuary (boss, 1 screen)

**Big idea: a bowl of great fallen stones at the blue hour. The light in it is the enemy.**
Focal: at first the five lamps along the court; then her. The court at 0, 112 w level and more
round its middle; heaps climb at both sides 16, 32 (left, where the hoist's rim is) and 16, 32
(right, up to the gate); two lintel ledges at 48 on standing stones; two thorn thickets c8 and
c14; two leaning pillars behind. The last standing gate at the right. A thin moon, first stars,
giant trees in a ring. When she is beaten her light turns warm, drifts to the gate and lights its
lamp, and the fireflies come back.

## Ground kits

Drawn stone by stone in code, as Phnom Da's `pd_kit_*.py` do, in the colours and the manner of the
`bm-tile-*` paintings, so that no cell repeats and no grid shows. Each kit is an autotile atlas,
a wall laid in world pixels (`fill-`), and a hanging fringe (`fringe-`).

| Kit         | Zones            | Stones                                                                     | Top                                                | Hangs under it                             |
| ----------- | ---------------- | -------------------------------------------------------------------------- | -------------------------------------------------- | ------------------------------------------ |
| `bm-bank`   | causeway, left   | rust-red laterite lumps in packed earth                                    | laterite kerb under wet olive-green grass          | roots, earth clods                         |
| `bm-cause`  | causeway         | big squared sandstone blocks in courses of different heights, some slipped | worn paving with a moulded lip, moss in the joints | broken slab ends, corbels, thin creepers   |
| `bm-deck`   | field, stages    | a crib of stacked baulks, square ends                                      | honey-gold planks, plank ends                      | joists, rope ends, braces                  |
| `bm-rubble` | field            | tumbled mossy blocks of every size                                         | thick moss, leaf litter, small ferns               | moss beards, ferns, roots                  |
| `bm-roof`   | roofs            | rows of roof stones carved like tiles over plain courses                   | capping stones, stumps of leaf finials             | corbel steps, dry roots                    |
| `bm-pass`   | passages         | damp wall blocks, long and short, a few cracked                            | worn paving, puddles, dry leaves                   | corbel stones, wet roots, a strand of rope |
| `bm-heap`   | sanctuary, hoist | great blocks at many angles, small ones jammed between                     | dry straw grass and moss                           | block corners, roots                       |

Neighbours never share a palette: red earth, washed blue-grey, honey timber over green moss, gilded
stone, cool slate, blue-jade.

## Sharing with the sister missions

Preah Khan's door is `preahKhanDoor` (`preahKhanDoorOut` is our way in). Until the missions meet on
one branch our `entry` is `banteaySreiDoorOut`, which the tests ask for; `merge-list.md` holds the
swap. Engine parts taken from a sister are copied byte for byte and never edited here; what we add
is an optional field or a file of our own.

Only Opus 5.6 is used for every agent, the reviewers too (the user, 2026-12-22).
