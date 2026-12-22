"""What tells one split face of the Laterite Cut from the next: a drain with its dark stain, moss that has come
down from the rim in a streak, a slab split half off that leans from the rock. Rows are the screen's, columns
the face's own."""
import numpy as np

from pd_fx_tools import wavy
from pd_zone_cut_sawn import FOOT, SAWN
from pd_zone_cut_stone import LEAF

SEEP = np.array((44, 24, 22), float)
SLIME = [(58, 66, 34), (92, 100, 46)]


def drained(pixels, spot, long, seed):
    """An old drain's mouth `(column, row)`, square and low, a lit sill under it, and the stain below it that
    widens as it goes down."""
    x, row = spot
    rng = np.random.default_rng(seed)
    pixels[row:row + 4, x - 3:x + 3, :3] = SAWN[0]
    pixels[row + 3, x - 2:x + 2, :3] = SAWN[1]
    pixels[row - 1, x - 4:x + 4, :3] = SAWN[1]
    pixels[row + 4, x - 4:x + 4, :3] = SAWN[5]
    pixels[row:row + 4, x - 4, :3] = SAWN[4]
    for down in range(long):
        half = 1.5 + down / long * 2.5
        for column in range(int(x - half), int(x + half) + 1):
            if row + 5 + down < FOOT and pixels[row + 5 + down, column, 3] and rng.random() < 0.94:
                share = 0.62 * (1 - down / long * 0.6)
                pixels[row + 5 + down, column, :3] += (SEEP - pixels[row + 5 + down, column, :3]) * share
    pixels[row + 5:row + 11, x - 1:x + 1, :3] = SLIME[0]
    pixels[row + 5:row + 8, x - 1, :3] = SLIME[1]


def streaked_green(pixels, box, seed):
    """Moss down the face from the rim in strands, longest in the middle of `(left, top, wide, long)`."""
    left, top, wide, long = box
    rng = np.random.default_rng(seed)
    lie = wavy((8, wide), 4, 8, seed)[0]
    for i in range(wide):
        side = 1 - abs((i + 0.5) / wide * 2 - 1)
        reach = round(long * (0.2 + 0.8 * side) * (0.75 + lie[i] * 0.35))
        for down in range(max(reach, 1)):
            if rng.random() < 0.96 - down / long * 0.35 and pixels[top + down, left + i, 3]:
                tone = 3 - (down > reach * 0.35) - (down > reach * 0.75) - int(rng.random() < 0.2)
                pixels[top + down, left + i, :3] = LEAF[max(tone, 0)]


def split_slab(pixels, box, lean):
    """A slab `(left, top, wide, tall)` split off the face and leaning out at its head: the dark of the gap
    behind it, its broken head lit, its own face a tone over the rock's, one rubble chock under it."""
    left, top, wide, tall = box
    rng = np.random.default_rng(left + top)
    ragged = np.repeat(rng.integers(0, 3, wide // 3 + 1), 3)[:wide]
    for down in range(tall):
        out = round(lean * (1 - down / tall))
        row = top + down
        pixels[row, left - 3 + out:left + out, :3] = SAWN[0]
        for i in range(wide):
            if down < ragged[i]:
                pixels[row, left + out + i, :3] = SAWN[0]
                continue
            tone = 5 if down == ragged[i] else 4 if i < 2 else 1 if i > wide - 3 else 3
            tone -= int(1 < i < wide - 3 and (down + i // 5) % 6 == 5 and rng.random() < 0.7)
            pixels[row, left + out + i, :3] = SAWN[tone]
        pixels[row, left + out + wide, :3] = SAWN[0]
    pixels[top + tall:top + tall + 2, left - 1:left + wide + 1, :3] = SAWN[0]
    pixels[top + tall - 1, left + 1:left + wide // 2, :3] = SAWN[5]


def cuts(pixels, spots):
    """Upright saw cuts begun and left, `(column, row, long)`, each its own length, lit on the right."""
    for x, row, long in spots:
        pixels[row:row + long, x, :3] = SAWN[0]
        pixels[row + 1:row + long - 1, x + 1, :3] = SAWN[4]
