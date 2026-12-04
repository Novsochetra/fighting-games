# Mission 13: Tonle Sap (draft)

The Python scripts this plan names (`scripts/*.py`: queueing ComfyUI, cutting, building strips)
stay on the artist's Mac in the main checkout; the repository keeps their batch prompts
(`scripts/*.json`), the cut-outs in `game-size/` and the sheets.

Steel & Dust, the next mission after the Bayon. From Angkor the road goes south to the great lake.
It is the rainy season. A floating village sits on stilts over the water, and river raiders hold it.
The hero fights over boardwalks, rafts and boat decks in a storm at night, and meets the Crocodile
King (Kropeu, ក្រពើ) at the end.

The mission is new for the game in four ways, and each one tests the local Krea-2 workflow
(`krea2_pixel_art` in ComfyUI) where it has not been tested yet:

- water under the road (reflections, waves),
- night with storm light (lightning, lamps),
- rain over the whole screen,
- a beast boss that is long and low (a crocodile), not a standing person.

## Zones

| Zone            | Screens | Ground                                       | New in the game                       |
| --------------- | ------- | -------------------------------------------- | ------------------------------------- |
| Stilt Village   | 2       | boardwalk on stilts, gaps over water         | water under the road, lamp light      |
| Floating Market | 3       | rafts and moored boats, ropes between them   | rafts that bob (platform kind `raft`) |
| Boat Chase      | 4       | no road: Khmer boats that move by themselves | the hero rides and jumps boat to boat |
| Flooded Forest  | 2       | half-sunk trees, roots, a sunken shrine roof | rain gets heavy, lightning flashes    |
| Croc's Pool     | boss    | a wide raft over deep water                  | the boss comes up out of the water    |

## Boat Chase

The road stops at the end of the market, and the hero jumps onto a long Khmer boat. The boat moves
on by itself (the screen scrolls with it). More boats come beside it, and the hero jumps from one to
the next. Falling in the water costs health and puts the hero back on the last boat.

- Engine boats of the raiders come fast from the left and from the right. They come beside the
  hero's boat and raiders jump on board, or a raider on the boat throws or swings from it. A boat
  that takes enough hits sinks.
- A flying machine of the raiders (a gyrocopter) comes over the top and drops bombs. The hero hits
  it when it comes low, or hits the bombs back.
- Engine sound, wake spray and a bomb shadow on the deck warn the player before each attack.

New assets for it:

| Asset         | Size (game)    | Use                                                         |
| ------------- | -------------- | ----------------------------------------------------------- |
| `khmer-boat`  | about 200 wide | the long boat the hero rides (naga head on the prow)        |
| `khmer-ferry` | about 120 wide | a short boat to jump to                                     |
| `speedboat`   | about 140 wide | the raiders' engine boat, faces right, flipped for the left |
| `gyro`        | about 96 wide  | the flying machine, with its pilot                          |
| `water`       | 216 tall strip | the water the boats sit in, tiles sideways                  |
| `fx-water`    | 16–64 px       | wake spray, splashes, bomb, explosion                       |

## Enemies

Old raiders come back (`assassin`, `slinger`, `scavenger`). Three new ones and one boss:

| Id       | Name           | Size    | What it does                                                                                    |
| -------- | -------------- | ------- | ----------------------------------------------------------------------------------------------- |
| `oarman` | River Raider   | 64×64   | swings a long oar, slow, wide reach                                                             |
| `netter` | Net Thrower    | 64×64   | throws a net that holds the hero for a short time                                               |
| `eel`    | Lake Eel       | 64×64   | comes up from a gap in the boardwalk and bites                                                  |
| `kropeu` | Crocodile King | 256×112 | boss: tail sweep, death roll, dives and comes up under the hero; no crown (gold leg bands only) |

## Assets and what each one tests

Sizes follow the other roads (`apps/web/games/steel-and-dust/assets/backdrops/README.md`): the view
is 384×216, every road layer is 216 rows tall. Krea makes a clean painting at 1024px, and
`tools/painting_layers.py` turns it into pixel art at the road's own size, as for Angkor Wat.

