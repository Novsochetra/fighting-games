# Koh Ker (mission 17): quality round 7

Reviewer: the same independent Fable reviewer. Date 2026-12-09. Build: worktree
`.claude/worktrees/koh-ker`, played in the real game on port 8885 in a new tab, its art loaded
past the cache. A very short round: the Lower Tiers' last screen in play, the pedestal ride's
ticks 0 and 1, the Upper Tiers' last screen and the last ride's ticks 0 and 1, the hoist at ticks
30 to 90, and both pedestal rides through to the landing. Shots are in `round-7/`.

## Verdict: passed

Every zone and the rides are at 8 or more on all six marks. Nothing cut off or broken was found.

## Final table (round 6 in brackets where a mark moved)

| Zone        | Environment | Composition | Visual effects | Lighting | Colour grading | Tile map and terrain |
| ----------- | ----------- | ----------- | -------------- | -------- | -------------- | -------------------- |
| Jungle Road | 8.5         | 8           | 8              | 8        | 8              | 8                    |
| The Moat    | 9           | 8.5         | 8              | 8        | 8.5            | 8                    |
| Lower Tiers | 8           | 8 (7.5)     | 8              | 8        | 8              | 8                    |
| Upper Tiers | 8.5         | 8           | 8              | 8        | 8              | 8                    |
| The Summit  | 8.5         | 8           | 8.5            | 8        | 8              | 8                    |
| Three rides | 8           | 8           | 8              | 8        | 8              | 8                    |

Known exceptions, noted and not scored against: the boss, the Lurker and the Porter are stand-in
sprites; the announcer clips are stand-ins; the grade jumps at the zone swap on a ride.

## Round 6's item, and a correction to it

Round 6 said two things about the Lower Tiers' last screen. One was right and is fixed; the other
was wrong, and the coder was right not to find it.

- **Right, and fixed:** the far layers switched off at the ride's first tick, so the hazy tier in
  the sky gap turned to clear sky in one frame. Now the zone carries its layers through the ride:
  the gap, the back wall and the climbed wall are the same picture in play, at tick 0 and at
  tick 1 (`z3-live-last-a`, `ride2-tick-0`, `ride2-tick-1`), and the same on the last ride
  (`ride3-tick-0`, `ride3-tick-1`). What still changes between tick 0 and tick 1 is the whole
  picture's grade and the HUD's wave label: the grade is the known exception.
- **Wrong:** "`tiers-far` is drawn over the climbed wall". This round I took each layer out in
  turn on that screen and compared the frames. `tiers-far` shows only left of screen x 165, in
  the sky gap and behind the grand stair, rows 7 to 75; right of x 165, on the wall, it changes
  nothing. `tiers-wall` shows left of the wall too, and on the wall's side only in a few dozen
  pixels at the screen's right edge behind the derrick. The paler band I read across the wall's
  top is the wall's own painting: its honey upper courses over its rust-brick lower band, the
  same in play and on the ride. The hazy tier in the gap is the far tier where it should be.
  So there was no layering fault, only the pop, and the pop is gone.

## What was checked

| Check                                             | Result                                                                                                             | Shots                                                                 |
| ------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------ | --------------------------------------------------------------------- |
| Lower Tiers' last screen, wave on and zone clear  | clean; one picture before and after the ride starts                                                                | `z3-play-last-a`, `-b`, `z3-live-last-a`, `-b`, `cam-3972-play`       |
| Pedestal ride, ticks 0 and 1, then to the landing | no layer switches off or on; the wall stands from the start and runs unbroken; landing clean, tick to tick as well | `ride2-tick-0`, `-1`, `ride2-pedestal-020` … `-418`, `ride2-landed-*` |
| Upper Tiers' last screen, wave on and zone clear  | clean                                                                                                              | `z4-play-last`, `z4-live-last-a`, `-b`                                |
| Last ride, ticks 0 and 1, then to the landing     | the same picture at 0 and 1 (the rain starts, the grade moves); arrival clean                                      | `ride3-tick-0`, `-1`, `ride3-last-020` … `-214`, `z5-live-arrive`     |
| Hoist, ticks 30 to 90                             | the near lattice posts now end in a tie beam, not a cut; the shaft and the moat's platform as in round 5           | `ride1-hoist-030`, `-050`, `-056`, `-062`, `-070`, `-090`             |

## Small things, not blocking

1. Hoist, ticks about 50 to 90 (`ride1-hoist-062`): the near posts come in from the top and end
   in their beam in mid-air; the left one hangs over open sky above the Red Gate. The beam makes
   it read as a finished frame, not a cut. A knee brace from each beam's end back to the far
   tower beside it would say what holds it.
2. Lower Tiers' last screen: the wall's rust-brown lower band behind brown and tan raiders is the
   lowest contrast behind fighters in the mission (noted in round 6, unchanged).
3. Terrain is at 8, not above: outside the set pieces most screens are one walk line with
   perches.
