# Made: scenery of the gallery, the yard, the heart and the sanctuary

26 pictures in `assets/backdrops/banteay-chhmar/`, all 216 tall, one picture pixel a world pixel. Written by
`scripts/bc_layers_temple.py [skies] [gallery] [yard] [heart] [sanctuary] [fronts]` (one minute for all), out of
`bc_layers_temple_*.py`. Data: `src/data/backdrops/banteay-chhmar-scene-{gallery,yard,heart,sanctuary}.js` over the helpers of
`banteay-chhmar-temple-planes.js`. Test: `test/unit/data/banteay-chhmar-scenes-temple.test.js`.

| Zone      | Planes (parallax, width)                                                                               |
| --------- | ------------------------------------------------------------------------------------------------------ |
| gallery   | sky .03 448; clouds .05 620; far .12 600; mid .35 980; court .65 1480; **wall 1 1856**; front 1.2 2424 |
| yard      | sky .03 448; clouds .05 600; far .1 500; heap .17 564; mid .4 700; near .7 930; front 1.2 1330         |
| heart     | sky .03 448; clouds .05 600; far .12 540; mid .35 790; near .65 1130; front 1.15 1680                  |
| sanctuary | `sanct-`: sky .03 448; clouds .05 560; far .12 470; towers .35 580; **temple 1 720**; front 1.15 1010  |

Names are `<zone>-<plane>` (`sanct-` for the sanctuary). Clouds drift and come round. Trees have `stir`, lamps `lights`, water `ripple`.
No scene has a `grade`: the eclipse's own light stands in its place, and its shade is not painted in.

## Places others need (offset from the zone's left wall, row of the screen; row = 184 - rise)

- **Bays for the stone soldiers** in the relief wall, plain ground in a thin frame, 32 w by 44 h, given as left edge and floor row:
  (128, 152), (272, 152), (592, 104), (672, 152), (880, 152), (1128, 152). Also `BAYS` in `bc_layers_temple_registers.py`.
- **Many-armed panel**: a round, middle x 1024, 128 wide, foot row 151, whole. Please keep covers off x 955 to 1095: the crates of
  `at(66)` stand before its lower right; `at(70)` would put them by the bay at 1128.
- **The empty hollow** in the lintel over the sanctuary's door: x 207, row 87 (`bc_layers_temple_sanctuary.py`). Painted for the first
  boss; the Hive Titan does not use it.
- **Sanctuary**: door lit from inside at x 207, rows 100 to 144; face towers with their faces at about (46, 78) and (303, 78).
- **Sunken bay and breaches** in the wall, open to the court and the sky: x 62 to 150 (over row 88), 344 to 476 (over about row 128), 748 to 852 (over
  row 96), and all from 1300 on.
- **Join with the moat**: the wall starts at x -320 with corner stones and a stepped top; the water gate's doorway stands at x -288 to -210,
  its sill on row 152. The moat's far wall may show left of it.

## For the dressing

These already stand in the scenery, so set them only where the picture behind is empty, or they show twice on one screen: the giant fig with its face
tower (`heart-mid`, on the screen for offsets 200 to 900), a propped doorway (`heart-mid`, offsets 700 to 1150), the tagged stacks and the
covered stack (`yard-near`), sheer-legs and a thatched shed (`yard-mid`).

## Sources

Reliefs: `wall-army`, `-army-b`, `-boats`, `-daily`, `-lokesvara`. Others: `gallery-mid`, `yard-far`, `yard-mid`, `heap-far`, `heap-mid`,
`basin-pillars-r2`, `sanct-skyline`, `reahu-lintel-r2`, `face-tower`. ChatGPT (copies in `chatgpt/`): `far-temple`, `drowned-gate`, `great-fig`,
`gallery-vault`, `fallen-bay`, `stone-rows`, `front-plants`, `clouds`. The rest is drawn by code: skies, wall blocks, pilasters, growth, lamps, cranes.

A way that paid: tones parted at **fixed lights** (`by_light`), not by even shares of the picture. Shares break calm faces and flat stone into specks.

## Weak

- `sanct-far` is drawn by code and plain; it is mostly behind the towers and the amber band.
- The mid plane's bushes, the heaps in the yard and the cranes are simpler than the painted pieces beside them.
- The stand-in pictures `stand-{gallery,yard,heart,sanctuary}-*.png` are no longer named by these four zones and can go.
- On both rides these skies show left of the shaft and join it well; the shafts themselves were still stand-ins when looked at.
