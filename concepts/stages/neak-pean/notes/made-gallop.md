# The Gallop: Balaha, the rafts, the people, and the scenes at both ends

## How it works

- The raft creeps over the lake (`GALLOP_BEATS.to`, px past the near bank) and holds for each fight while
  `run.rush` moves the scenery: layers with `loop`, water strips (`flood.slide`), and whatever stands in the
  water, placed by the way gone (`raft.x - run.way`).
- Balaha's modes: away, far, near, coming, rearing, waiting, pulling, ashore, landed, standing, kneeling,
  rising, going, farewell, gone. He is not in `game.fighters`, so nothing can strike him or be blocked by him.
- Order: wave 1; elders' basket, sandbar and egrets; wave 2; lotus field at half pace with the gold shape and
  the boy's basket; wave 3 with the pair's basket; the landing.
- About 2550 ticks (42 s) from start to landing when each raider lives 200 ticks.

## Files

- Data: `data/gallop-run.js` (pace, beats, stranded, Balaha), `gallop-passers.js` (what goes by),
  `gallop-boats.js`, `gallop-sprites.js`, `missions/specs/25-neak-pean-gallop.js`, `audio/live/balaha-sounds.js`.
- Sim: `sim/gallop/`. Drawing: `render/scene/gallop/`, `render/scene/layer-loops.js`.
- Hooks in shared files: `changed-shared-files.md`, "The Gallop".
- Added in round 5: `data/gallop-fronts.js`, `render/scene/gallop/{fronts,raiders-wash}.js`,
  `scripts/np_gallop_{sky,passing,bank}.py`, tests `fronts`, `raiders-wash`.
- Scripts, from `scripts/` with `~/flux3-env/bin/python`: see "Painted anew" for which picture each one cuts.
- Tests: `unit/data/gallop`, `unit/sim/gallop/*`, `unit/render/scene/gallop/*`, `unit/render/scene/layer-loops`,
  `integration/sim/neak-pean-gallop`; support `test/support/gallop-game.js`.

## Painted anew, 26 December: what is painted, and from which picture

Nothing here is drawn by a script: each one cuts a painting on the painter's own pixels, cleans it, puts a little air on what stands
far off and packs it. Paintings are in `chatgpt/rework/` unless said; `np-*` are in `~/ComfyUI-Shared/output/neak-pean`.

