# Lake sprites

The Tonle Sap's pieces on the play plane and its bomb and water effects, every one drawn one pixel
to one world pixel like the boats (unlike the strips in `../fx/`, drawn at the fighters' density). `src/data/lake-sprites.js` gives each strip's
frame size, frame count and anchor, the pixel that sits on the piece's spot.

All of them are cut from the Krea cut-outs in `concepts/stages/tonle-sap/game-size/` by
`tools/tonle_sap_sprites.py`: each piece is cut from its sheet, scaled with hard edges, tinted
toward the stage's night (×0.74 red, ×0.80 green, ×0.96 blue, a small blue lift, at the strength
the tool names) while lamp, lantern and fire colours keep their own light, and folded to a small
palette of its own. Run it again after changing a cut-out.

| Sprite            | Frames      | Use                                                                   | From                                                    |
| ----------------- | ----------- | --------------------------------------------------------------------- | ------------------------------------------------------- |
| `pier-market.png` | 1 × 280×154 | the pier the hero boards from, its deck end on the lake's near bank; its hut, sliced by the painting's edge, completed from its own right half, and the hole the key left in its window filled | `r4/r4-pier-market.png`                                 |
| `pier-forest.png` | 1 × 274×154 | the pier where the lake ends; the fig the painting was sliced on is cut away, and a crumb under a piling's foot | `r4/r4-pier-forest.png`                          |
| `pool-raft.png`   | 1 × 353×151 | the floor of Croc's Pool, its lanterns turned warm, the left one moved along the deck into the arena, where its glow shows whole | `r4/r4-pool-raft.png` at 0.9                            |
| `log.png`         | 1 × 90×23   | the log drifting toward the convoy                                    | `obstacles2.png`, the log                               |
| `fence.png`       | 3 × 40×42   | the stake fence: whole, half broken, stumps                           | `fence-break.png`                                       |
| `breakables.png`  | 8 × 48×30   | jar, mango crate, fish basket, barrel, each whole then broken         | `pod-shards.png` (jar, crate), `breakables.png` (basket, barrel; their shards settled into a pile) |
| `planks.png`      | 3 × 66×87   | the boardwalk planks that give way: whole, cracked, snapped           | `planks-break.png`                                      |
| `gyro.png`        | 3 × 79×72   | the raiders' gyrocopter, facing right, outlined: its rotor, one tilted blade, squashed toward its hub frame by frame so it spins; the painting cut one tip off, so the blade is its whole half turned round the hub | `r6/r6-gyro-hurt.png`, the first cell |
| `gyro-hit.png` | 3 × 79×72 | the same machine scorched, shown once a blow has landed on it or it is going down | `r6/r6-gyro-hurt.png`, the third cell |
| `bomb.png`        | 1 × 15×17   | its bomb, a rim light and a lit fuse added                            | `fx-storm.png`, the bomb                                |
| `blast.png`       | 6 × 56×52   | the bomb's blast: flash, fireball, burst, smoke, then two frames of smoke drifting off (the ember is left out: it read as a bomb); lone specks cleared | `fx-blast.png`, `r5/r5-blast-smoke.png` |
| `fire.png`        | 4 × 30×32   | fire left burning on a deck                                           | `fx-fire.png`                                           |
| `rings.png`       | 3 × 58×20   | rings spreading on the water                                          | `splash-fx.png`                                         |
| `spray.png`       | 1 × 58×22   | the spray at a sailing boat's bow                                     | `splash-fx.png`                                         |
| `wake.png`        | 1 × 121×17  | the foam a sailing boat leaves behind                                 | `splash-fx.png`                                         |
| `water-blast.png` | 6 × 48×64 | a bomb that misses every deck: the spout, its fall and the rings it leaves | `r5/r5-water-blast.png` |
| `bomb-ring.png` | 3 × 34×34 | the warning ring under a falling bomb, wide and faint to small and bright; light on black, drawn adding it and squashed flat | `r5/r5-bomb-mark-glow.png`, one scale for all three |
| `torch.png` | 4 × 16×22 | the flame burning on the forest pier's torch, in place of the still one painted on it (`pier-forest.png` has it taken off); its fire cut off the black and the wooden frame it was painted in | `r5/r5-torch-flame-loose.png` |
| `egret.png` | 4 × 23×22 | an egret flapping, a flock crossing the lake's sky | `r4/r4-life-egret.png`, cut at fixed columns (its frames touch) |
| `fish.png` | 4 × 26×27 | a fish leaping from a ring of water and diving back, between the hulls | `r4/r4-life-fish.png` |
| `np-breakables.png` | 10 × 48×30 | Neak Pean's clay jar, roped crate, fish basket, ash pot and open crate, each whole then broken | `np_small_breakables.py` |
| `np-fence.png` | 3 × 52×62 | Neak Pean's bamboo stake barricade: whole, leaning, stumps | the painting `barricade-break-r2b`, cut by `concepts/stages/neak-pean/scripts/np_fence.py` |
| `np-planks.png` | 3 × 80×87 | the raiders' bamboo boardwalk that gives way: whole, cracked, snapped | `np_zone_causeway_bamboo.py` |
| `bc-breakables.png` | 12 × 48×30 | Banteay Chhmar's breakables, the hero's food box and basket among them | `bc_dress_morning_sheets.py`, `bc_food_box.py` |
| `bc-fence.png`, `bc-planks.png` | 3 × 44×40, 3 × 66×24 | Banteay Chhmar's barricade and planks that give way | `concepts/stages/banteay-chhmar/scripts/bc_dress_morning_sheets.py` |
| `bc-bridge-boards.png` | 3 × 66×24 | Banteay Chhmar: the causeway's plank span | `concepts/stages/banteay-chhmar/scripts/bc_zone_causeway_raiders.py` |
| `np-horse.png`, `np-horse-poses.png`, `np-horse-far.png` | 8 × 148×116, 18 × 148×140, 8 × 54×44 | the white horse Balaha: his gallop, his poses (standing, rearing, kneeling, turning by the front, his leap ashore) and his gallop far out | `np_gallop_horse.py`, `np_gallop_poses.py` |
| `np-buffalo.png` | 4 × 138×90 | the buffalo that swims before a raiders' raft | `np_gallop_buffalo.py` |
| `np-tow.png` | 4 × 140×56 | the rope he draws the raft by and the loop round his neck, one for each stroke | the cradle's painted rope, bent, `np_gallop_tow.py` |
| `np-buffalo-turn.png` | 4 × 138×90 | the same buffalo turning about in the water | `np_gallop_buffalo.py` |
| `np-egrets.png`, `np-egrets-far.png` | 6 × 68×60, 6 × 42×38 | egrets going up from the sandbar, near and far | `np_small_egrets.py` |
| `np-hoof-rings.png` | 4 × 48×14 | the ring where a hoof strikes the water | `np_gallop_small.py` |
| `np-hoof-spray.png` | 4 × 36×28 | the spray off a fore hoof | ChatGPT painting `w-spouts`, `np_water_raft.py` |
| `np-marigolds.png`, `np-gift.png` | 8 × 9×9, 4 × 32×32 | the flowers of the garland rope (six open, two wilted), and the basket the stranded throw | `np_gallop_flowers.py` |
| `np-raft-lamp.png` | 8 × 26×40 | the lamp of the heroes' raft | `np_gallop_small.py` |
| `np-sandbar.png` | 415×114 | the sandbar the raft goes by | `np_gallop_small.py` |
| `np-false-naga.png` | 4 × 224×64 | the False Naga far down, that passes under the raft in the lotus field | ChatGPT's `x-swim` through the lake's tone, `np_false_naga_lake.py` |
| `np-spray-fan.png` | 6 × 88×50 | the spray off a hind hoof | ChatGPT painting `g-bow-b`, `np_water_raft.py` |
| `np-bow-wave.png`, `np-stern-foam.png`, `np-great-spray.png` | 6 × 104×36, 5 × 332×36, 8 × 92×78 | the wave before the raft's jars, the foam behind them, and the sheet thrown up as the rope first draws tight | ChatGPT paintings `g-bow-b`, `g-wake`, `g-sheet-b`, `np_water_raft.py` |
| `np-leap-fish.png` | 7 × 60×56 | the water a fish breaks, and the fish going up, over and down | `np_small_fish.py` |
| `np-fish.png` | 4 × 60×56 | the lake's own leap, at two pixels to one: the crown, then the painted carp up, over and in | `np_water_wash.py` |
| `np-limb.png` | 364×230 | the drowned tree whose limb rakes the deck | `np_gallop_limb.py` |
| `np-climb.png` | 5 × 124×132 | the diver coming out of the lake and up over the raft's edge | `np_gallop_climb.py` |
| `np-covers.png` | 2 × 264×176 | the trees that pass before the island changes: the great one with its bells, and three sugar palms | `np_gallop_covers.py` |
| `np-light-silver.png`, `np-light-gold.png` | 384×152 | the mist of the drowned forest and the low sun over the lotus field, laid over the far lake | `np_gallop_light.py` |
| `np-elder.png`, `np-hat-man.png`, `np-boy.png`, `np-pole-boy.png`, `np-rower.png` | 7 × 88×96 each | the stranded, in seven painted poses: three of calling, ready, thrown, two of thanks (`ACTS` in `src/data/gallop-people.js`) | `np_gallop_people.py` |
| `np-horse-mirror.png`, `np-horse-poses-mirror.png` | 8 × 148×58, 18 × 148×76 | Balaha in the lake, upside down; the game breaks him up row by row | `np_gallop_extra.py` |