| #   | Asset                                                           | Final size              | Test of the workflow                                              | Risk      |
| --- | --------------------------------------------------------------- | ----------------------- | ----------------------------------------------------------------- | --------- |
| 1   | `back.png`: lake, storm sky, far village                        | 384–553 × 216           | wide plate (3:1), night light, a sky that joins end to end        | low       |
| 2   | `horizon.png`: Phnom Krom hill and temple                       | about 384 × 216         | one far shape, cut out of the sky                                 | low       |
| 3   | `near.png`: stilt houses, boats, fish traps, nets, lamps        | 1152 × 216              | a sheet of props on flat magenta, then keyed out                  | medium    |
| 4   | `ground.png`: boardwalk over water, cross-section               | about 128 × 96          | a strip that tiles sideways with no seam                          | medium    |
| 5   | `cliff.png`: stilt posts                                        | 12 wide                 | small, from `ground.png`'s colours                                | low       |
| 6   | Platforms: raft, boat deck, plank                               | 80 wide                 | side view, flat top, on magenta                                   | low       |
| 7   | Props: village gate (end wall) and its broken twin              | like `temple-door*.png` | two images of the same thing, one broken                          | high      |
| 8   | Enemy concepts: 3 raiders                                       | 64×64                   | side view, facing right, full body, same style as the old raiders | medium    |
| 9   | Enemy animation strips (idle 4, walk 8, attack 9, hurt 4, ko 9) | 128×80 frames           | the same character in many poses                                  | very high |
| 10  | Boss concept and kit rows                                       | 256×112 frames          | a long animal, side view, poses that stay the same animal         | very high |
| 11  | FX: rain, splash, lightning, net                                | 16–64 px                | tiny sprites that stay readable                                   | high      |
| 12  | Loot: fish ration, oar weapon                                   | about 24 px             | tiny icons                                                        | high      |
| 13  | Mission card and summary art                                    | like the others         | a picture to look at, not a game layer                            | low       |

## Test order

One image takes about 6 minutes on this Mac. Run the tests from low risk to high risk, one image
each, and stop to look after each group:

1. Backdrops (1, 2, 13): the easy part, already shown to work with the Khmer temple test.
2. Magenta sheets and tiling (3, 4, 6, 7): can Krea paint a flat magenta ground, and a strip whose
   ends meet?
3. Characters (8, 10 concept only): a clean side view of one character at a time.
4. Animation (9, 10 rows): the same character in a new pose, from text only. This workflow has no
   image input, so this is the most likely to fail. If it fails, the offline choices are: add an
   image-to-image or edit model to ComfyUI (a new download), or draw the frames by hand from the
   concept with the pixel tools.
5. Tiny art (11, 12): may be faster to draw by hand.

## Test results (2026-11-30)

The raw Krea paintings are in `krea/`, the cut-out, game-size copies in `game-size/` (made with
`tools/painting_layers.py`: `plate` for the backdrop, card and water, `key` for magenta sheets,
`tile` for the ground). `mock-boat-chase.png` puts them together in one 384×216 screen, and
`sheet-all.png` shows every sprite.

| Asset                     | Result | Note                                                                                     |
| ------------------------- | ------ | ---------------------------------------------------------------------------------------- |
| Backdrop (`back2`)        | pass   | the first try had rain and lightning painted in; ask for none                            |
| Mission card              | pass   |                                                                                          |
| Props (3 sheets)          | pass   | the market's longtail boat came out odd; nets keep pink in their holes                   |
| Ground (`ground2`)        | pass   | the first try was too far away; ask for a close-up                                       |
| Water strip               | pass   | plain; waves repeat evenly, so it tiles                                                  |
| Platforms                 | pass   | two of the four came twice                                                               |
| Gate                      | weak   | nets again; an edit at denoise 0.5 changed nothing                                       |
| Broken gate (edit, 0.7)   | pass   | same shape kept, nets gone, doors cracked, not torn off                                  |
| River Raider, Net Thrower | pass   | the first net thrower was blocky; "detailed like a modern 16-bit fighting game" fixed it |
| Eel                       | pass   | drew six eels in one image                                                               |
| Crocodile King            | pass   | the first try was dark with a floating crown                                             |
| Khmer boat, ferry         | pass   |                                                                                          |
| Engine boat, gyrocopter   | pass   | the gyrocopter is too big at this scale; shrink it to about 80 wide                      |
| Water FX, bomb, explosion | pass   | the wake trail has a piece of boat on it to cut off                                      |
| Icons                     | pass   |                                                                                          |
| Walk cycle (4 frames)     | fail   | the same raider in every frame, but the legs do not move                                 |
| Pose sheet (4 frames)     | pass   | stand, wind-up, strike, fall: same raider, real poses                                    |

What it means for animation: Krea draws key poses of one character in one image, but not the small
steps between them (a walk loop, 8 frames). Key poses can carry `attack`, `hurt` and `ko`; `walk`
and `idle` loops still need another tool or hand work.

Every sprite still has thousands of colours after `key`. It needs the boss-sheet palette fold
(`assets/sprites/enemies/README.md`) before it goes in the game.

## Second round (2026-12-01): match the hero, more assets

Every sprite is checked beside the Moss Shade (`assets/sprites/hero/hero_idle.png`, 60 px tall, a
black 1 px outline, dark colours). What the old sprites share and the Krea ones did not:

