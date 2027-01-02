# Picture list

Old = a picture of the old mission. Nothing goes in the game while the last column says `no`.

## Old pictures (looked at 2027-01-01)

| Picture                                             | Painting                 | Verdict | Why                                       |
| --------------------------------------------------- | ------------------------ | ------- | ----------------------------------------- |
| back, lake, lake-front, pool-water                  | Krea, old script         | no      | night purple, half-clear pixels           |
| village-near, market-near, lake-near, pool-near     | Krea r4, old script      | no      | 28 to 42% loose pixels, stand like cards  |
| village-front, market-front, lake-posts, pool-front | Krea r4, old script      | no      | black shapes that hide the fight          |
| ground, cliff, piers                                | Krea ground2, old script | no      | one flat line, same board again and again |
| long boat, ferry                                    | Krea khmer-boat, -ferry  | no      | smooth like plastic; the idea stays       |
| fish leaps, egrets                                  | Krea r4 life             | maybe   | good shapes; try them through Pixelize    |
| Crocodile King                                      | Krea boss                | no      | the user wants an alien                   |

## New pictures

| Picture                                                | Painting                                        | Pixelize                                                                                                                                                    |
| ------------------------------------------------------ | ----------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------- |
| village ground: block, walk, inside, underside         | `chatgpt/ground/village-*.png`                  | yes: tile set 25, `ts-bank`, 31 colours                                                                                                                     |
| far lake                                               | `chatgpt/village/far-b.png`                     | yes, 30 colours                                                                                                                                             |
| near water                                             | `chatgpt/village/far-a.png`                     | yes, 18 colours; the upside-down shapes are code                                                                                                            |
| the tall house                                         | `chatgpt/village/house.png`                     | yes, 36 colours, shared by all near pieces                                                                                                                  |
| piers, rack, lookout, brown boat                       | `chatgpt/village/piers-flat.png`                | yes, same sheet                                                                                                                                             |
| red boat                                               | `chatgpt/village/piers.png`                     | yes, same sheet                                                                                                                                             |
| small things and animals                               | `chatgpt/village/things.png`                    | yes, same sheet                                                                                                                                             |
| smoke house, boats, big tree                           | `chatgpt/village/{smoke-house,boats,tree}.png`  | yes, same sheet                                                                                                                                             |
| hyacinth, lotus                                        | `chatgpt/village/things.png`                    | yes, own sheet, 16 colours                                                                                                                                  |
| houses half way                                        | `chatgpt/village/middle.png`                    | yes, own sheet                                                                                                                                              |
| market: barge, rafts, stall, noodle boat, pole, crates | `chatgpt/market/{barge,rafts,stalls}.png`       | yes, 48 colours                                                                                                                                             |
| market: alien plates                                   | `chatgpt/market/plate.png`                      | yes, 24 colours                                                                                                                                             |
| market: lamps, fruit, animals, plants                  | `chatgpt/market/things.png`                     | yes, 40 colours                                                                                                                                             |
| market: far lake, boats half way, near water           | `chatgpt/market/{far,middle,water}.png`         | yes, 28, 16 and 20 colours; the upside-down shapes are code                                                                                                 |
| market: rafts with their load on                       | `chatgpt/market/rafts-full.png`                 | not used: the load stands in the hero's way                                                                                                                 |
| chase: engine ship                                     | `chatgpt/chase/ship.png`                        | yes, 40 colours; its dark back wall made lighter, a pipe end taken off                                                                                      |
| chase: boats, platform, buoy, fence, raiders' boats    | `chatgpt/chase/{boats,lake-things,raiders}.png` | yes, 36 colours, with the last market raft                                                                                                                  |
| chase: small things, heron, cormorant, fish            | `chatgpt/chase/things.png`                      | yes, 28 colours                                                                                                                                             |
| chase: far lake, trees half way, near water            | `chatgpt/chase/{far,middle}.png`                | yes, 30, 16 and 22 colours; the upside-down shapes are code                                                                                                 |
| forest: ground block, walk, inside, underside          | `chatgpt/ground/forest-*.png`                   | yes, tile set 26 `ts-forest`, 31 colours; `forest-top-roots.png` not used, its walk is not level                                                            |
| forest: giant hollow tree                              | `chatgpt/forest/tree.png`                       | yes, 30 colours; second painting (`request-7.txt`), one stub and two rot holes covered with the wall beside them                                            |
| forest: dead tree, root knee, log, rope bridge         | `chatgpt/forest/ways.png`                       | yes, 24 colours                                                                                                                                             |
| forest: alien hull, animals, moss, plants              | `chatgpt/forest/things.png`                     | yes, 20, 20 and 14 colours; no crocodile: it does not read under the bridge                                                                                 |
| forest: far trees                                      | `chatgpt/forest/far.png`                        | yes, 28 colours; near water cut from it, 20; the upside-down shapes are code                                                                                |
| wreck: ground block, walk, inside, underside           | `chatgpt/ground/wreck-*.png`                    | yes, tile set 27 `ts-hull`                                                                                                                                  |
| wreck: dead engine, its ember                          | `chatgpt/wreck/heart.png`                       | yes, second painting (`request-9.txt`); the ember on its own sheet, so it stays orange                                                                      |
| wreck: steps, hanging plate, pod, ring, things         | `chatgpt/wreck/*.png`                           | yes                                                                                                                                                         |
| wreck: far hall, near water                            | `chatgpt/wreck/`                                | yes, made darker; the upside-down shapes are code                                                                                                           |
| village: gatehouse, the door the road starts at        | `gate/chatgpt/gate-1.png`                       | yes, 26 colours, `gate/scripts/gate.py`; the first one (`request-9.txt`) had its door to the front                                                          |
| pool: dock with its ring, towers, clamps               | `chatgpt/pool/dock.png`                         | yes, 36 colours, painted a second time (`dock-first-try.png` is the old one); wall toned down, floor lit, its right lamp dead                               |
| pool: the arena's two short ledges                     | `chatgpt/pool/short-ledges.png`                 | yes, 102 x 57, 28 colours                                                                                                                                   |
| breakables of forest and ship, whole                   | `chatgpt/breakables.png`                        | yes, eight, `scripts/ts_breakables.py`, 28 colours a place                                                                                                  |
| their heaps, and the wave                              | `chatgpt/breakables-broken.png`                 | yes, painted on Instant and saved by hand                                                                                                                   |
| boss: puff, splash (and steam, wave)                   | `chatgpt/boss/king-effects.png`                 | puff and splash only; its steam was too small, two of its waves cut off straight                                                                            |
| boss: steam column                                     | `chatgpt/boss/king-steam.png`                   | yes, 72 x 144, 8 colours, `scripts/ts_king_effects.py`                                                                                                      |
| boss: the floor that heats up, its stones, the streaks | `pixellab/boss-signs/`                          | yes, 23, 10 and 8 colours, `scripts/ts_king_heat.py`; the words are in `pixellab/orders.md`                                                                 |
| pool: fin step, boat plate, long ledge, exit door      | `chatgpt/pool/{ledges,ways,way-out}.png`        | yes, 28 colours; the long ledge is too long for the arena, two short ones are ordered (`request-12.txt`)                                                    |
| pool: lamps, heap, reeds, small things                 | `chatgpt/pool/things.png`                       | yes, 32 colours; lamps and spark on their own sheet of 8, so they stay orange                                                                               |
| pool: storm sky, rib, tree, hump, fin                  | `chatgpt/pool/{far,half-way}.png`               | yes, 24 and 8 colours; the sky's two ends lie over each other, so it has no seam                                                                            |
| boss, THE PRESSURE KING                                | `chatgpt/boss/pose-1..8.png`                    | yes, 16 poses, about 182 x 124, 32 colours, the sleeping one on its own sheet; plain cuts, toned, lone pixels settled (`ts_calm.py`: 48% before, 26% after) |
| boss: harpoon, cable, bombs, pilot, pieces             | `chatgpt/boss/king-things.png`                  | yes, 32 colours; the three pieces of glass are not used, the magenta shows through them                                                                     |
| the three other bosses                                 | `chatgpt/boss/`                                 | not used                                                                                                                                                    |

Zone 1 is Pixelize scene 13: 154 colours over 1632 pixels. Zone 2 is scene 14: 191 colours over 1104 pixels.
Zone 3 is scene 15: 185 colours over 1632 pixels; its right end has two trees of zone 4, cut with the boats' colours.
Zone 4 is scene 16: 185 colours over 1248 pixels.
Zone 5 is scene 24: 191 colours over 960 pixels.
Zone 6 is scene 28: 207 colours over 1088 pixels, with the boss and the hero beside it for size.
The smoke house and the barge have more light in their rooms (`more_light_in` in `scripts/ts_cut.py`): a black hero went under in them.
Loose pixels: house 34%, bridge 41%, barge 25%, plate 24%, lamps 47% (the Moat's pieces have 20 to 55%).
Scripts: `scripts/ts_village_*.py`, `scripts/ts_market_*.py`, then `scene/zone-1-village.py` and `scene/zone-2-market.py`.
What zones share: `scripts/ts_cut.py`, `scripts/ts_water.py`, `scripts/ts_boxes.py`, `scene/ts_lay.py`.
