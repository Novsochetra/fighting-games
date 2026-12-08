# Bokor Mountain (mission 18): quality review, round 5 (cable car ride only)

Reviewer: the reviewer of rounds 1 to 4. Date 2026-12-09. Looked at the real game (preview `bokor`,
port 8895, mission index 16, page reloaded), driven by hand through `window.__steelAndDust.game`,
ticked by hand. This round only the cable car ride was looked at again, from the lamp lighting to
the car standing at the head station: a frame every 8 ticks for all 521 ticks, every 4 ticks from
296 to 400 (the white-out and the Heath rock's arrival), and the Heath's first screen after it.
Every other mark is carried over from round 4 and was not looked at again.

**Result: pass. The cable car ride keeps all six marks at 8. Every zone, both rides and the fall
stand at 8 or more.**

## Final scores

| Zone           | Environment | Composition | Visual effects | Lighting | Colour grading | Tile map and terrain |
| -------------- | ----------- | ----------- | -------------- | -------- | -------------- | -------------------- |
| Cliff Road     | 8           | 8           | 8              | 8        | 8              | 8                    |
| Chapel Heath   | 8.5         | 8           | 8              | 8        | 8              | 8                    |
| Hotel Terraces | 8.5         | 8           | 8              | 8        | 8              | 8                    |
| The Cellars    | 8           | 8           | 8              | 8        | 8              | 8                    |
| Roof Terrace   | 8           | 8           | 8              | 8        | 8              | 8                    |

| Ride or fall    | Environment | Composition | Visual effects | Lighting | Colour grading | Tiles and edges | Looked at  |
| --------------- | ----------- | ----------- | -------------- | -------- | -------------- | --------------- | ---------- |
| Cable car ride  | 8           | 8           | 8              | 8        | 8              | 8               | this round |
| The fall        | 8           | 8           | 8              | 8        | 8              | 8               | round 4    |
| Goods lift ride | 8           | 8           | 8              | 8        | 8              | 8               | round 4    |

## The cable car ride, start to arrival

| Ticks   | What is on screen                                                                                   | Verdict                                                                                        |
| ------- | --------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------- |
| 0–72    | The road, the camp and the station sink into the cloud floor together; the cable crosses the screen | Clean (`sheet-ride1-a.png`)                                                                    |
| 96–240  | The cliff passes, fern ledges, the pipe, wisps across it, the lantern's halo                        | Clean                                                                                          |
| 264–280 | The cliff's top fades out softly into the cloud                                                     | Clean: no straight top edge                                                                    |
| 280–336 | The white-out: the cable runs on to the right edge, the lantern glows, the Heath's far hills show   | Clean (`sheet-ride1-b.png`)                                                                    |
| 344–376 | The Heath rock comes in behind the front fog bands, faint at 344, plain by 376                      | No pop: it fades in over about 30 ticks (`ride1-0344.png`, `ride1-0352.png`, `ride1-0360.png`) |
| 384–520 | The rock, the head station's ledge with rock under it, the Heath's ground, the chapel               | Clean (`sheet-ride1-c.png`)                                                                    |
| after   | The Heath's first screen: the cable ends at the head station's wheel                                | Clean (`z2-a-arrive.png`)                                                                      |

## Cut off, floating or popping

Nothing cut off, floating or popping in the ride.

Two small things seen, neither drops a mark:

- While the rock is still faint (ticks 344 to 352) its left side is close to one straight vertical
  line down the screen, so for those few frames it reads as a pale block. It is the cliff's own
  outline and it is ragged again by tick 360. A fog band or two leaning across that edge would
  hide it.
- From about tick 440 the car rises through the head station's ledge to stand level with it. This
  was the same in every round (the engine's lift arrives this way); a notch in the ledge the
  width of the car would make it read.

Still open from before (small, on passed zones, not looked at this round): Chapel Heath N2,
Hotel Terraces N3 and N4.

## What this review did not cover

- This round: nothing but the cable car ride and the Heath's first screen.
- Over all five rounds: of the eleven hiding covers only the car's and the fountain's leaps were
  played; everything was judged from still frames ticked by hand, with no sound; the cloud
  floor's drift cannot be judged from stills.
- Known exceptions, noted and not scored against: the start edge, the boss stand-in sprite, the
  stand-in announcer clips, the chandelier that does not fall.