- a near-black outline (`#040000`) on almost every edge pixel,
- raiders 53–61 px tall (Krea's came out 66–68),
- night colours: the raiders looked lit by day.

`mock-hero.png` puts the hero on the Khmer boat with every sprite run through one filter
(`match.py` in the session scratchpad, to move into `tools/painting_layers.py` as a command): cut to
the paint, scale to 60 px for a raider, a cool night tint (×0.74 red, ×0.80 green, ×0.96 blue, a small
blue lift), 32 colours, and a 1 px `#040000` outline round the outside.

Krea paints the pink behind a sheet a little off magenta (for example `#CE2087`); `key` misses it, so
those pixels are set to `#FF00FF` first.

| Asset                               | Result | Note                                                                    |
| ----------------------------------- | ------ | ----------------------------------------------------------------------- |
| Night water (`water3`)              | pass   | navy and teal with silver crests, replaces the green water              |
| Front water (`water-front`)         | pass   | a thin wave band drawn in front of the boats                            |
| Wake FX (`wake-fx`)                 | pass   | bow splash, foam trail, ripple, tall splash, spray                      |
| Gyrocopter (`gyro2`)                | pass   | dark rusty, masked pilot, bomb bag; 75 wide                             |
| Gate (`gate2`)                      | pass   | solid doors, no nets, two lamps                                         |
| Net Thrower poses (`netter-poses2`) | pass   | same man as `netter2`: ready, swing, throw (net opens), fall            |
| Eel poses                           | pass   | peek, rise, curl, lunge; no clear bite or hurt                          |
| Boss poses (`boss-poses2`)          | pass   | same crocodile on four legs: snap, tail up; crown painted out           |
| Wrecked engine boat                 | pass   | edit of `speedboat` at 0.7: broken hull, smoke, fire                    |
| Storm FX (`fx-storm`)               | pass   | lightning, rain streaks, lamp, smoke puff, bomb; the net is a hand net  |
| Thrown net (`fx-net`)               | fail   | twice a hand net on a stick; cut the net from the throw pose            |
| Rain (`rain.png`)                   | code   | a 128×128 tile of see-through streaks, drawn by a script                |
| Middle layer (village)              | pass   | stilt houses, ladders, boats, lamps                                     |
| Front layer                         | pass   | dark reeds, poles, water plants                                         |
| Obstacles, docks                    | weak   | painted almost black; made again with lamp-lit brown wood               |
| `obstacles2`, `docks2`              | pass   | log, stake fence, beam with lamp, barge; pier end, jetty                |
| Lightning sky (`back-flash`)        | pass   | edit of `back2` at 0.6: same layout, horizon a little lower             |
| Village house fronts                | pass   |                                                                         |
| Market stalls, raft ground          | pass   |                                                                         |
| Forest back, trunks, branches       | pass   |                                                                         |
| Forest platforms                    | weak   | very dark; made again                                                   |
| `forest-platforms2`                 | pass   | bark, moss, stone shrine roof; the moonlit tops look a little like snow |
| Boss pool (`pool-back`)             | pass   | ruins, naga statues, moon, round pool                                   |
| Boss raft (`pool-raft`)             | weak   | pink wood from the magenta, holes after the key; made again             |
| `pool-raft2`                        | weak   | brown and clean, but its planks stand up like a fence wall              |

`mock-hero.png` is the boat chase put together at 384×216: the back plate, the middle village layer
at about half size, night water, the Khmer boat with the hero and the River Raider, the engine boat
with the Net Thrower, the gyrocopter and a bomb, the front water band, front reeds and rain.
`sheet-new.png` shows every new piece at game size. The scripts that made them are in `scripts/`
(`gen.py` queues a batch of `batch*.json` jobs; `purekey.py`, `match.py`, `mock2.py`).

Still to do: palette fold to the game's sheets, `pieces` to cut each sheet (it also drops the specks
left at the edge of `obstacles2`), and walk and idle loops.

## What counts as a pass

- The style sits beside the old missions after `painting_layers.py` (palette folded to about 48
  colours).
- Side view, facing right, feet on one line, the full body in the frame.
- Magenta ground is one flat colour that keys out clean.
- A tiled strip shows no seam at 1× and at 3×.
- For animation: the same face, clothes and colours in every frame.

## Boss kit (2026-12-01)

Four more Krea images for the Crocodile King's skills (`scripts/batch13.json`), cut with `purekey`
and `key`. None has a crown. `mock-boss.png` shows the boss coming up out of the pool next to the
hero (`scripts/mock-boss.py`); `sheet-boss.png` shows every boss piece at game size.

