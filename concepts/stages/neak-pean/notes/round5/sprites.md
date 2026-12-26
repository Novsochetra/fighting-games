# Every sprite, inspected (round 5)

Counted: 1828

The repaint largely worked for stone, wood, roots, statues, rafts, Sovanmacha, the Prow Bearer and the doors. I would not yet bet on the owner saying yes to the whole mission.

What the player still sees, worst first:

1. The exit ride into the Island joins two paintings on a ruler line, with a flat water rectangle beside it.
2. The water at the foot of nearly every screen is still drawn by np_water.py, and the census does not appear to cover it.
3. The gallop's pale passers are still the Dec 22 script pictures.
4. The causeway's sky and lake plate and the rising well water are still drawn.
5. The boss's water and tells are far flatter than the scenery around them.

Separately, many old script-drawn pictures (32 decks and about 114 dressing names) still load but are placed nowhere. Delete them after checking each name.

Limits: I looked at contact sheets of the loaded pictures and at spot views in the game, with no tick-by-tick film of motion. The buffalo turn, the torn paving, the far pool wall and most boss water strips were judged mainly from the sheets. Unused files were found by name search. The census status combines file dates, the wanted-order lists and what I saw, so lines I did not list were not each re-proved cured. I changed no game files; my working pictures are in work/inspect.

