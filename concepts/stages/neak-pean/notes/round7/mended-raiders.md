# Round 7: the raiders, mended

Board: `mended-raiders.jpg` (before left, after right, from the running game). Judge's numbers are those of `raiders.md`.

## Faults

1. Oarsman's leap: not mine, `boarders.png` stays (`decisions.md`).
2. Ground fire: not mine, it comes with the join.
3. Frozen leap: the drawing stays. The stagger is in: two divers never leave the water or the ground within 16 ticks of each other (`crew.divesApart`, this crew only).
4. Fire pot: not mine.
5. Candles in the hoist: not mine (Pools).
6. Second boarder on the well raft: not mine (Conduit).
7. Gallop readability: not mine (Gallop).
8. Log cart and camp behind the raiders: not mine (scenery).
9. Two boarders on one end of the cradle: not mine (Pools).
10. Front foot dark and pale: left. Standing, guard and swing are painted with the foot in the board's shadow (`p-idle-c`, `p-idle`, `p-guard`, `p-swing`), walking with it lit (`p-walk-*`). No painting holds both, and nothing is recoloured. It takes a new painting.
11. Knife: cured. A smaller plain cut of the same painting, 18 sheet px where it was 25, the pale edge kept (16 colours).
12. Poler's vault: cured. He stays curled until move tick 40 instead of 35, so he opens just over the ground (`crew.timelines`, this crew only; Phnom Da keeps its own).
13. First appearance: cured. With the hero well below, he hurries to the edge, gives a shout, leaps with his painted hop and plants his board; about 1.1 s from coming into the picture to leaving the ledge, where he stood for 2 s and more. He lands on the beam over the hero, stands half a second, then steps down.
14. Board and paddle through him: cured. They swing out ahead of him as he is flung back, fly no longer than he does and lie under him as before. A knock-out looks as it did.

## Pictures

- `assets/sprites/fx/npKnife.png`: twice the blade in the slinger's hand and more; re-cut smaller from `np-knife-turn.png` (`np_crew_knife.py`). No pixel drawn.

## Pixelize's reviewer (one screen, 7 points)

- 1 and 7 (black band, cut HUD): not taken, my capture was cropped 20 rows low; the game has neither.
- 3 (knife hard to see): taken in part, the near-white edge is back. Not drawn longer: nothing is drawn on what they throw, and the judge asked for it smaller.
- 2 (slinger against the logs), 4 (jar behind the hero), 5 (the falls), 6 (the kingfisher): not taken, scenery of another part.

## For the lead

- The recorded runs of `neakPean` and `neakPeanCoop` change.
- `scenario-pheh` and `scenario-falseNaga` also differ from their fixtures with my changes to the sim taken back out (tried on a copy), so that is from other work.
- Tests failing at 02:37, none on my files: `neak-pean-rides` (the well raft now takes an oarsman too), `basin-rules`, `neak-pean-dress-temple`, `neak-pean-scenes-water`, `neak-pean` (`ed-hide-canoe` is 28 high, 36 wanted).