| In the game                                                         | Painting                                                       | Script (`np_...`)         |
| ------------------------------------------------------------------- | -------------------------------------------------------------- | ------------------------- |
| the heroes' raft (`boats/np-raft`)                                  | `g-raft`                                                       | `gallop_raft`             |
| raiders' two rafts: whole, breaking, wreck                          | `g-rafts`                                                      | `gallop_rafts`            |
| buffalo pulling and turning about                                   | `g-buffalo-swim`, `g-buffalo`                                  | `gallop_buffalo`          |
| the rope he pulls by, and the loop round his neck                   | `ride/np-rope` (the cradle's, of `o-hoist`)                    | `gallop_tow`              |
| the drowned tree with two raiders (`np-limb`)                       | `g-dead`                                                       | `gallop_limb`             |
| the climbing diver (`np-climb`)                                     | `g-climb`                                                      | `gallop_climb`            |
| his stump, the lift net; the fishers' long stage                    | `g-stump`; `chatgpt/stages`                                    | `gallop_perches`          |
| elder, man with the hat, boy, youth with the pole, woman, 7 poses   | `g-elder`, `g-hat-man`, `g-boy-small`, `g-pole-boy`, `g-rower` | `gallop_people`           |
| garland flowers, basket                                             | `g-flowers`                                                    | `gallop_flowers`          |
| the pair's canoe, and empty; broken bamboo walk                     | `g-canoe`; `chatgpt/boardwalk`                                 | `gallop_canoe`            |
| lotus in four poses, lily pads                                      | `chatgpt/lotus-sway`; `np-water-plants`                        | `gallop_lotus`            |
| great tree and three sugar palms that hide the island (`np-covers`) | `chatgpt/great-tree`, `chatgpt/palms`, on their own pixels     | `gallop_covers`           |
| great spray; bow wave, fan; foam astern; hoof spray                 | `g-sheet-b`; `g-bow-b`; `g-wake`; `w-spouts`                   | `water_raft`              |
| the diver's splash (the raiders' rafts wear our own bow wave)       | `w-ball`                                                       | `water_wash`              |
| the lake, its lanes, `fx/gallop-flood-back-*`                       | `np-water-plane-b`                                             | `gallop_lake`, `_brush`   |
| drowned wood in three depths                                        | `chatgpt/dead-trees`                                           | `gallop_wood`, `_setting` |
| flat bar; tree islands, ruins                                       | `sandbar-flat`; `np-cause-mid`                                 | `gallop_small`, `_wood`   |
| the clouds and the far shore                                        | `np-sky-baray`                                                 | `gallop_sky`              |
| cattails and drowned branch, near and far; front post               | `g-front`                                                      | `gallop_passing`, `_wood` |
| pale trees, heap of old blocks                                      | `chatgpt/dead-trees`; `c-banks`                                | `gallop_passing`          |
| the old fig over the broken gate, with the bank it stands on        | `g-landing`                                                    | `gallop_gate`             |
| the turf bank before the raft                                       | `edge-turf`, `e-beds`, `c-banks`                               | `gallop_bank`             |
| the gold one, four strokes                                          | `m-swim`                                                       | `gallop_swimmers`         |
| the lantern under the thatch                                        | `edge-props`                                                   | `gallop_small`            |
| the five running layers and the isles                               | all of the above, composed                                     | `layers_water_gallop`     |

- Two sheet px to a world px: rafts, people, animals, trees near the raft, canoe, walk. One to one: running layers, weir, covers.
- The people hold whole painted poses only, each for 8 to 40 ticks and no two of them in step (`ACTS` in `data/gallop-people.js`).
- How the scenes follow: the drowned tree passes wholly behind the raft with no straight edge; the near horse comes about 70 ticks after
  the far one has left; every landmark is alone on the screen; behind the fights the near layer has no reeds and no standing lotus.
- The island grows on the spot: its two larger sizes have the tower on one column, and change while a crown stands over it
  (`ISLE.behind`).
- The tree's twigs strike where they are drawn, and spare who stands behind the jars at the stern.

All orders of this zone are in the game (`round5/cut-gallop.md`).

Before and after of the whole ride: `painted-gallop.jpg`.

## How to change it

- Longer or shorter: `ticks` of a beat, or `to`. A wave's `at` follows its beat by itself.
- What goes by: `FIELDS`, names from the zone's dressing. Something seen once: like `SANDBAR`, a beat and `ahead`.
- Another animal before a boat: `puller: { sprite, lead }` on its kind. `fallsBack`, `raceSpeed` and `bowOver`
  say how a raiders' boat comes and goes.
- A layer that runs by: `loop: [from, to]`, two columns of its picture that join.

## What the judge's pass changed

- Balaha's lane is kept clear (`data/gallop-fight.js` `LANE`, `sim/gallop/lane.js`): the log raft comes from
  astern on a farther row, waves one is from behind, divers climb the hull (`climbers.js`), a drowned limb sweeps
  the thatch in wave 3 (`branch.js`). Buffalo are slipped early and swim off behind both rafts.
- Arrival and farewell play step lists (`data/gallop-balaha.js`); the zone title waits until he has reared.
- The island comes in three sizes, changed while a great tree passes (`sim/gallop/isle.js`); each beat has its
  own landmark; the friends are paler and higher; the gold one comes from astern in the lotus field.
- Crates stand clear of both banks (`missions/layout.js` `crateSpot`).
- Scripts added: `np_gallop_poses.py`, `np_gallop_extra.py` (also reads `chatgpt/{dead-trees,horse-kneel,
horse-rear,sandbar-flat}.png`). Tests added: `integration/sim/neak-pean-gallop-fight`, `unit/sim/gallop/fight`.

