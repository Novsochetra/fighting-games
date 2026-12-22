"""The Dry Forest's ground made blocky: big laterite masses set into its cobbled faces, the broken
lips that overhang each step with teeth, roots and tongues of dry grass under them, humps that lift
its long top runs, and teeth for undersides (what holds up the tunnel: sp_zone_forest_pillars.py).

    dress/fo-mass-a..l     set into a face: [x, 'fo-mass-a', -(height + 6)] puts its top 6 under the walk line
    dress/fo-lip-r-a, -b   at a step down to the right, its row 5 on the upper walk line; -l- to the left
    dress/fo-hump-a..c     its row 7 on the walk line
    dress/fo-teeth-a, -b   under an underside, its top 3 rows in it

    ~/ComfyUI-Installs/ComfyUI/ComfyUI/.venv/bin/python3 sp_zone_forest_masses.py
"""
import numpy as np

from sp_zone_forest_ink import LIT, ROOT, TEAL, blade, canvas, chances, outlined, put, saved, stroke, wavy
from sp_zone_forest_stones import LATERITE, SHADE, lit_rim, mass, stone

MASSES = {
    'a': (56, 34, 1), 'b': (40, 26, 2), 'c': (64, 46, 3), 'd': (30, 20, 4), 'e': (48, 40, 5),
    # one low and long, one of a single great stone and its chips, so no deck shows the same pair twice
    'f': (44, 17, 9), 'g': (24, 20, 13),
    # for the dead tree's bank, so no screen shows the creek's stones a second time, and for the camp's flat
    'h': (64, 46, 27), 'i': (40, 26, 43), 'j': (54, 34, 58), 'k': (54, 34, 61),
    # one worn grey stone by itself, for the creek deck's middle
    'l': (28, 17, 74),
}


def tooth(array, x, top, length, chance):
    """a broken stone hanging point down, lit on its left"""
    width = chance.randint(3, 5)
    for i in range(length):
        reach = max(0, round(width * (1 - i / length)))
        for dx in range(reach):
            tone = LATERITE[2] if dx == 0 else (SHADE[0] if dx == reach - 1 else LATERITE[4])
            put(array, x + dx, top + i, tone)


def root(array, x, top, length, chance):
    points = wavy((x, top), length, chance)
    stroke(array, points, ROOT[2])
    stroke(array, [(px - 1, py) for px, py in points[: length // 2]], ROOT[0], chance, 0.5)
    put(array, points[-1][0], points[-1][1] + 1, ROOT[3])


def bottom_at(array, x):
    """the row just under the lowest solid pixel of a column"""
    solid = np.nonzero(array[:, min(max(0, x), array.shape[1] - 1), 3])[0]

    return int(solid[-1]) + 1 if solid.size else 0


def underside(array, start, end, chance, long=1.0):
    """what hangs under an overhang: teeth, roots and grass, longest toward its open end"""
    x = start
    while x < end:
        share = (x - start) / max(1, end - start)
        top = bottom_at(array, x + 1) - 1
        pick = chance.random()
        if pick < 0.45:
            tooth(array, x, top, round(chance.randint(3, 8) * (0.6 + share * long)), chance)
            x += chance.randint(3, 6)
        elif pick < 0.75:
            root(array, x, top, round(chance.randint(6, 13) * (0.5 + share * long)), chance)
            x += chance.randint(2, 4)
        else:
            for dx in range(chance.randint(2, 3)):
                blade(array, x + dx, top, chance.randint(4, 8), chance, down=True)

            x += chance.randint(3, 5)


def grassed(array, start, end, base, chance, thick=0.5):
    for x in range(start, end):
        if chance.random() < thick:
            blade(array, x, base, chance.randint(2, 5), chance)


def lip(seed, width=36, height=30):
    """an overhang where the ground steps down to the right: its row 5 is the walk line"""
    chance = chances(seed)
    array = canvas(width, height)
    slab = mass(width - 4, 10, chance, grey=0.2, low=8, high=10)
    array[5:5 + slab.shape[0], 0:slab.shape[1]] = slab
    lit_rim(array, LIT[0])
    underside(array, width // 3, width - 6, chance)
    grassed(array, 2, width - 8, 5, chance)

    return outlined(array, TEAL[5], sides=((1, 0), (0, 1)))


def hump(seed, width):
    """a block of the ground standing a little proud of its run, grass at its foot and on its top"""
    chance = chances(seed)
    array = canvas(width, 16)
    stone(array, (1, 4), (width - 2, 9), chance, LATERITE if seed % 2 else LATERITE[:1] + LATERITE[2:] + ['4a322f'])
    if width > 24:
        stone(array, (width // 2 + 2, 7), (width // 2 - 4, 7), chance)

    outlined(array, TEAL[5])
    lit_rim(array, LIT[0])
    grassed(array, 0, 4, 12, chance, 0.9)
    grassed(array, width - 4, width, 12, chance, 0.9)
    grassed(array, 3, width - 3, 4, chance, 0.25)

    return array


def teeth(seed, width):
    chance = chances(seed)
    array = canvas(width, 16)
    slab = mass(width - 2, 7, chance, grey=0.3, low=5, high=6)
    array[0:slab.shape[0], 0:slab.shape[1]] = slab
    underside(array, 2, width - 4, chance, long=0.4)

    return array


def toothed(array, seed, long=10):
    """its left end let into the cobbles beside it: a stone of its lower course runs on past the upper, which has
    lost its corner, so the two never end on one upright line"""
    height, width = array.shape[:2]
    out = canvas(width + long, height)
    out[:, long:] = array
    for y in range(7):
        out[y, long:long + 8 - y] = 0

    low = height // 2 + 1
    stone(out, (1, low), (long + 9, height - low - 3), chances(seed), LATERITE)

    return outlined(out, TEAL[5])


def mirrored(array):
    return np.ascontiguousarray(array[:, ::-1])


if __name__ == '__main__':
    for name, (width, height, seed) in MASSES.items():
        laid = mass(width, height, chances(seed * 7))
        saved(lit_rim(toothed(laid, 5) if name == 'j' else laid), f'dress/fo-mass-{name}.png')
    for name, seed, width in (('a', 11, 36), ('b', 12, 28)):
        saved(lip(seed, width), f'dress/fo-lip-r-{name}.png')
        saved(mirrored(lip(seed + 10, width)), f'dress/fo-lip-l-{name}.png')
    for name, seed, width in (('a', 21, 30), ('b', 22, 22), ('c', 23, 38)):
        saved(hump(seed, width), f'dress/fo-hump-{name}.png')
    saved(teeth(41, 48), 'dress/fo-teeth-a.png')
    saved(teeth(42, 34), 'dress/fo-teeth-b.png')
