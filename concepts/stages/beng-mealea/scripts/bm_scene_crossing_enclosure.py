"""The temple's own wall along its foot, on the far shore's strip between the mist it stands in and the trees before
it: long low lengths of it with a coping, broken down in steps, a small gate house in the one that is left whole, and
young trees that look over it. Pale and cool, it lies in the air of the distance."""
import numpy as np

from bm_kit_matter import noise
from bm_scene_crossing_crowns import leaves
from bm_scene_crossing_parts import SCREEN, aired, lay
from bm_scene_crossing_tower import gable, in_stone, lay_row

AIR, SHARE = (178, 208, 196), 0.4
# the wall's top row and the last one that is drawn, behind the trees' heads
TOP, FOOT = 112, 128
# its lengths: (from, to, how many rows it has lost at each end), and what lies in the gaps: (left, wide, first row)
LENGTHS = ((366, 397, 5, 2), (405, 433, 0, 3), (443, 545, 2, 0), (556, 588, 3, 5), (600, 640, 5, 0))
FALLEN = ((399, 4, 119), (435, 5, 118), (440, 3, 120), (547, 6, 117), (590, 5, 118), (595, 4, 120))
# the gate house in it: its middle, half its width, its first row
HOUSE = (484, 10, 106)
# (middle, top row, width, height, how big its heads of leaves) of the young trees behind it
YOUNG = ((388, 106, 24, 18, 4.4), (424, 108, 20, 16, 4), (456, 107, 26, 18, 4.4), (560, 104, 26, 20, 4.6), (606, 107, 22, 16, 4))


def length(tones, spot, seed):
    """One: the coping in the sun, the shade under it, the face with a joint here and there."""
    left, right, lost, over = spot
    step = noise((right - left, 2), (6, 2), seed)[0]
    for x in range(left, right):
        inward = min((x - left) // 4, 9), min((right - 1 - x) // 4, 9)
        down = max(0, lost - inward[0] * 2, over - inward[1] * 2)
        first = TOP + down
        whole = down == 0
        tones[first:FOOT, x] = 5.0 if step[x - left] < 0.2 else 5.5
        tones[first, x] = 7.0
        if whole:
            tones[first + 1, x], tones[first + 2, x] = 5.5, 3.5

        if (x * 7 + seed) % 11 == 0:
            tones[first + 3 * whole + 1:FOOT, x] = 4.0

        if x == right - 1:
            tones[first + 1:FOOT, x] = 3.5


def house(tones):
    """Two steps of roof under a gable, its door open and dark."""
    middle, half, top = HOUSE
    tones[top + 4:FOOT, middle - half:middle + 3] = 6.0
    tones[top + 4:FOOT, middle + 3:middle + half + 1] = 4.0
    for row, wide in ((top, half - 5), (top + 1, half - 4), (top + 4, half + 1), (top + 5, half + 1)):
        lay_row(tones, row, middle - wide, middle + wide + 1, 7.0 if row in (top, top + 4) else 5.0, 3.5, middle)

    for row in (top + 2, top + 3):
        lay_row(tones, row, middle - half + 4, middle + half - 3, 5.5, 3.0, middle)

    gable(tones, middle, top + 5, 4, 6)
    tones[top + 11:FOOT, middle - 1:middle + 2] = 2.0


def enclosure(canvas):
    for i, (middle, top, wide, tall, size) in enumerate(YOUNG):
        tree = aired(leaves(wide, tall, 510 + i * 3, 'moss', size=size), 0.62, AIR)
        lay(canvas, tree, middle - tree.width // 2, top + tree.height - 1)

    tones = np.full((SCREEN[1], canvas.width), np.nan)
    for i, spot in enumerate(LENGTHS):
        length(tones, spot, 31 + i)

    for left, wide, row in FALLEN:
        tones[row:FOOT, left:left + wide] = 4.5
        tones[row, left:left + wide] = 6.5

    house(tones)
    canvas.alpha_composite(aired(in_stone(tones), SHARE, AIR))

    return canvas