- **high** `ride/np-well-throat (with the well ride layers that meet the Island screen: np-well-shaft, np-well-drum)` (cut), seen at 4:1280, exit ride, ticks 200-290 (plain at 230): The Island screen and the well painting meet on a dead-level ruler line across the frame: lake and arches above, cave roots and stone below. A hard-edged flat water rectangle sits beside the paving. This is the worst joined-from-two-paintings fault I saw. Cure: Order open: wanted/rides-d-throat-b.md (d-throat-b.png). The join on the Island's foot row must also be checked, because a new throat alone may not close it.
- **high** `backdrops/neak-pean/fx: <look>-flood, -flood-back, -clear-line, -clear-meets, -clear-depth, -clear-shore strips (all zones, plain names for the causeway)` (drawn by a script), seen at foot of nearly every screen, all zones: np_water.py draws the whole water body: flat tint, ruled pale surface line, stamped dashes and slanting bars. Most files are still dated Dec 22. These are whole water surfaces, not drops or beams. The owner's taste puts dark calm painted water at the foot. Cure: Write an order: painted water strips per zone (surface line, body, far water) that tile sideways over 4 frames. No wanted/ file covers this.
- **high** `ride/np-tide-0..3, np-column-0..3, np-gush-*, np-surge-*, np-overflow-*` (drawn by a script), seen at 4:1280 exit ride (ticks 80-290); raft water in the well: A translucent teal block with a ruled white top line and straight sides. It reads as a UI panel, not water. Cure: Order open: wanted/water-tide.md (w-tide.png, w-overflow.png, w-gush.png).
- **high** `dress/pale-dead-tree-tall, -small, -nest, pale-dead-trees-thin, pale-dead-stump, pale-dead-posts, pale-driftwood, pale-sunk-prow, -pillar-a, -pillar-b, -stack, pale-reeds-*, pale-drowned-trunk` (drawn by a script), seen at 1:200-1400, passing the raft: Still the Dec 22 pictures. The posts are four flat grey-white cylinders with cut flat feet, the trees are flat white sticks, the driftwood is a heap of strokes. They sit beside richly painted rafts. Cure: Cut again from paintings on disk: chatgpt/rework/g-dead.png and g-stump.png. The sunk pillars may need a new order.
- **high** `backdrops/neak-pean/cw-plate.png` (drawn by a script), seen at 2:0-1152, behind everything: Sea and sky are built by code around pasted clouds: a flat lake with evenly strewn level dashes and flat hills. It fills most of every causeway screen. Cure: Order open: wanted/causeway-plate.md (cw-plate.png).
- **high** `sprites/fx/maidenWave, maidenSwell, maidenColumn, maidenSmack, maidenJet, maidenVeil, maidenBall, maidenBurst` (recoloured flat), seen at 5, boss fight: Cut from paintings, but crushed to three or four flat tones with hard torn-paper shapes, much flatter than Sovanmacha and the sanctuary. Judged mainly from the sheets. Cure: Orders open: wanted/water-swell.md (w-roll.png, w-swell-b.png) and water-veil.md (w-veil.png). Column, smack and jet need a recut that keeps more tones from w-column.png and w-jet.png.
- **high** `sprites/fx/isleBreach.png` (cut), seen at 5:0 and 5:172, the torn paving ends in the fight: The broken frames are a square box of rubble and water with straight top and side edges, plus loose stone wedges floating apart. Seen on the sheet, not triggered in my game shots. Cure: Order open: wanted/island-holes.md (il-paving-broken.png). **Done: cut again to the paving, the lake past it seamless; the order is cancelled.**
- **middle** `sprites/fx/maidenRing.png, maidenAim.png` (other), seen at 5, boss tells on the paving (5:200, tick 400): The painted rings are squashed into flat orange-and-cream ovals that lie on the stone like surfboards. Cure: Write an order for a side-view tell (gold light or water welling on the stone), or draw it as a few thin shades of light.
- **middle** `decks/npEdgeHut96.png` (other), seen at 0:740: The hut is good, but its thin legs stand on four bright red-orange lumps that match nothing and read as pots or blobs. The hut is also too wide for the place. Cure: Order open: wanted/edge-hut-2.md (edge-hut-2.png, long legs, no stumps).
- **middle** `dress/ed-pools-0..7.png` (drawn by a script), seen at 0:750-900, under the hut: The basins are flat banded slabs of water with ruled tops and pointed drips, hanging as strips over the painted kerbs. Cure: Write an order for painted basin water with the falls between basins (e-pools.png gives the kerbs, not this water).
- **middle** `dress/ed-weir-0..7, ed-spray-0..7, cw-cascade-0..7` (recoloured flat), seen at 0:415 (sluice); 2:110-170 (under the landing arches): Flat white-and-mint mats with level cut tops. Cure: Order open: wanted/water-falls-b.md (w-falls-b.png).
- **middle** `backdrops/neak-pean/gallop-plate.png, fx/gallop-lanes.png, gallop-trees.png (the sandbar fence)` (drawn by a script), seen at 1:200-1400: The lake surface is stamped dashes. The winding sandbar is smooth pale sand carrying a regular grid of stakes that looks ruled. Cure: Write an order for the gallop's lake surface and sandbar. No wanted/ file covers it.
- **middle** `dress/pale-stake-row.png` (drawn by a script), seen at 1, passing the raft: One stake stamped about thirteen times at equal steps. Cure: Order open: wanted/gallop-lake-things.md (the broken fish weir in g-canoe.png).
- **middle** `sprites/lake/np-buffalo-turn.png, np-buffalo.png` (cut), seen at 1, when the buffalo is let go: A ruled dashed white waterline is baked straight across the body, and the older swimmer's smooth hide does not match the turning one. Seen on the sheet, not in my game shots. Cure: Order open: wanted/gallop-buffalo-swim.md. Remove the baked line from the frames.
- **middle** `dress/cw-poles.png, decks/cwFerry32.png, decks/cwWalk48High.png, cwWalk32High.png, dress/cw-weir.png, cw-boathouse.png` (other), seen at 2:200 (pole stack), 2:690-830 (walks), 2:1060 (ferry): Stand-ins for painted pictures that have not arrived. The pole stack is the worst: a neat ruled block of bamboo that reads as a crate or a fence panel. The weir and boat house are cut from paintings whose sizes did not fit. Cure: Orders: wanted/causeway-ferry.md; wanted/taken/causeway-props.md, causeway-walk.md, causeway-weir.md, causeway-boathouse.md (their cw-*.png files are not on disk yet).
- **middle** `dress/pool-horse.png` (plastic), seen at 3:712: A smooth turned neck and head that reads at once as a chess knight, unlike the carved elephant, lion and ox. Cure: Write an order for a weathered carved horse-head spout in the manner of pool-ox.
- **middle** `dress/pool-silt-cover.png, pool-silt-low.png` (other), seen at 3:580: Five identical baskets stacked on a smooth green cone. It reads as neither silt nor a heap. Cure: Write an order for two dredged silt heaps with mixed baskets and tools.
- **middle** `backdrops/neak-pean/fill-np-edge, kit-np-edge, mat-np-edge, fringe-np-edge, np-edge-back.png` (drawn by a script), seen at 1:0-200, the gallop's starting bank: The Dec 22 kit: a smeared grass lip over dull orange-red pebbles, soft beside the painted raft. Cure: Cut from chatgpt/rework/e-bank.png and e-beds.png, or lay the np-dyke kit there.
- **low** `backdrops/neak-pean/island-sky.png` (other), seen at 5:0-384 and the end of the exit ride: The order for its repaint reports comb-toothed bands of even height. In the game I saw a dotted dither across the top during the ride; with the camera at rest the clouds hide most of it. Cure: Order open: wanted/island-sky-b.md (il-sky-b.png). **Order cancelled: the sky is `np-sky-baray`, no comb. The dots over the sky during the ride are the ride's fade.**
- **low** `backdrops/neak-pean/pool-bank.png` (other), seen at 3, far wall: The same broken wall with a tilted column repeats about every 416 px. Judged from the sheet. Cure: Order open: wanted/pools-ruin.md (o-ruin-far-b.png).
- **low** `backdrops/neak-pean/cw-dawn-0.png (dawn rays)` (drawn by a script), seen at 2:0-400, sky: Broad ruled diagonal stripes across the sky. Code may draw light, but these read as stripes. Cure: Break them up and fade them, or drop them once the painted cw-plate arrives.
- **low** `backdrops/neak-pean/fx/conduit-day.png` (drawn by a script), seen at 4:340 and the other two beams: Hard-edged striped slabs of light. Still the older beams, because d-light.png is not on disk. Cure: request-7 order 17 (d-light.png), then rerun np_zone_conduit_day.py. **Done: out of the zone.** Only the beam painted in d-halls is left; the order is `wanted/conduit-light.md`.
- **low** `dress/cz-gecko.png` (pink rim or stray pixels), seen at 4:300, on the pillar: Speckled, dashed outline with orange dots. It looks like a ghost or stray pixels, not a gecko. Cure: Recut with a solid outline, or write an order for a small gecko. **Done: out of the zone.**
- **low** `decks/npWalk32..96 (Low, plain, High), npStage48..80 (3 drops), npVeranda64/80, npJetty64/96, npBridge64/112, npFerryRaft48/80` (unused), seen at nowhere: loaded by the mission, placed by no zone spec: 32 files of flat glossy yellow bamboo and ruled planks drawn by script. The player downloads them and never sees them. Cure: Delete the pictures and their entries in neak-pean-decks.js and np_dress_water_decks.py.
- **low** `dress/: about 114 names declared and never placed, e.g. stilt-hut, watch-hut, sugar-palms, rain-tree, fisher-*, water-jar*, fish-rack*, sunk-*, creeper-*, garland-swag*, ed-cast-*, ed-glow-*, ed-mirror-*, pool-fish-*` (unused), seen at nowhere (found by a name search of src, so check each before deleting): Mostly the old script-drawn props. They still load with the mission. Cure: Delete the pictures and their table entries in neak-pean-dress-*.js.

