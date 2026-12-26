# Sovanmacha, polished by hand (Neak Pean mermaid)

**No longer so (2026-12-26, evening): a boss keeps the painter's own pixels. These repairs are taken back and must not be laid again; see
"The sheet" in `../made-boss.md` and `own-maiden.jpg`.**

`polish-mermaid.jpg` shows ten pieces before and after, and four screens. Paths are under the game's `assets/`. The repairs are kept in
`../../touch/`. Every picture keeps its size, place and frames.

- `sprites/enemies/maiden.png`: her face was a flat patch with a smudged eye, her crown noise in white and red, her hands ended in gold and red
  crumbs, her bodice and tail were speckled. The cutter now sorts cloth, skin, hair, gold and line first and gives each a few planes, so silk is
  quiet and the scales lie in rows; 32 inks where there were 36, the brightest gold taken down. By hand, in 78 of the 80 poses: brow, eye with its
  white, lips and jaw, the crown in carved tiers, ears without red, fingers that part and end, collars alike through the idle, whole outlines.
  Slap 0 and 1 only have the new cut: they wait for `m-slap-d`.
- `sprites/enemies/packed/maiden.png`: packed again, 1498 x 364 as before.
- `sprites/fx/isleDeep.png`: the eye was a black dot or a bar and changed from frame to frame, crown and ears had red and white crumbs, the fist fell
  apart. One brow, eye and mouth in all four frames, the crown in tiers, a hand with fingers.
- `sprites/fx/maidenTurn.png`: no brow, no white in the eye, a blotched crown. The same face and crown as in `isleDeep`, hands cleared of gold crumbs.
- `sprites/fx/isleBreach.png`: nothing by hand. Built again: the piece of lake past the broken corner had stayed behind when the temple changed.

Looked at and left: `maidenBurst`, `-Ball`, `-Plop`, `-Gather`, `-Shed`, `-Ring`, `-Tell`, `-Veil`, `-Puddle`, `-Foam`, `-Jet`, `-Wave`, `-Swell`,
`-Column`, `-Smack` (the water is on order or with the water's artist) and `maidenCarp` (waits for `m-carp`).

When `m-slap-d` comes: cut slap 0 and 1 from it, run `np_maiden.py`, then `np_touch.py lay`, then pack.
