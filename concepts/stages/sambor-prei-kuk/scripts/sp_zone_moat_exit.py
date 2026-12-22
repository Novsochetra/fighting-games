"""The way out of the moat, where its scene hands over to the ravine's behind one near thing (`cutAt`):

    dress/mo-exit-tree.png     a great pale sralao that has grown up through a fallen stretch of the brick
                               enclosure: bare courses either side of it, its roots over them. The cut is up its
                               trunk's middle; its last rows go down behind the ground's own steps
    dress/mo-exit-crown-*.png  its crown, out of the top of the screen, in four breaths of the wind
    dress/mo-exit-roots.png    its roots on down the stone face under it

    ~/ComfyUI-Installs/ComfyUI/ComfyUI/.venv/bin/python3 sp_zone_moat_exit.py
"""
import numpy as np
from PIL import Image

from sp_zone_moat_arches import ends_shaded
from sp_zone_moat_lib import GAME, MOSS, brickwork, lit_field, own_palette, rgb, save, weathered

DRESS = GAME / 'dress'
# `FOOT` is the row of the ground it stands on, and `UNDER` what goes on down behind the ground's steps
WIDE, FOOT, UNDER, AXIS = 150, 130, 16, 75
TALL = FOOT + UNDER
BARK = ['#23343b', '#3c4a4c', '#5e5a50', '#8a7c66', '#b8a27e', '#dcc79a', '#f0e0b4']
SHADOW = '#1c2a34'
STRAW = ['#68683e', '#9c9652', '#bcaa60', '#dfd39d']


def shade(value):
    return rgb(BARK[int(np.clip(round(value), 0, len(BARK) - 1))])


def sides(y):
    """the trunk's two edges: straight up out of the screen, flaring into flat roots at its foot"""
    down = y / FOOT
    flare = max(0, (down - 0.52) / 0.48)
    lean = 2.2 * np.sin(y / 31 + 0.6)

    return AXIS - 13 - 2 * down - 21 * flare ** 2.6 + lean, AXIS + 13 + 2 * down + 27 * flare ** 3 + lean


def trunk(out):
    """furrows that follow the flare, so each becomes a fin of its foot; the sun down its left side"""
    rng = np.random.default_rng(8)
    scars = np.zeros((FOOT, WIDE))
    for _ in range(46):
        y, x, long = int(rng.integers(0, FOOT - 1)), int(rng.integers(44, 108)), int(rng.integers(2, 6))
        scars[y, x:x + long] = -1
        scars[y + 1, x:x + long] = 0.7

    for y in range(FOOT):
        left, right = sides(y)
        for x in range(round(left), round(right)):
            across = (x + 0.5 - left) / (right - left)
            wave = np.sin(across * 25 + 1.1 * np.sin(y / 17) + 0.5 * np.sin(y / 5.3))
            tone = 5.4 - 5 * across ** 0.8 if across < 0.9 else 1.6
            tone += -1.3 if wave < -0.75 else 0.8 if wave > 0.8 else 0
            tone += scars[y, x] - 1.4 * max(0, 1 - y / 40)
            out[y, x] = (*shade(tone), 255)


def root(out, points, thick):
    """from the foot out over the wall's bricks: lit along its top, its shadow on what it lies on"""
    path = [(x0 + (x1 - x0) * i / 14, y0 + (y1 - y0) * i / 14) for (x0, y0), (x1, y1) in zip(points, points[1:]) for i in range(14)]
    for shadow in (True, False):
        for i, (x, y) in enumerate(path):
            half = max(0.7, thick * (1 - i / len(path)) ** 0.7)
            for dy in range(-int(half + 0.5), int(half + 0.5) + 1 + 2 * shadow):
                for dx in range(-int(half * 0.6), int(half * 0.6) + 1):
                    row, column = round(y) + dy, round(x) + dx + shadow
                    if not (0 <= row < out.shape[0] and 0 <= column < out.shape[1]):
                        continue

                    if not shadow:
                        out[row, column] = (*shade(4.4 - 3.2 * (dy + half) / (2 * half + 0.5) - 0.8 * (dx > 0)), 255)
                    elif out[row, column, 3]:
                        out[row, column] = (*rgb(SHADOW), 255)


# how high the wall still stands, by column: it has come down in steps of whole courses, a tooth left here and there
STANDS = [
    (0, -99), (9, 0), (15, 6), (20, 0), (24, 24), (29, 42), (33, 60), (38, 66), (50, 72), (56, 66), (64, 72), (75, 60),
    (96, 54), (100, 48), (108, 54), (119, 36), (124, 30), (128, 12), (135, 0), (141, -99),
]


def wall():
    light = lit_field(WIDE, TALL, sun=(1.12, 0.1), foot=0.55)
    light[:, AXIS + 8:] *= np.linspace(0.55, 1, WIDE - AXIS - 8)[None]
    out = weathered(brickwork(light, seed=31, grey=0.08), seed=32, holes=0, moss=40, creepers=0, cracks=5)
    for (start, tall), (end, _) in zip(STANDS, [*STANDS[1:], (WIDE, 0)]):
        out[:max(0, FOOT - tall), start:end] = 0

    ends_shaded(out)

    return out