## What the second judge's pass changed

- The lake runs in lanes, each piece at the speed of its depth (`render/scene/gallop/lake-lanes.js`,
  `data/gallop-scenery.js`, `gallop-passers.js`): nothing goes by level with the raft, far things never cross near
  ones, and the far horse stands among the layers (`layer-depth.js`). Behind the heroes' deck it is kept calm.
- The sun's road lies on the water, the banks and passers have reflections, and Balaha and his garland are broken up
  in the lake row by row (`reflection.js`, `drawHorseMirror`, `drawGarlandMirror`).
- Each stretch has its own light: silver in the drowned forest, gold over the lotus, less by the island
  (`data/gallop-light.js`, `light.js`).
- The raft answers weight: it dips under whoever comes aboard and under the thatch's load (`weight.js`), the thatch
  sheds straw (`thatch.js`), its bow rolls a wave to each stride and its jars leave foam that opens in two arms.
- Boarding (`boarders.js`, `perched.js`, `climbers.js`): raiders ride in their own poses, no two at one stroke,
  crouch, vault, and land on bent knees; two wait in a dead tree and drop on the thatch; a limb rooted in the lake
  rakes the deck (`limb.js`), with the call to get under it first.
- The three waves differ: one raft from astern; a raft and the diver up the hull; the tree, the limb and both rafts.
- A buffalo is slipped, turns about in three frames and swims off astern (`loose-animals.js`), one at a time on screen.
- What lies in the lake stays in it as the raft goes on: wrecks, bodies, splashes, a dropped oar (`astern.js`).
- The stranded are five people with acts of their own: calling, the basket held up, thrown, thanks; they turn after
  the raft (`people.js`, `actOf`).
- The Landing is cut at the gate tree, no cross-fade. The horse goes off over the lake with rings and spray, springs
  from the road and looks back far out.
- Words have a rim, and score words keep clear of each other over the raft (`words.js`, `word-rim.js`).
- An oar or a board let go in the air comes down on what is under it, floats if that is water, and goes into the lake
  if the raft it lay on sinks (`sim/fx/loose-gear.js`).
- Tests added: `unit/sim/gallop/{loose-animals,limb,boarders,weight,astern,words,gait}`,
  `unit/render/scene/gallop/{reflection,lake-lanes,light,thatch,people}`, `unit/render/scene/layer-depth`,
  `unit/sim/fx/loose-gear`.

## What round 5 changed (take away, calm, join)