| Asset                        | Result | Notes                                                                                  |
| ---------------------------- | ------ | -------------------------------------------------------------------------------------- |
| Tail sweep (`boss-poses3` 1) | pass   | body curled with the tail swung round to the front; a brown ground shadow to paint out |
| Death roll (`boss-poses3` 2) | weak   | on its back, belly up; reads as a roll only when it spins in the game                  |
| Hurt (`boss-poses4`)         | fail   | Krea drew it lying calm; use a white hit flash on the stand pose                       |
| Lie low (`boss-poses4`)      | pass   | three low poses, jaws shut: swim, dive, and defeated                                   |
| Rise (`boss-rise`)           | pass   | bursts up out of the water, jaws up; the tail goes under the waterline                 |
| Boss FX (`fx-boss`)          | pass   | bubbles, under-water shadow, tail swoosh, death-roll spray ring, bite flash            |

Skill to art: tail sweep = `boss-poses3` 1 + swoosh; death roll = `boss-poses3` 2 spun + ring;
dive and come up = lie low, shadow and bubbles under the hero, then `boss-rise` + two tall splashes;
bite = `boss-poses2` 1 + bite flash.

## Third round (2026-12-01): obstacles and effects from the play-test

Fable 5.2 played the mission in the game and listed obstacles in the style of Metal Slug's boat
stages. Seven more Krea images (`scripts/batch14.json`), cut with `purekey` and `key`; every piece
at game size is in `sheet-round3.png`, and `mock-obstacles.png` (`scripts/mock-obstacles.py`) puts
them on the boat chase with the game's own lake, boats and hero.

| Asset                           | Result | Notes                                                                                                                        |
| ------------------------------- | ------ | ---------------------------------------------------------------------------------------------------------------------------- |
| Breakables (`breakables`)       | weak   | jar, mango crate, fish basket, barrel pass; only the basket and barrel break, jar and crate drew whole twice: use the shards |
| Falling planks (`planks-break`) | pass   | whole, cracked and sagging, snapped: the three states, 64 wide                                                               |
| Stake fence (`fence-break`)     | pass   | whole, half broken, stumps                                                                                                   |
| Bomb blast (`fx-blast`)         | pass   | five frames: flash, fireball, burst with sparks, smoke, puff                                                                 |
| Fire (`fx-fire`)                | pass   | four flicker frames, 26 wide; the frames differ only a little                                                                |
| Sinking boat (`sink-poses`)     | weak   | one frame, not three: a burning wreck tilted bow up; sink it in code by lowering it under the swell                          |
| Water FX (`splash-fx`)          | pass   | three rain rings, deck splash, bow spray, wake foam; the lamp glow is soft, so draw it in code                               |

Still unused from earlier rounds and wanted by the play-test: `market-mid`, `market-ground` and
`props-market` for the Floating Market, `mid-layer` (the far lit village) for the open lake,
`pool-back` for Croc's Pool, `front-layer` reeds in front, `docks2` for a pier at each end of the
lake, `obstacles2` (log, beam, barge), `gyro2`, `eel-poses`, `back-flash`.

## RunPod (2026-12-01)

The user's RunPod pod runs the same `krea2_pixel_art` setup on an A40: about 13 s an image against
about 6 min on the Mac. `scripts/gen.py` takes `COMFY_URL=https://<pod>-8188.proxy.runpod.net`
(the pod has no prompt-helper node, so the script drops it; its proxy turns away Python's own user
agent), and `scripts/fetch.py <batch>` downloads the paintings into `~/ComfyUI-Shared/output/`.
The pod's ComfyUI can stop answering ("Waiting for service to respond", 502); restart it in RunPod.

| Asset                                | Result | Notes                                                         |
| ------------------------------------ | ------ | ------------------------------------------------------------- |
| Jar and crate smashed (`pod-shards`) | pass   | jar whole, cracked, broken; crate broken with mangoes rolling |
| Gyrocopter (`pod-gyro`)              | pass   | three rotor frames of one machine; faces right, so flip it    |
| Hanging props (`pod-lanterns`)       | pass   | lantern string, net, dried fish, fish trap, rope float        |
| Rocking raft (`pod-raft`)            | fail   | drawn from above                                              |
| Rocking raft (`pod-raft2/3`)         | weak   | edge-on strips that barely tilt; tilt it in code instead      |
| Sinking boat (`pod-sink2`)           | fail   | the boat never sinks; sink it in code under the swell         |

## Fourth round (2026-12-01): one scene per zone, on RunPod

Fable 5.2 wrote 35 prompts for a richer stage (`scripts/batch17.json`, the art direction and the
cut for each in `prompts-round4.md`); all 35 were made on the pod in about 8 minutes.
`scripts/cut_round4.py` cuts them into `game-size/r4/` and folds each to a small palette that keeps
the warm lamp, lantern and fire colours apart (a plain median cut greyed them out). Review sheets
are in `sheets-round4/`, and `mock-round4.png` (`scripts/mock_round4.py`) shows the Stilt Village,
the Floating Market, the open lake and Croc's Pool with the game's own hero, boats and lake.

