# Bokor Mountain (mission 18): quality review, round 4 (final table)

Reviewer: the reviewer of rounds 1 to 3. Date 2026-12-09. Looked at the real game (preview `bokor`,
port 8895, mission index 16, page reloaded), driven by hand through `window.__steelAndDust.game`,
ticked by hand. This round: the three open marks re-checked closely (the Heath's fog tide frame by
frame while raiders walk out of it, the cable car ride every 30 ticks, the fall every 10 ticks),
and a quick walk of every other zone, the goods lift and the boss to see that nothing went down.
Shots: `quality/round-4/`.

**Result: pass. Every zone, both rides and the fall have all six marks at 8 or more.**

## Final scores (round 3 in brackets where it changed)

| Zone           | Environment | Composition | Visual effects | Lighting | Colour grading | Tile map and terrain |
| -------------- | ----------- | ----------- | -------------- | -------- | -------------- | -------------------- |
| Cliff Road     | 8           | 8           | 8              | 8        | 8              | 8                    |
| Chapel Heath   | 8.5         | 8           | 8 (7.5)        | 8        | 8              | 8                    |
| Hotel Terraces | 8.5         | 8           | 8              | 8        | 8              | 8                    |
| The Cellars    | 8           | 8           | 8              | 8        | 8              | 8                    |
| Roof Terrace   | 8           | 8           | 8              | 8        | 8              | 8                    |

| Ride or fall    | Environment | Composition | Visual effects | Lighting | Colour grading | Tiles and edges |
| --------------- | ----------- | ----------- | -------------- | -------- | -------------- | --------------- |
| Cable car ride  | 8           | 8           | 8              | 8        | 8              | 8 (7.5)         |
| The fall        | 8 (7.5)     | 8           | 8              | 8        | 8              | 8               |
| Goods lift ride | 8           | 8           | 8              | 8        | 8              | 8               |

## Round-3 list, item by item

| Item                                             | Round 4                                                                                                                                                    |
| ------------------------------------------------ | ---------------------------------------------------------------------------------------------------------------------------------------------------------- |
| M1 Heath: the parting swirl was a marbled ball   | Fixed: no ball in the twelve frames looked at (ticks 64 to 152 of wave 1, two raiders walking out); they come out pale in the fog (`sheet-z2-parting.png`) |
| M2 Cable ride: the hut riding along with the car | Fixed: the hut, the ferns and the camp sink into the cloud floor with the road (`ride1-0060.png`)                                                          |
| M3 Cable ride: dither patches beside the car     | Fixed: none seen (`ride1-0120.png`)                                                                                                                        |
| Cable ride: cloud floor's drift                  | The floor is denser; its drift cannot be judged from still frames, so it is not scored either way                                                          |
| The fall: one plain brick wall                   | Fixed: a torn floor edge, a doorway and a pipe run pass (`sheet-fall.png`)                                                                                 |
| M4 Lamp halos square                             | Fixed: round and soft                                                                                                                                      |
| M5 Steam strips                                  | Fixed: one curling wisp per source                                                                                                                         |
| Heath N2, Terraces N3 and N4                     | Still open, as the team said (small, below)                                                                                                                |

## Cut off, floating or broken

Nothing new found this round, and nothing left that is cut at a screen edge, floating or sunk.

Three small picture edges are still open; none of them drops a mark under 8:

- Chapel Heath N2: when the zone is clear, the hotel shows early behind the gate as a faint block
  with a straight left and top edge (`z2-gate-clear.png`).
- Hotel Terraces N3: a paler rectangle over the stair block right of the undercroft.
- Hotel Terraces N4: a straight tint line down the hotel's front where the left pavilion meets
  the body.

## What this review did not cover

- Of the eleven hiding covers, only the car's tell and leap (round 3, frame by frame) and the
  fountain's leap (rounds 1 and 2) were played. The other nine were seen standing with their
  raider's wave claimed, but their leaps were not replayed.
- Everything was judged from still frames ticked by hand, not from the game running at speed, and
  with no sound.
- Known exceptions, noted and not scored against: the start edge (waits for Koh Ker's end door),
  the boss stand-in sprite, the stand-in announcer clips, the chandelier that does not fall.