## Census lines still open

- edge 4 Fisher's hut: painted, but odd red pier stumps and too wide (wanted edge-hut-2)
- edge 12 Stepped pools: water still flat ruled slabs
- edge 13 Sluice fall, spray and pool sheets: still flat (wanted water-falls-b)
- gallop 3 Drowned silver wood: the paled passers (pale-dead-_, pale-sunk-_, pale-reeds-*) are still the script pictures
- gallop 4 Winding sandbar with its fence: still reads ruled and drawn
- gallop 7 Buffalo let go: baked dashed waterline; swimmer not repainted (wanted gallop-buffalo-swim)
- gallop 14 Lake surface: still script-drawn
- gallop 15 Stake fence: one stake repeated
- gallop 17 Boy on the stump: repaint still wanted (gallop-boy-small; gallop-people for the grown ones)
- gallop 23 Fishermen's canoe: repaint still wanted (gallop-lake-things)
- causeway 2 Weir: stand-in until cw-weir.png arrives (causeway-weir)
- causeway 6 Bamboo boardwalk: stand-in until cw-walk.png arrives (causeway-walk)
- causeway 8 Pole stack: ruled drawn-looking block (causeway-props)
- causeway 10 Boat house: stand-in until cw-boathouse.png arrives
- causeway 13 Sky and lake plate: still drawn (causeway-plate)
- causeway 23 Ferry raft and rope: not repainted (causeway-ferry)
- pools 14 Silt heaps: identical baskets on a smooth cone
- pools 18 Horse's pier: the horse reads as a chess knight
- pools 19 Roof of leaves and boughs: repaint still wanted (pools-canopy)
- pools 29 Far enclosure wall: repeats (pools-ruin)
- conduit 8 Well's throat: ruler-line join on the exit ride (rides-d-throat-b)
- conduit 11 Falls in the well: repaint still wanted (water-falls-b)
- conduit 12 Flood and overflow at the rim: flat (water-tide)
- conduit 16 Beams of day: the drawn beams are out (round 5); d-light.png still wanted (`wanted/conduit-light.md`)
- conduit 18 Rising water: flat block (water-tide)
- island 1 Paving and gate kerb: sunk steps too low, new kerb still wanted (island-kerb-b) **Done from `i-paving`.**
- island 2 Boss's water: flat tones (water-swell, water-veil)
- island 6 Broken holes in the paving: square cut rubble (island-holes) **Done from `i-holes`.**
- island 11 Raiders' walks: npWalk* still script-drawn (unused now)
- island 13 and 14 Island sky: repaint still wanted (island-sky-b) **Cancelled.**