def tufts(out, spots, seed):
    rng = np.random.default_rng(seed)
    for x, foot, tall in spots:
        for blade in range(7):
            lean, long = rng.uniform(-0.7, 0.7), tall - int(rng.integers(0, 5))
            for i in range(long):
                row, column = foot - i, round(x + blade - 3 + lean * i * i / tall)
                if 0 <= row < out.shape[0] and 0 <= column < out.shape[1]:
                    out[row, column] = (*rgb(STRAW[min(3, 1 + i * 3 // long)] if i else MOSS[0]), 255)


LEAF = ['#3a4238', '#4c5038', '#626040', '#7a7044', '#948050', '#b0985a', '#c8b06c', '#e0cc8a']
# the crown is wider than what stands under it, and its middle is the trunk's
CROWN = (182, 52)


def crown(breath):
    """the underside of the dry crown the trees of the road have; clusters of it move a pixel with each breath"""
    whole = Image.open(DRESS / 'tree-tall-a.png').convert('RGBA').crop((0, 32, 176, 84))
    values = np.asarray(whole).astype(np.float64)
    out = np.zeros((CROWN[1], CROWN[0], 4))
    yy, xx = np.mgrid[0:values.shape[0], 0:values.shape[1]]
    wave = np.sin(xx / 9 + yy / 14 + breath * np.pi / 2) + np.sin(yy / 6 - xx / 17 + breath * np.pi / 2)
    shift = np.where(wave > 0.7, 1, 0) * (yy > 6)

    # its own thin trunk goes: the great one stands there
    values[44:, 72:92] = 0
    out[:, 3:179] = values[yy, np.clip(xx - shift, 0, values.shape[1] - 1)]

    return out


WALL_ROOTS = [
    ([(66, 78), (54, 74), (44, 80), (40, 94), (42, 110), (36, 122)], 2.6), ([(68, 92), (50, 98), (36, 104), (31, 116), (27, 134)], 3.6),
    ([(68, 108), (48, 116), (36, 131)], 3), ([(84, 82), (100, 78), (107, 86), (105, 100), (109, 112)], 2.4),
    ([(84, 96), (103, 98), (115, 106), (120, 118), (128, 134)], 3.8), ([(84, 110), (106, 118), (115, 131)], 3),
]
# (x, the row they stand on, how tall)
TUFTS = [(17, FOOT - 7, 8), (43, FOOT - 67, 11), (47, FOOT - 67, 8), (113, FOOT - 55, 10), (131, FOOT - 13, 8), (60, FOOT - 73, 6)]
# over the lip and down the face, from its middle: (points, how thick)
FACE_ROOTS = [
    ([(22, 0), (14, 5), (8, 12), (9, 24), (4, 38)], 2.6), ([(34, 0), (30, 8), (33, 20), (28, 34), (30, 47)], 2.8),
    ([(48, 0), (50, 9), (45, 19), (47, 30)], 2), ([(58, 0), (62, 10), (60, 24), (66, 36), (64, 52)], 3),
    ([(72, 0), (80, 6), (84, 16), (82, 28), (87, 41)], 2.4), ([(62, 16), (70, 24), (72, 34)], 1.4), ([(31, 24), (22, 32), (21, 44)], 1.4),
]


def limb(out, start, end, bend):
    """a bough up into the leaves, thinner as it goes"""
    for t in np.linspace(0, 1, 90):
        half = 5 - 3 * t
        x, y = start[0] + (end[0] - start[0]) * t, start[1] + (end[1] - start[1]) * t + bend * 4 * t * (1 - t)
        for dy in range(-round(half), round(half) + 1):
            row = round(y) + dy
            if 0 <= row < TALL:
                out[row, round(x)] = (*shade(3.4 - 1.5 * (dy + half) / half), 255)


def exit_tree():
    out = wall()
    limb(out, (AXIS - 8, 58), (AXIS - 50, 20), 5)
    limb(out, (AXIS + 8, 66), (AXIS + 56, 22), 7)
    for points, thick in WALL_ROOTS:
        root(out, points, thick)

    trunk(out)
    tufts(out, TUFTS, 4)

    return out


def face_roots():
    out = np.zeros((54, 94, 4))
    for points, thick in FACE_ROOTS:
        root(out, points, thick)

    return out


if __name__ == '__main__':
    PALETTE = own_palette([*BARK, SHADOW, *STRAW])
    save(exit_tree(), 'mo-exit-tree', PALETTE)
    save(face_roots(), 'mo-exit-roots', PALETTE)
    LEAVES = np.array([rgb(tone) for tone in LEAF], np.float64)
    for BREATH in range(4):
        save(crown(BREATH), f'mo-exit-crown-{BREATH}', LEAVES)