The rafts of the Gallop, in `../boats/`, have two of their pixels to one of the road's: `np-raft.png` (the
heroes', 401×148, `np_gallop_raft.py`), `np-buffalo-raft.png` and `np-log-raft.png`, each with a `-break` and a
`-wreck` (`np_gallop_rafts.py`).

Phnom Da's pieces come out of `concepts/stages/phnom-da/scripts/`, and
`src/data/crossing-sprites.js` gives their frames (`src/data/road-prop-sprites.js` those of the
breakables and the fence). `pd_crossings.py` cuts `pd-bridge.png`,
`pd-wake.png`, `pd-fish.png`, `pd-egret.png` and `../fx/siltSplash.png`, and the bare ferry, boats
and landings, kept beside the scripts in `pieces/`; from those `pd_zone_canal_ferry.py` makes what
the game draws: `pd-stage-near-lashed.png`, `pd-stage-far-lashed.png`, `pd-spray-curl.png` and every
`../boats/pd-*.png`. `pd-breakables.png` (a water jar, a raiders' crate of bronze bowls, a rack of
palm-sugar pots, rice sacks) and `pd-fence.png` (the boat barricade) are cut by `pd_dress_water.py`;
the raiders' rice sacks with their dyed bands, the jar again wet and dull in the rain, the
canal's fish traps with their net and its pier's stone lotus bud, and the cave's rack of three jars and its roped crate on a bamboo raft, two frames each, are added
after them by `pd_zone_fields_sackpile.py`, then `pd_zone_canal_breakables.py`, then
`pd_zone_cave_rack.py`, then `pd_zone_cave_raft.py`, then `pd_zone_fields_loads.py`, which draws the
loads of the raiders' camp in the fields (seed baskets with a rolled mat, two sacks beside a basket),
and `pd_zone_fields_rail.py`, the watch stage's rail of rice sheaves and gourds.
`pd_zone_cut_wares.py` adds the quarry's own: a tool rack, a stone trough, wedges and charcoal.
`pd_zone_terraces_crates.py` adds the terraces' after those: two raiders' crates with a bronze bowl on
them and a sack. The rice sacks, the charcoal and those crates were mended by hand: `pd_wares_by_hand.py`
reads them from `by-hand/wares-*.png`.
`pd-drift-canal.png` (a log, a snag, a dugout keel up, 80×36 each) is drawn by
`pd_zone_canal_hazards.py`.