| Asset                                        | Result | Notes                                                                             |
| -------------------------------------------- | ------ | --------------------------------------------------------------------------------- |
| Lake skies (`lake-back`, `-b`)               | pass   | horizon, moon, far lamps, Phnom Krom; `-b` has a rose dusk band                   |
| Way in (`wayin-bayon`, `-b`)                 | pass   | face gate, naga, steps down to a jetty with a lamp                                |
| Village houses (`village-houses`, `-b`)      | pass   | five different lit stilt houses; the two seeds are nearly the same                |
| Village set pieces, front, life              | pass   | pagoda, watchtower, longhouse; lantern post, naga prow, reeds; people and animals |
| Market stalls (`market-stalls`, `-b`)        | pass   | fruit, noodle, shop, fish stalls; the two seeds are nearly the same               |
| Market boats, gateway, hanging               | pass   | the nets show the sky through the mesh, as they should                            |
| Far village strip (`lake-far-village`)       | weak   | its pale sky came back opaque; cut the sky off or skip it                         |
| Lake props, front, piers                     | pass   | hut, fence, pole, egret tree, fisherman, wreck; dark front posts; both piers      |
| Far forest (`forest-far`)                    | fail   | daylight colours and a speckled edge                                              |
| Forest shrine                                | pass   | strangler fig over a lit shrine                                                   |
| Pool rafts (`pool-raft`, `-b`)               | pass   | truly edge-on; deck on row 88 at full size                                        |
| Pool props and front                         | pass   | the lotus front sits higher than asked, so draw it lower                          |
| Lamp posts, lantern swing, flag, egret, fish | pass   | three to four frames each                                                         |
| Glow, mist, bolts (on black)                 | pass   | additive light: halo, ring, deck pool, cone, streaks; soft mist; four bolts       |

## In the game: one scene per zone (2026-12-01)

Each zone of the Tonle Sap now draws its own scene (`src/data/backdrops/tonle-sap-scenes.js`,
`src/render/scene/zone-scenes.js`): a near layer behind the fight and a front layer before it, laid
across its zone only, lined up so two zones' scenes meet at the road between them. The lamps in
them glow with an additive halo that flickers (`scene-lights.js`); their spots are found by
`scripts/export_scenes.py`, which also builds the strips from the round 4 cut-outs and writes the
new lake sky as `back.png`. `in-game-zones.png` shows all four zones in the running game.

## In the game: piers, the raft and the obstacles (2026-12-01)

`tools/tonle_sap_sprites.py` cuts every play-plane piece from `game-size/` into
`assets/sprites/lake/` (its README lists them): scaled with hard edges, night-tinted with the lamps
and fire kept warm, folded to a palette of its own, the gyrocopter outlined.

- Piers: the market pier's deck ends on the lake's near bank where the hero boards, its mooring
  post in the water; the forest pier stands where the lake ends, cut free of the fig the painting
  was sliced on. Their lanterns, torch and shrine glow with the zone scenes' halo.
- Croc's Pool is fought on the log raft (`r4-pool-raft` at 0.9), its cold lantern glass turned warm.
- Stilt Village: the planks over the gap shake and give way 40 ticks after anyone stands on them;
  whoever is on them drops into the water. Jars, mango crates, fish baskets and barrels on the
  boardwalk of the village and the market smash for coins, apples and a gem (a barrel takes two
  blows).
- Floating Market: a stake fence at the deck's end before the second gap holds everyone on their
  side until three blows break it.
- Boat Chase: logs drift down on the convoy at deck height (jump them; raiders in the way are
  swept overboard), and a gyrocopter makes bombing runs from alternate sides: a red mark on the
  deck grows under each bomb, the blast throws the hero down, sends raiders overboard and leaves
  the deck burning a moment; a bomb hit back flies up into the gyrocopter and brings it down.
  Boats under way throw spray at the bow and leave foam behind.

## Cut-offs mended (2026-12-01)

The play-test found props sliced down one side where the round 4 paintings ran them off the canvas.
`tools/tonle_sap_scene_fixes.py` mends the strips `scripts/export_scenes.py` wrote (run it once,
after that script), and `tools/tonle_sap_sprites.py` the market pier:

- village-near: the grey stilt house cut in half is the whole one from `r4-village-houses-b`,
  mirrored, in the strip's own colours, behind its neighbours
- market-near: the fruit stall, both fish-rack boats and the shop are completed from their whole
  half, mirrored round the pole or middle; the strip is 653 wide to hold the last rack