Before and after: `round5/after-gallop.jpg`. `calm.py`, before and now: behind the fight 0.81 with 50 % near white, now 0.68 with none; the road
0.64 with 21 % hard steps, now 0.52 with 11 to 14 %; the foot 0.52, now 0.35 to 0.39 (the front water is the water artist's).

- Sky and lake: one soft tone, peach by the horizon, grey-blue above, jade below; the clouds are the painting's with less light. The white
  dashes are a third of what they were and gather in the sun's road; the streaks beside the raft are seven.
- The running layers hold a fifth of what they held: two islets, two pairs of trees, one wooded islet, one hut, one gate, three near trees,
  some pads. Out: the winding bar with its fence, the weir, the mangrove islets, the poles, the front layer.
- `FIELDS` are open water with one thing in it; each beat has one great thing: the nest tree, the rain tree, the boy in the lotus, the
  palms, the leaning tree, the landing.
- Front plants: one post or clump at a time (`gallop-fronts.js`), set by the way gone, so it comes in and goes out past the screen's edges.
- The landing: see "The landing, painted new". The start: a turf bank over earth and stones; the zone's tiles are `np-dyke`, which hang no fringe.
- The raiders' rafts have our own painted bow wave and stern foam, solid (`raiders-wash.js`). The log raft lies sixteen rows farther off,
  paler, cut off at its own waterline with its image under it.
- The two in the leaning tree: one by the fork, the other up on the trunk, both feet on the wood, more than a body apart.
- The quiet beat: 260 ticks at 1.2 px a tick. The gold one is met ahead of the horse, keeps before the bow for about 100 ticks in four painted
  strokes and her own soft light, then falls back under the raft.
- The lantern is the small old one of `edge-props`, with no disc of light. The buffalo's waterline is broken foam, and he rises and sinks with
  each stroke. The far horse's rings are faint and unevenly apart. The sandbar is duller sand.

## The landing, painted new (26 December, `round5/landing.jpg`)

The owner sent the old tree back twice: its crown went out of the screen, its foot was two paintings. `g-landing` has tree, gate, roots and
bank in one, and it is one picture in the game, `dress/gl-gate-tree` (300 x 184, 33 colours).

- Size: five of the painting's px to one of the game's, not four. The painting has no grid of its own; at four the crown would stand 19 rows
  over the screen. At five there is sky over all of it, the door is 37 x 66, the trunk 39 px, the bank 21 rows from its walk to its last root.
- Place: `GATE_TREE` 1578, `sink: 21`. The kerb is the walk, its left end lies at the raft's bow, its right end meets the Causeway's paving.
  The border of the two zones goes through the tree at 1686, and a zone lays only its own road, so BOTH zones' dressing name the picture, on the
  same column of the road (`neak-pean-landing.test.js` holds them together). Move one, move both; `past` in `gallop-light.js` follows too.
- The scenes meet behind the trunk (`cutAt`), and over the crown the two skies melt into each other over 64 px (`cutBlend`).
- The painted bed of the Causeway came in all at once in the middle of the picture, with blocks before the kerb. It now begins at the zone's
  wall; before the bank lies the drowned wall alone. Its sunk blocks and its shoal moved to -112 and -120..-20.
- Tone: `TONES` in the cutter, bark, stone and leaf each to its own; the darkest is a warm grey-green, never black.
- Life: two egrets sit on real boughs (the dead one left, the great limb right) and leave as a hero comes near; the one on the ground is
  gone. Four leaves in the crown's own tones (`fx/air-leaf-fig-*`), dust in the gate, and on its wall a patch of day the crown's shadow goes over
  (`gl-gate-day-0..3`, made from the hand-mended wall, so run the cutter again after a repair there). No sway: the morning is still.
- By hand in Pixelize, 863 px: the lotus petal by petal, the kerb's top line broken by wear and joints, a hole under the kerb closed with the
  painter's own stones, bark tones out of the leaves' rims, crumbs and pinholes.
- The camera (`sim/gallop/view.js`): over the last 190 px of the way it goes on to the bank and rests 60 px past the raft's stern, or 24 px behind
  the hindmost hero, so gate and trunk stand whole in the picture as Balaha leaps ashore; it never turns back (`view.test.js`).
- Under water: the ride's painted bed fades out over its last 64 px (`fades`), and loose sunk blocks lie before the drowned wall's end by the bow.
- By hand in Pixelize, second look: the shoal's three minnows have a forked tail and no dark frame (all zones), the bowls of the offering are
  matte clay without black lines (`touch/`).
- Gone, to `unused/landing/`: `gl-kerb`, its repairs, `np_gallop_kerb.py`, the old tree and its script.

## Weak

- The light of a stretch is a veil over the layers, not layers painted for it.
- The four grown stranded have two painted poses each, the youth one, till their orders are painted.
- The landing: with a hero at the raft's very stern the crown's right end and its egret lie past the screen's edge; raft and tree together are wider
  than the screen. The Causeway's lake is lighter and bluer than the ride's, seen either side of the trunk.
- The front post and cattails are one px to one, coarser than the raft.
- The thatch's reflection would fall under the screen's edge, so the raft itself has none but its jars.
- A limb may still come by after the last raider of wave three is down.
- His sounds (gong, hooves, whinny, bells) are synthesised and were not heard by ear.
- Ride time was measured with raiders who fall after a set time, and heroes who keep their health.
