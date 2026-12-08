# Koh Ker (mission 17): quality round 3

Reviewer: the same independent Fable reviewer, scoring as if fresh. Date 2026-12-09. Build:
worktree `.claude/worktrees/koh-ker`, played in the real game on port 8885 in a new tab, its art
loaded past the cache.

How it was looked at, as before: ticks stepped by hand, frames read straight off the canvas. Every
zone with a free camera and with the hero on the road (the hollow, the tunnel, the pit, the
step-down, the landing, the ledges, the last stair, the second gap), the hoist ride at 15 moments
and the two pedestal rides at 10 each (their first and last ticks closely), a hide ambush with
its parakeets, the boss in both phases and after. Shots are in `round-3/`, named as in rounds 1
and 2.

## Verdict

At the bar but for one mark. Every zone and the rides score 8 or more on every mark except the
Lower Tiers' lighting (7.5). Nothing is cut off, floating or broken any more; three small
leftovers are listed below.

## Scores (round 2 in brackets)

| Zone        | Environment | Composition | Visual effects | Lighting | Colour grading | Tile map and terrain |
| ----------- | ----------- | ----------- | -------------- | -------- | -------------- | -------------------- |
| Jungle Road | 8.5 (8.5)   | 8 (8)       | 8 (8)          | 8 (7.5)  | 8 (8)          | 8 (8)                |
| The Moat    | 9 (9)       | 8.5 (8.5)   | 8 (8)          | 8 (8)    | 8.5 (8.5)      | 8 (8)                |
| Lower Tiers | 8 (8)       | 8 (7.5)     | 8 (7)          | 7.5 (7)  | 8 (7.5)        | 8 (7.5)              |
| Upper Tiers | 8.5 (8.5)   | 8 (8)       | 8 (8)          | 8 (8)    | 8 (8)          | 8 (7.5)              |
| The Summit  | 8.5 (8.5)   | 8 (8)       | 8.5 (8.5)      | 8 (8)    | 8 (8)          | 8 (7)                |
| Three rides | 8 (7.5)     | 8 (7)       | 8 (7)          | 8 (7)    | 8 (7.5)        | 8 (6.5)              |

Known exceptions, noted and not scored against: the boss, the Lurker and the Porter are stand-in
sprites; the announcer clips are stand-ins; the grade jumps at the zone swap on a ride.

## Round 2's items

| #   | Round 2 item                                       | Now                                                                                                                   |
| --- | -------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------- |
| N1  | shaft and towers hanging over a gap, flames in air | fixed: the pyramid's wall and the towers stand behind the hoist from the first tick (`ride1-hoist-024` … `-096`)      |
| N2  | shaft strip in the sky gap at the hoist's end      | fixed (`ride1-hoist-400`, `-410`, `-416`)                                                                             |
| N3  | shaft wall behind the crane, popping out           | fixed (`ride3-last-200`, `-210`, `-216`)                                                                              |
| N4  | brown strands over the offering                    | fixed: a small pale wisp (`z3-cam-3790`)                                                                              |
| N5  | treetops over the tunnel floor                     | fixed: the hero's feet are clear (`z3-live-tunnel`)                                                                   |
| N6  | sliver through the tunnel floor                    | fixed                                                                                                                 |
| N7  | see-through tread at the stair's foot              | still there, fainter (`z3-cam-3500`): leftover 1                                                                      |
| N8  | the gully a straight-edged window                  | fixed: a stone back with roots, the lamp lit with its amber pool (`z1-cam-0580`, `z1-live-gully`)                     |
| N9  | hanging block at chest height in the fight's run   | fixed: both blocks at top 72, the winch drum a step up to them (`z5-cam-6108`)                                        |
| —   | ride life                                          | done: parakeets, boughs, a looters' ledge with a pot, a nest and a bell, swifts, the rope's sway, rain on the last    |
| —   | Lower Tiers: dust, far tier, step-down, shadows    | dust at the pit and the decks, `tiers-far` blue, the terrace steps down at 720–816, the grand stair casts a shadow    |
| —   | Summit wall, Upper Tiers fill                      | teeth, kerbs, a drain, lichen and sockets under the summit; cracked cells, sockets and a nest niche in the upper fill |

The Moat's last screen, looked at again (`z2-cam-2520`, `z2-live-hoist-wait`, `z2-live-court`):
the pyramid's first wall and the lift towers behind the hoist are right. It finally says "one way
on: up", and the ride starts from a picture that is already there. The cart and the wheel are
brown on a honey wall and still read.

## Leftovers (small, none cut off or floating)

1. Lower Tiers ≈ 512: a faint see-through tread over the dark at the foot of the tunnel's stair
   (`z3-cam-3500`). Drop it or make it solid.
2. Lower Tiers, first terrace: through the back wall's gap a teal band of the far moat lies right
   on the paving's line, so it reads as water lapping the terrace (`z3-cam-3204`, behind the block
   stack and the scaffold). Drop the band 10–12 px or haze it toward the canopy.
3. Zone join: each forest giant hides the hero for about 25 px (`z1-live-exit-1400`). No fight
   happens there; say so if it should stay.

## Fix for the one mark under 8

### Lower Tiers: lighting 7.5

1. The first terrace and the crane yard are under a hard midday sun and nothing on their paving
   casts a shadow (`z3-cam-3204`, `z3-cam-3972`): the block stack, the chests, the scaffold tower
   and its decks, the supply stack, the sort table, the derrick. Give each a short teal shadow
   down to the right on the paving (as the grand stair has on screen 3) and a 2 px contact shadow.
2. Leftover 1, the see-through tread, is in the tunnel's light: fix it with this.

## What I would still watch (not a fix list)

- Terrain is at 8, not above: each zone has its heights and a second route, but outside the set
  pieces (the gully, the broken spans, the torn tier, the fallen corner) most screens are one walk
  line with perches. If a later pass wants 9, it is two walkable levels on the same screen for
  longer stretches.
- The same block stack and supply stack are the cover in three zones; a zone-own cover each would
  lift the small-asset mark further.
