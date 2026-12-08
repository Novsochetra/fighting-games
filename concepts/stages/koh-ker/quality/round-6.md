# Koh Ker (mission 17): quality round 6

Reviewer: the same independent Fable reviewer. Date 2026-12-09. Build: worktree
`.claude/worktrees/koh-ker`, played in the real game on port 8885 in a new tab, its art loaded
past the cache. A very short round: the pedestal ride and the last ride from tick 0 to the
landing, the Lower and the Upper Tiers' last screens in play, and one free-camera pass over every
zone. Shots are in `round-6/`.

## Verdict: the ride fix is good; not passed, by one small layering fault it brought

The slab is gone: on both rides the climbed wall stands from the first tick and runs unbroken to
the landing. But on the Lower Tiers' last screen the far tier's haze is now drawn across that
wall. One mark drops for it; everything else holds.

## Final table (round 5 in brackets where a mark moved)

| Zone        | Environment | Composition | Visual effects | Lighting | Colour grading | Tile map and terrain |
| ----------- | ----------- | ----------- | -------------- | -------- | -------------- | -------------------- |
| Jungle Road | 8.5         | 8           | 8              | 8        | 8              | 8                    |
| The Moat    | 9           | 8.5         | 8              | 8        | 8.5            | 8                    |
| Lower Tiers | 8           | 7.5 (8)     | 8              | 8        | 8              | 8                    |
| Upper Tiers | 8.5         | 8           | 8              | 8        | 8              | 8                    |
| The Summit  | 8.5         | 8           | 8.5            | 8        | 8              | 8                    |
| Three rides | 8           | 8           | 8              | 8        | 8              | 8                    |

## What was checked

| Check                                              | Result                                                                                                                            | Shots                                                   |
| -------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------- |
| Pedestal ride, tick 1 to landing (18 moments)      | the wall stands behind the crane yard at tick 1 and scrolls as one wall with its corner stones; no slab at tick 60; arrival clean | `ride2-pedestal-001` … `-418`, `-end`, `z4-live-arrive` |
| Last ride, tick 1 to landing (15 moments)          | the same: the bleached wall stands behind the sixth tier from tick 1; arrival clean                                               | `ride3-last-001` … `-218`, `-end`, `z5-live-arrive`     |
| Upper Tiers' last screen in play                   | good: the wall behind the wind-breaks, its broken top left end, fighters on pale stone                                            | `z4-live-last-a`, `z4-live-last-b`, `cam-5424`          |
| Lower Tiers' last screen in play                   | the wall is right, with the sky gap and the offering left of it; one fault, below                                                 | `z3-live-last-a`, `z3-live-last-b`, `cam-3972`          |
| Hoist ride, four moments, and every zone by camera | unchanged from round 5                                                                                                            | `ride1-hoist-*`, `cam-*`                                |

## The one thing to fix

**Lower Tiers, last screen (offsets about 870–1152), before the ride starts.** `tiers-far` (and,
fainter, `tiers-wall`) are drawn over the climbed wall: a pale see-through band lies across the
wall's top between screen rows 44 and 75 with a straight lower edge, and the same hazy tier
crosses the sky gap left of the wall's corner (`z3-live-last-a`, `z3-live-last-b`, `cam-3972`).
At the ride's first tick both layers switch off (`ride: false`), so the wall turns clean and the
gap turns to clear sky in one frame (`ride2-pedestal-001`, `z3-live-pedestal-wait`). A wave is
fought on this screen, so it is seen for a while.

Fix, either one: draw the climbed wall after `tiers-far` and `tiers-wall` so it covers them, or
stop those two layers where the wall begins (about offset 1010 at their parallax) instead of at 1152. Then the gap shows the same thing before and after the ride starts.

With that the Lower Tiers are back at 8 for composition and the mission passes.

## A note, not a fix

On that screen the wall's lower band is rust-brown and the raiders are brown and tan. They still
read (the paving and the decks are lighter, the shadows help), but it is the lowest contrast
behind fighters in the mission. If it is touched again, lift the wall's lowest four courses
toward honey, as on the Moat's last screen.
