"""What hangs and sleeps along the fall, on its bare rock: roots off the shelves, the bats he startles,
pale veils of stone over the slate."""
import numpy as np

from pb_kit_cave_matter import on_ramps
from pb_rides_draw import ROOT, set_on, stamp
from pb_rides_fall_hollows import hollows
from pb_rides_fall_wall import SIZE
from pb_rides_hoist_dressing import droppings, veils
from pb_rides_roost import colonies, drawn
from pb_rides_roots import FAR, roots
from pb_rides_shaft import shifted

# colonies: from column, to column, first row, how many ranks deep, whether they are the small far ones
COLONIES = ((236, 284, 522, 6, False), (300, 366, 470, 9, True), (346, 384, 598, 5, False), (228, 300, 622, 8, True), (120, 190, 560, 5, False),
            (430, 500, 520, 5, False), (452, 520, 700, 6, False), (96, 160, 742, 5, False), (300, 356, 716, 8, True), (222, 262, 706, 5, False))
# they come out from under the cave's own wall and from under the last of the folds, never out of the
# middle of a face, so where a root begins is hidden
BACK_ROOTS = ((262, 60, 2.8, 0.005, 150, 3),)
NEAR_ROOTS = ((206, 54, 4, -0.01, 210, 31), (392, 58, 4.4, 0.012, 170, 52), (110, 60, 3, 0.02, 110, 71), (520, 60, 3.4, -0.02, 130, 90))
UNDER_FOLDS = ((184, 556, 3.6, -0.02, 170, 66), (424, 560, 4.2, 0.015, 190, 24), (330, 566, 2.4, 0.0, 120, 85), (60, 590, 3.2, 0.02, 150, 14))
VEILS = ((206, 16, 110), (404, 18, 130), (300, 13, 70), (90, 20, 100), (524, 20, 90))


def from_under(hung, over):
    """Roots that come out from under other rock: hidden by it, and in its shade for their first rows."""
    depth = np.stack([shifted(over, 0, step) for step in (2, 5, 9, 14)]).sum(0)
    hung[..., :3] = (hung[..., :3] * (1 - 0.17 * depth)[..., None]).astype(np.uint8)
    hung = on_ramps(hung, [ROOT, FAR])
    hung[over] = 0

    return hung


def dressed(picture, marks):
    picture = hollows(np.asarray(picture).copy())
    bats = colonies(np.random.default_rng(177), COLONIES)
    set_on(picture, veils(SIZE, VEILS, marks['lime'], 19), 0, 0)
    stamp(picture, droppings(SIZE, bats, 15), 0, 0)
    for spots, plane, over in ((BACK_ROOTS, 'far', marks['cave']), (NEAR_ROOTS, 'near', marks['cave']), (UNDER_FOLDS, 'near', marks['lime'])):
        set_on(picture, from_under(roots(SIZE, spots, plane), over), 0, 0)
    # half of them are gone up already by the time he is there
    stamp(picture, drawn(SIZE, bats[::2], marks['light'], 0.7, 60), 0, 0)

    return picture