Sambor Prei Kuk's pieces come out of `concepts/stages/sambor-prei-kuk/scripts/`, and
`src/data/sambor-lake-sprites.js` gives their frames. `sp_rides.py` makes `sp-stage-near.png`,
`sp-stage-far.png`, `sp-wake.png`, `sp-egret.png` and every `../boats/sp-*.png`. `sp_breakables.py`
packs `sambor-prei-kuk-breakables.png` (a water jar, a crate, a basket of bricks, rice sacks, a resin
pot, a rack of gourds, whole and then broken), `sambor-prei-kuk-fence.png` (the raiders' palisade,
drawn by `sp_zone_moat_palisade.py`) and `sambor-prei-kuk-planks.png` (a loose length of the rope
bridge, drawn by `sp_zone_ravine_bridge.py`).
| `pb-breakables.png` | 8 × 48×30 | Phnom Banan's jar, crate, bamboo basket and guano sacks, each whole then broken | `concepts/stages/phnom-banan/scripts/pb_dress_day_sprites.py` |
| `pb-fence.png` | 3 × 68×50 | the raiders' barricade of sacks, poles and a cart: whole, struck, broken | `pb_dress_day_sprites.py` |
| `pb-planks.png` | 3 × 66×87 | a length of the cliff's plank walk: whole, shaking, coming down | `pb_dress_day_sprites.py` |
| `pb-span.png` | 3 × 66×87 | a length of the Sangker bridge's sagging span on its ropes: whole, giving way, torn in two | `pb_span.py` |

