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

The tool also builds `../boats/speedboat-wreck.png` from `../boats/speedboat.png` itself: the
raiders' engine boat with its planks burnt in patches, two ragged holes knocked in its side, its
flag's fly end torn away and the deck fire's flame on its engine, in the same frame, drawn where a
boat lies as it sinks. Two paintings of a wreck came out as other boats.
