# Round 7: the False Naga, mended

Board: `mended-snake.jpg` (before left, after right, from the running game). The fight in ten screens: `snake-fight.jpg`. Judge's numbers are those of `boss.md`.

## Faults

1. Toy clouds at the rest: cured. Its three vents blow off one after the other, then one breath every 18 ticks, all cut from the painting `x-steam-3` and toned to the haze of the lake.
2. The leap was another snake: cured. Ten poses from the new paintings `x-jump-a` to `x-jump-e`: scratched plates, curly signs, the thin seam.
3. The leap's bow jumped about: cured. One bow, fixed between the two pools; its body runs through it and its blades follow last.
4. The hood's rim was cut upright: cured. The front half of the coil begins 2 px further on, so the whole painted rim shows.
5. The dead snake stood up again: cured. It goes down as it lies, is dragged back 16 px and slides under; the last two drawings are from `x-fall`.
6. Cloud at the blow of its tail: cured. Water and eight chips of stone, nothing over his head.
7. Comic star at the breaks: cured. Fire and brown smoke from `blast.png`, then the painted plates 5 ticks later, mirrored in turn; the last two are large.
8. Clouds as the vents' answer: cured. Two flat jets low over the stones, gone after 18 ticks.
9. (low) No warning blade in the pool behind the slab: left. While the slab stands, only the tips would show over it.
10. The bite went over who stood under its throat: cured. It turns into the short bite while it winds up, and the jaws meet him.
11. The held drawing of bite and tail was still: cured. It breathes, 1 px, in the hold.
12. (low) Flat heart of the hot shot: left. `x-shot-b` has the same flat heart; it takes a new painting.
13. (low) Foam cut off at the stone: cured. That wave stands still and ends 4 px before the bank, on its own painted edge.
14. (low) Two drones as one clump: cured in part. They fly 56 px apart, one under each end. The hind end does not hang 2 px lower.

## Pictures

- `sprites/enemies/falseNaga.png` (and `packed/`): `leap` 10 frames and `end` 6 and 7 are new cuts; every other frame is pixel for pixel as it was. Five browns of rust were added to its palette for these two rows only, as the rust came out red. No pixel drawn.
- `sprites/fx/falseNagaBlow.png`, `falseNagaSteam.png`: new cuts of `x-steam-3`. `falseNagaJet.png`: the same jet laid flat.
- `sprites/fx/falseNagaFlash.png`, `falseNagaFire.png`: new, cut from `blast.png` without its flat foot. `falseNagaBurst.png`: only the last four steps, the star is out.

## Pixelize's reviewer (one sheet, 7 points)

- 1 (blade cut off) and 2 (crest cut off): not so. My review sheet was cropped there; on the game's sheet both are whole.
- 3 (neck ends on a wall): not taken. That end is behind the wave in the game.
- 4 (rust patches come and go): not taken. The body runs through the bow, so other plates come past; nothing is recoloured on the boss.
- 5 (falling side too bright): not taken. The painter's own light.
- 6 (balls in the large blast): not taken. It is the arcade's own blast, as in the other missions.
- 7 (lone specks in the last steam): taken. Crumbs under 10 px are gone.

## For the lead

- The recorded runs of Neak Pean change: the leap's clock, the short bite, the vents, the end.
- 18 fights by script, before the last changes to pictures: all won, 42 to 68 s, mean 51 s.
- Failing at 02:34 in wider tests, none on my files: `neak-pean-dress-temple`, `neak-pean-rides` (unit and integration), `neak-pean-scenes-water`, `neak-pean`, `neak-pean-gallop-fight`.
- What is not used any more lies in `scratchpad/unused/r7-snake/`.