The tool also builds `../boats/speedboat-wreck.png` from `../boats/speedboat.png` itself: the
raiders' engine boat with its planks burnt in patches, two ragged holes knocked in its side, its
flag's fly end torn away and the deck fire's flame on its engine, in the same frame, drawn where a
boat lies as it sinks. Two paintings of a wreck came out as other boats.

Preah Khan's own set, `pk-breakables.png` (jar, roped crate, palm-sugar tub, tied sack, each whole and broken, then seven more looks of the whole jar, the gourds' own broken frame, and whole and broken the food's braced crate, a tool chest, rolled mats and a cane basket: `wholes` in `lake-prop-sets.js`; and from the thirtieth cell on two glazed jars, a clay pot and a roped stone out of ChatGPT's paintings, whole and broken, by `pk_wall_painted_goods.py` and `pk_wall_painted_shards.py`; two jars with their mouths and another pot between them, by the same; and the low wares, a bowl of rice and two small pots side by side, by `pk_breakables_low_wares.py`: a road asks for these by their `look`; cells 25 and 29, what is left of the moat's two jars in narrow places, are painted too, by `pk_moat_painted_shards.py`) and `pk-planks.png` (5 × 106×87, the
middle of the rope bridge with its rope from post to post, the planks' tops on row 24), is written by
`concepts/stages/preah-khan-kampong-svay/scripts/pk_breakables.py` (`_pots`, `_crate`, `_goods`), the bridge by `pk_shared_bridge.py`.
`pk-torn.png` (7 × 106×62, what hangs from the bridge's two ends once its planks are gone: three frames of a rope
that whips, four that sway) is by `pk_shared_bridge.py` with `pk_wall_torn.py`.
`pk-barricade.png` (3 × 72×46, their barricade at the east gate: whole, struck, down) is cut out of ChatGPT's painting
by `pk_wall_right_raiders.py` there, which `pk_wall_painted.py` runs.
`pk-gate.png` (10 × 150×72, their timber gate: shut, after one blow, after two, and seven frames in which its boards
fly and lie as a heap) is cut out of ChatGPT's paintings by `pk_road_painted_gate.py` beside it.
`pk-slab.png` and `pk-slab-b.png` (3 × 66×92 each, a weak stretch of the galleries' roof: whole, cracked, torn) are by
`pk_hall_painted_roofs.py`, and `pk-ferry-post-near.png` (33×55) and `pk-ferry-post-far.png` (6 × 36×73, its drum winding)
by `pk_moat_painted_posts.py`.

`../boats/pb-raiders.png` (112×40) is the raiders' longtail boat that comes alongside the Sangker
bridge, drawn pixel by pixel by `concepts/stages/phnom-banan/scripts/pb_raider_boat.py`.
