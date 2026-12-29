"""Drip stone that hangs on the wall of the fall: shelves and bowls with their undersides in points, the
shade they throw, and the water let down from a lip."""
import numpy as np

WATER = [(0xa8, 0xe6, 0xda), (0x68, 0xb0, 0xb0)]
LIP = [(0xe0, 0xde, 0xb4), (0xb4, 0xbc, 0x9c), (0x82, 0x9c, 0x8a), (0x54, 0x7c, 0x78), (0x30, 0x58, 0x5e)]


def drips(wide, longest, seed):
    """How far down each column of an underside hangs: points of two sizes, none in a straight row."""
    ran = np.random.default_rng(seed)
    hangs = np.full(wide, 2.0)
    for middle in range(3, wide - 2, 5):
        long, thick = ran.uniform(0.25, 1) * longest, ran.uniform(2.2, 4.2)
        hangs = np.maximum(hangs, long * (1 - np.abs(np.arange(wide) - middle - ran.uniform(-1, 1)) / thick))
    ends = np.minimum(np.arange(wide), np.arange(wide)[::-1])

    return np.minimum(hangs, 2 + ends * 1.4).astype(int)


def ledge(picture, left, right, row, seed, longest=10):
    """A shelf of drip stone let out of the wall, with its shade under it."""
    hangs = drips(right - left, longest, seed)
    for i, hang in enumerate(hangs):
        x = left + i
        shade = picture[row:row + hang + 7, x, :3]
        shade[:] = (shade * 0.56).astype(np.uint8)
        for y in range(hang):
            picture[row + y, x, :3] = LIP[min(4, int(y / max(hang, 5) * 5) + (i % 5 == 4))]
        picture[row + hang - 1, x, :3] = LIP[4]


def hung_off(part, seed, longest=9):
    """A bowl off its own ground: its foot ends in points, for it hangs on the wall here."""
    part = part.copy()
    cut = longest - drips(part.shape[1], longest, seed).clip(0, longest)
    for x, gone in enumerate(cut):
        if gone:
            part[-gone:, x] = 0

    return part


def shade_of(picture, part, left, foot):
    """The wall in the shade of what hangs before it: its own shape, let down and to the right."""
    top = foot - part.shape[0] + 5
    under = picture[top:foot + 5, left + 3:left + 3 + part.shape[1], :3]
    under[part[..., 3] > 0] = (under[part[..., 3] > 0] * 0.56).astype(np.uint8)


def spill(picture, x, top, foot):
    """Water let down from a bowl's lip: three columns, broken where it falls fast."""
    for y in range(top, foot):
        # it breaks into drops over its last third, so it ends nowhere on the wall
        torn = (y - top) / (foot - top) > 0.66
        if (y * 7) % 23 < (8 if torn else 19):
            picture[y, x, :3] = WATER[0]
        if (y * 5) % 17 < 9 and not torn:
            picture[y, x + 1, :3] = WATER[1]
