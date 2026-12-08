# Koh Ker (mission 17): quality round 4

Reviewer: the same independent Fable reviewer. Date 2026-12-09. Build: worktree
`.claude/worktrees/koh-ker`, played in the real game on port 8885 in a new tab, its art loaded
past the cache. A short round: the round-3 list checked, the Lower Tiers scored again on all six
marks, the other zones walked with a free camera, the hoist ride's start and end, the second
pedestal ride's end, and the Upper Tiers' first two screens with the hero on the road. Shots are
in `round-4/`.

## Verdict: not passed yet, by one new bug

The round-3 list is done and the Lower Tiers now pass on all six marks. But this build has a new
cut that round 3 did not have: **the Lower Tiers' far layers are drawn behind the Upper Tiers'
first screen and a half.** Everything else holds at round 3's marks.

## Final table (round 3 in brackets where a mark moved)

| Zone        | Environment | Composition | Visual effects | Lighting | Colour grading | Tile map and terrain |
| ----------- | ----------- | ----------- | -------------- | -------- | -------------- | -------------------- |
| Jungle Road | 8.5         | 8           | 8              | 8        | 8              | 8                    |
| The Moat    | 9           | 8.5         | 8              | 8        | 8.5            | 8                    |
| Lower Tiers | 8           | 8           | 8              | 8 (7.5)  | 8              | 8                    |
| Upper Tiers | 8 (8.5)     | 7 (8)       | 8              | 8        | 7.5 (8)        | 8                    |
| The Summit  | 8.5         | 8           | 8.5            | 8        | 8              | 8                    |
| Three rides | 8           | 8           | 8              | 8        | 8              | 8                    |

## The one thing to fix

**Upper Tiers, offsets 0 to about 600.** On arrival the Lower Tiers' honey back wall with its
grass top (`tiers-wall`) stands behind the bleached terrace across the left 265 px of the screen,
and the blue far tier (`tiers-far`) runs across the whole top of the sky; both end in a straight
vertical edge (`z4-live-arrive`). The wall is still there over the bridge (`z4-live-350`, left
105 px) and the blue band over the mast (`z4-live-560`, left 95 px). The free camera shows the
same (`z4-cam-4656`, `z4-cam-4950`). Round 3's frames of the same places were clean
(`round-3/z4-cam-4656`, `round-3/ride2-pedestal-end`).

Likely cause, for the coder to confirm: this round's change that keeps the Moat's water out of
the Lower Tiers' first screen changed where a zone's layers stop, and the `tiers` layers now run
on past the Lower Tiers' right end into the next zone. Fix: the same stop for a zone's right end
as was made for its left, then look at all four joins (Road → Moat, Moat → Lower, Lower → Upper,
Upper → Summit) at the camera's first and last position of each zone.

Once it is gone the Upper Tiers go back to 8.5 / 8 / 8 / 8 / 8 / 8 and the mission passes.

## Round 3's list

| Round 3 item                                               | Now                                                                                                                                                  |
| ---------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------- |
| Lower Tiers lighting: nothing casts a shadow on the paving | fixed: teal shadows and contact shadows under the chests, the block stack, the scaffold tower and decks, the tarp shelter, the table and the derrick |
| see-through tread at 512                                   | fixed: a solid block (`z3-cam-3500`, `z3-live-tunnel`)                                                                                               |
| teal moat band on the first terrace's paving line          | fixed: sky and canopy through the gap (`z3-cam-3204`, `z3-live-first`)                                                                               |
| the same covers in three zones                             | varied: a brick pile at Jungle Road 792, a second block stack at Upper Tiers 520                                                                     |

## Checked and unchanged

- Jungle Road, the Moat, the Lower Tiers' other three screens and the Summit look as in round 3
  (`z1-cam-*`, `z2-cam-*`, `z3-cam-*`, `z5-cam-6108`); the join under the two forest giants is
  clean.
- The hoist ride starts from the pyramid's wall and towers with the moat's platform under the
  gate (`ride1-hoist-012`, `-060`, `-108`) and ends clean (`ride1-hoist-400`, `-end`).
- Not looked at again this round: the hide ambushes, the mast's bolt, the last ride and the boss;
  their marks carry over from rounds 2 and 3.