- market-front: a dark hem down both ends of the awning, cut through its stripes
- village-front: a scrap of a post left by the gap is gone
- pool-front: its right-hand root is the left one mirrored, so two copies meet in one root
- the market pier's hut is completed the same way and its beams end at a post; the forest pier was
  cut free of its fig before

The lamps the mirrored stalls and the new house carry glow like the rest
(`src/data/backdrops/tonle-sap-scenes.js`), and `test/regression/bugs/sliced-scene-art.test.js`
fails on every one of the old cuts.

## Fable 5.2 review (2026-12-01)

Fable played and read the whole mission at high effort. Fixed from it:

- the pool front's roots rolled so its copies meet in open water, out of the boss arena; the fig's
  canopy over the pool cut flat along one row now ends raggedly; specks left by the cut cleared in
  the market, pool and lake strips; the second village watchtower (the same one on the same screen)
  taken out; the market gateway's lit floor, which read as a plank across the gap, darkened
- the front layers out of the fight: the village's post, lantern and prow sit 46 rows lower in the
  water, the pool's lilies 16 lower, and the lake's drifting mooring post is gone (its reeds stay,
  low); every zone's back layers are drawn farthest first, so the lake's hut no longer stands in the
  market's last stall
- the decks on the road's line (the road's boards start one row over the feet): both piers, the
  raft and the planks were 2 rows high; the raft moved left so the end gate no longer hides its
  lantern; the market pier's paper lanterns lit (their cores were grey)
- the gyrocopter faced its tail forward and its body boiled between rotor frames: it now faces its
  way with one body under three rotors; the bomb is iron grey with a pale rim and a spark on its
  fuse; the bow spray curls ahead of the stem, stronger
- lightning now flashes the houses, decks and fighters with the clouds; heavier rain
- the raid stops once the convoy is moored at the far bank (logs had slid across the forest pier)
- tuning: the log narrower and faster (jumpable from standing), a smaller sweep bonus; the planks
  set off by the hero only (raiders dropped them first) and shake 50 ticks; the fence moved back so
  even its stumps stand on the boards; the blast holds its smoke; breakables out from under the
  platforms; a bomb hit back leads the gyrocopter by its real speed

Left for later (Fable's bigger list): a stronger sense of chase (faster convoy, crests, more lake
props), rim light so fighters read on dark decks, raiders that jump logs, more gyrocopter (low
passes, a damaged state, four bombs later on), deck fire that matters, raider boats that sink, a
market that floats and bobs, water and rocking in Croc's Pool, the night gates, life (people,
egrets, fish), and the Crocodile King himself. The art for these is round 5:
`prompts-round5.md` and `scripts/batch18.json`.

## Fable's bigger list, first part (2026-12-02)

- the convoy sails faster (0.65 a tick against 0.5), for more of a chase
- raiders on their feet hop a drifting log they see coming; only one the hero has stunned is
  swept overboard
- the gyrocopter comes in low on every second pass, in reach of a jumping blow: one blow sets it
  smoking, the second brings it down; from its third pass it carries four bombs
- a bomb's fire on a deck burns: a raider in it catches alight, the hero is singed and pushed out
- the raiders' engine boats sink: three blows on the hull, or a bomb, and the boat burns (the
  unused `speedboat-wreck` painting, cut by `tools/tonle_sap_sprites.py`), throws whoever is aboard
  into the lake and settles under the swell
- a faint lamp glow behind every fighter on the Tonle Sap keeps them readable on the dark decks
- life on the open lake from the round 4 sheets: a flock of egrets crosses the sky now and then
  and fish leap between the hulls, timed from the tick count

## Round 5 art in the game (2026-12-02)

- the pool closes with a night village gate (`lakeGate`, from `r5-lake-gate`), its broken twin
  the way out; the next mission still opens through the Bayon's broken temple gate
- the lake's near swell is the new `r5-lake-chop`, cut seamless and see-through, and the pool
  has its own still water (`pool-water`) in front of the raft, under the low root arch
- a bomb that misses every deck throws up a spout (`water-blast`, six frames) as well as its
  rings; one on a deck ends in two frames of smoke drifting off (`r5-blast-smoke`)
- a falling bomb lays a warning ring on the deck (`bomb-ring`, light on black, added on and
  squashed flat), wide and faint high up, small and bright as it lands
- the forest pier's painted torch burns (`torch`, four frames), and a deck fire turns now and
  then so its flames lick
- left out: `r5-gyro-hit-match` came out a different machine (another pilot and paint) from
  `gyro.png`, so the damaged gyrocopter is still shown by its smoke
- the Crocodile King still waits on animation: Krea's dive, rise, roll and swim are usable, but
  there is no idle loop, the crawl barely moves and the bite shows only his front half; the Naga
  stands in

