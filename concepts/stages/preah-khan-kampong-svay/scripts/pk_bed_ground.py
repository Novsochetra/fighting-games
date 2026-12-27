"""The floods of the baray's bed in the order they lie, and the shells in them: the kit's `fill-`, 512 x 160."""
import numpy as np

from pk_bed_fill import CLODS, HEIGHT, PLATES, SECTION, SHELLS, WIDTH, Flood, cleaned, closed_up, lay_flood, lay_whole, levelled, set_in, thing
from pk_bed_quilt import Quilt
from pk_bed_sheet import mud, painted, shelly
from pk_sheet import cut

# the two floods that keep shells: ((how brown and how dim the mud, its row, its sway), where the painting goes in whole)
SHELLY = [
    (((1, 1), 186, 7), [((8, 88), 30, False), ((10, 58), 196, True), ((46, 90), 300, False), ((4, 62), 412, False)]),
    (((0.35, 0.97), 241, 5), [((44, 88), 120, True), ((8, 60), 352, False)]),
]
# shells alone in the mud: (which, column, world row, brightness)
FOSSILS = [(3, 148, 226, 0.9), (0, 262, 166, 0.88), (1, 74, 160, 0.86), (2, 396, 174, 0.9), (3, 470, 286, 0.86), (2, 330, 232, 0.9), (2, 214, 290, 0.86)]


def floods():
    """From the foot of a deep wall up to the road's own height. World rows; the road is row 184."""
    brown, pale, dusty = (cleaned(mud(painted(), *how)) for how in ((1, 1), (0.35, 0.97), (0.65, 0.95)))
    low = {'sway': 3, 'spans': (36, 70)}

    return [
        Flood(levelled(cut(dusty, PLATES)), 172, 1, **low),
        Flood(levelled(cut(dusty, PLATES)), 161, 1, **low),
        Flood(unshaded(cut(dusty, CLODS)), 142, 3),
        Flood(levelled(cut(pale, PLATES)), 289, 4, **low),
        Flood(levelled(cut(pale, PLATES)), 278, 4, **low),
        Flood(unshaded(cut(pale, SECTION)), 241, 5),
        Flood(levelled(cut(brown, PLATES)), 230, 6, **low),
        Flood(levelled(cut(brown, PLATES)), 220, 6, **low),
        Flood(unshaded(cut(brown, SECTION)), 186, 7),
    ]


def unshaded(section, rows=6):
    """A flood without the dusk its crust threw on its first rows, which would rule a line right along the wall."""
    return np.concatenate([levelled(section[:rows + 3], share=1)[:rows], section[rows:]])


def ground(random):
    quilt = Quilt(WIDTH, HEIGHT)
    for flood in floods():
        lay_flood(quilt, flood, random)
    for (how, y, phase), places in SHELLY:
        lay_whole(quilt, Flood(unshaded(cut(mud(painted(), *how), SECTION)), y, phase), places)
    for which, x, y, dim in FOSSILS:
        set_in(quilt, thing(shelly(painted(calm=False)), SHELLS[which]), x, y, dim)
    closed_up(quilt, levelled(cut(cleaned(mud(painted(), 0.6, 0.95)), PLATES)), random)

    return quilt
