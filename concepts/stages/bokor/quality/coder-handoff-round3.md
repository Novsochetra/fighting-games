# Bokor coder hand-over, round 3 fixes

Round 3 (`round-3.md` beside this file, shots in `round-3/`): Cliff Road, Hotel Terraces, The
Cellars, Roof Terrace and the goods lift pass. Three marks are 7.5. The worktree's `npm run check`
was green after round 2 (10430 tests, only `scenario-bokor.json` re-recorded). Nothing committed.

## Must fix (marks under 8), in order

1. Chapel Heath VFX 7.5 (new): where a raider steps out of the fog tide, the parting swirl is a
   round, marbled, hard-rimmed ball about 36 px wide that reads as a boulder
   (`round-3/crop-z2-tide-swirl.png`). Replace it with two or three ragged wisps curling away on
   either side, no closed outline, at most half as opaque, gone in 12–16 ticks.
2. Cable car ride, tiles and edges 7.5:
   - a near-layer ruined hut stays fixed on screen, low left over the sea, for the whole climb
     before the cloud (`ride1-0080.png`, `ride1-0240.png`): let it sink with the road or leave it
     out of the ride;
   - two patches of even dither with straight edges beside the car as the cloud floor rises
     (designer's items: a chequer strip across the cliff's left edge and right of the car at about
     tick 130; a paler straight-edged block under the car's deck at about tick 220): break them into
     the fog's soft edge;
   - a slow leftward drift on the cloud floor: ride layers cannot drift today, so ask the Koh Ker
     coder for a general engine option.
3. The fall, environment 7.5: the middle of the fall is one dark brick wall. Add one or two things
   that pass: a floor's edge with a broken beam, a doorway into a dark room, a pipe run crossing.

## Then, if time allows (not needed for 8)

- Heath N2: the hotel shows early at the gate as a faint straight-edged block.
- Terraces N3: a pale rectangle over the stair block. N4: a straight tint line down the hotel
  front.
- Lamp halos: seen close, an even dither with a nearly square outline; make them round and soft.
- Cellars steam: wisps are pale straight-sided strips; make them curl and thin.

## Notes

- Earlier hand-over with harness and script notes: `coder-handoff-round2.md` beside this file.
- Bokor's designer can cut art (`ROOT/concepts/stages/bokor/art/`), and takes in-game checkpoints.
- Shared engine belongs to the Koh Ker coder; send it engine asks, never edit its files.
- `package.json` reads 1.24.0 on this branch; it becomes 1.25.0 when Bokor lands on top of Koh Ker.