## Fable 5.2 review of the whole stage (2026-12-02)

Fixed:

- forest fern clumps were drawn along the bottom of every Tonle Sap screen (the theme named no
  foreground of its own): the theme now names `none`
- the broken lake gate's doors hang open: a hero leaving through it runs on through, not over its
  roof (the last road never leaves, but a road after it will)
- the pool's water started on a straight cut through the boardwalk: it is one strip over the
  pool's whole scene, clear at first and fading in short of the raft
- the swell ended on a straight cut at both piers: it runs 16 px on under each, thinning out
- a boat's wake veiled the hull behind it: wakes are drawn under the boats, the bow spray still
  over them; the drifting log rides lower, the swell over its lower rows
- the way in is the Bayon's broken gate tinted to the lake's night (`templeGateNightBroken`)
- taken out of the strips: the pool's right skull pole, which rose out of the gate's roof, and a
  lantern alone in the village's sky; the raft moved left so its lantern clears the gate's
- lights only on lamps: the village front post's three halos are one on its lantern, and the
  market pier's bell no longer glows
- the falling planks' wood weathers to the boardwalk's grey above a warm lip
- the water spout's rings were cut at the frame's bottom; the egret's frames lost the neighbours'
  stray pixels and the gate its loose lantern tassels

Left, needing new art: the fig's crown over the pool (a thin band of leaves), the boardwalk tile's
chevron every 137 px, the sunk raider boat painted as a different boat, the raft side-on against
the boardwalk's perspective.

Then the smaller ones: the village front's lantern, which hung 11 rows under the screen's bottom,
is lifted on its arm; the market's last fish-rack boat, which slid behind the market pier's hut,
is taken out, so the market ends on its shop; and the forest pier's torch burns the game's own
flame, as tall as the still one painted on it, which is taken off.

## Round 6 in the game (2026-12-02)

- the Crocodile King fights in Croc's Pool, the Naga no longer standing in: his sheet is built by
  `tools/croc_king_sheet.py` from seven round 6 poses of one crocodile. He fights like a bull
  (Ironhorn's movement): he bites and slams up close, gapes and rushes the raft with his jaws wide
  and is left dazed at its edge if he misses, swats a hero who jumps him with his tail, and below
  40% death-rolls along the raft three times, each faster, then lies dazed. Below half health his
  rushes come two at a time. The raft's edge is no wall: he skids round there, nothing smashed. A
  boss's body can say how wide it is (`halfWidth`), so his long one stays whole on the screen
- a raider boat that sinks is its own engine boat, burning; the gyrocopter is round 6's, its rotor
  spinning, and scorched once hit; the fig over the pool has its whole crown; the boardwalk is laid
  from its one upright plank and one piling, so it repeats with no fan of planks

## The last Fable 5.2 review (2026-12-02)

Fixed:

- the Crocodile King's sheet is built at the poses' own size, half as fine again as the fighters'
  (`density` 1.5), so his eye, teeth and scale rows survive; his snap is his standing pose thrown
  forward (the snapped-shut painting was a smaller crocodile); thrown or falling he stays whole,
  squashed flat only in the death roll's quick loop; gold dropped on his tail's tip is cleared
- he crawls in from his own pool, ahead of the hero, and finishes his entrance with all of him in
  sight; with his tail at the raft's edge he lies still instead of walking on the spot (`lurker`);
  the dazed stars and the wind-up's warning sit over his head; a slam's shockwaves leave his snout
  and tail, not his belly
- a sunk raider boat is built from the sailing one itself: burnt in patches, holed, its flag torn
  and its engine burning
- the gyrocopter's rotor shortens along its own tilt as it spins; the scorched one is anchored by
  its body, so it no longer jumps when first hit; it flies low enough to clear the wave's box
- the fig's crown loses its stray specks; the boardwalk's planks take four shades and its two
  pilings stand in turn
- the lake's fisherman sails clear of the pool's skull pole; its stilt hut stands lower, so the
  market pier's rail passes in front of its stilts; a wake is drawn on the lake only and thins out
  at its end; the market gateway's gap is open; the pale rims round the village prow and the red
  hut and the awning's sliver are gone; the root arch stays under the deck line; the torch flame
  clears its frame

The hero's longboat ends on its naga's snout and its stern's curl again, and the raiders' engine
boat (and so its wreck) on its bow cap, each run on past the cut its painting left it with
(`tools/boat_ends.py`). The ferry's lamp flames touch its frame's top only with their own tips.

Fable 5.2's check of these fixes found three that moved their problem rather than ending it, now
put right: the lake's near strip drifts at a quarter of the camera's pace, so each of its pieces
stays in sight longer than the open water lasts between the piers, and only one stretch of it
(columns 178-280) never passes behind the market pier, the forest pier's spirit house or the pool's
skull pole: the fisherman keeps it, and the stilt hut and the sail boat are taken out. The Crocodile
King's knocked-out bounce rises on a frame of him on his back, so he no longer flips upright on it,
and his rush starts from just past his bite, so a hero standing off a little is never left alone.
The wake's clip starts past the market pier's end, a stub of the gateway's floor and the red hut's
dark ridge lumps are gone, the root arch clears the raft's rim, and the gyrocopter's rotor tip
clears its frame.

Round 7 (`prompts-round7.md`) painted the Crocodile King's moves themselves, each pose leading a
short prompt: his bite with the pale rim on his back scutes, four strides of
the jaws rush, the tail whip's four beats (up, high, over his back, down), two flinches and three
dazes. `tools/tonle_sap_round7.py` cuts the fourteen kept into `game-size/r7/` at round 6's scale,
and his sheet takes them in place of the standing pose moved.

Fable 5.2's last review, at high effort, found what is now put right:

- the pool's left skull pole slid behind the forest pier's torch and spirit house: it is gone;
- the knocked-out bounce flipped him upright for two ticks: he is on his back from the throw on;
- the jaws rush struck under his chin: its box rises to his open jaws;
- his feet slid in the whip, flinch and daze, which the cell's edge pushed off their front band:
  the cell is wide enough now;
- his tail tip left the screen at the arena's edge: `halfWidth` holds all of him;
- spray washed over the forest pier, and a fish leapt out of a deck;
- only the crest of the village front's naga prow showed: the prow is gone;
- the raft's left lantern stood on the screen's edge: it is moved along the deck;
- a hole in the market hut's window and three specks are cleared.

Left, needing new art: the hind anklet. Round 6's standing and crawling poses and round 7's
`rush-a` and `whip-a` wear it, the other round 7 poses do not, so it comes and goes as he moves
between them. Painting it out leaves a smear: round 8 (`prompts-round8.md`, `scripts/batch21.json`)
paints those five poses again in round 7's design, without it.

## Round 8 art in the game (2026-12-03)

- his standing pose, crawl steps, the rush's first stride and the whip's first beat are painted
  again without the hind anklet (`prompts-round8.md`, Results), so it no longer blinks as he moves;
  every pose is folded to round 6's standing pose's colours
- his front band is found by its saturated gold, which his tan belly passed for before: the whip's
  strike frames now stand on his wrist
- the pool closes with a Khmer gate tower seen from the side (`poolDoor`), its door in a porch
  turned to the hero; he smashes it and goes in at the end of the last road too, and the lake gate
  is gone
- from the second Fable review: no raider boat starts over a pier, a raider's spray lies under the
  convoy's decks, spray fades out near a pier instead of being cut off, and fish leap from the open
  water between hulls
- from the last Fable review: the hero goes into the tower's door whole, up its sill's step and in
  behind its far jamb, where a front-on door's clip had cut him to a scrap; the Crocodile King
  rises out of his pool behind the raft instead of crawling out of the tower's stone; his jaws no
  longer flash gold mid-rush (Krea's salmon mouth lining, which the sheet's colour fold turned gold,
  is shaded with round 8's mouth reds); the tower stands on its own plinth down to the water, so no
  seam of raft and planks shows under its step; it runs on past the stage's end, so the smash's
  shake bares no sky; and a leaping fish keeps its spot when a raiders' boat races in
- from Fable's check of those: the Crocodile King comes up out of the water in front of the deck,
  where he had risen half out of the tower's stone; a spear's lunge no longer pops the hero up the
  sill's step at once; his mouths are lined after the sheet's colour fold, in its own colours, so
  the rest of him keeps the colours he had; a leaping fish keeps its spot as the camera pans; and
  the plinth's left end is outlined
- from Fable's last check: the hero climbs the sill's step over a whole stride after a spear's
  lunge from the door's right too; a fish's leap is placed once, as it starts, beside the convoy's
  lead or rear hull and rides with it, where one measured along the open water could jump mid-leap
  as a gap between hulls opened or closed; and the egrets fly on over the piers and the pool
  instead of blinking out where the lake leaves the screen; a leap stays clear of the piers' posts,
  which overhang the lake's ends, of the raiders' engine boats and of the rear longboat's curled
  stern, and leaps clear of the lead boat's bow wave
- kept as they are: the KO's pop onto his back (frames 1 to 3 are the bounce's, and he must not flip
  mid-bounce), the entry gate's purple night (it is the Bayon's gate the last road closed with), the
  awning's straight side (a cloth panel's hem, outlined), and the tower's warm stone (the pool's
  lanterns and shrine candles are warm too), and his tail lying over the porch's step when he backs
  up to the tower (he stands on the step, in front of the tower's face)
