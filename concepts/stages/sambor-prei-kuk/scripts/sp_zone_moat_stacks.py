"""Two of the Moat's covers and its brick heap, drawn pixel by pixel in the grain of its stones, lit from the upper
left and teal at the lower right (`sp_covers.py` takes the covers from here):

    dugouts()     two short canoes keel up, the lower one on its blocks, the upper one on chocks, roped
    laterite()    three courses of the raiders' cut laterite, a shovel left against them
    bricks()      a heap of the court wall's own bricks
    stump()       the ferry's low stump once more, farther off and sunk deeper, for the road in

    ~/ComfyUI-Installs/ComfyUI/ComfyUI/.venv/bin/python3 sp_zone_moat_stacks.py     lays those four in place
"""
import numpy as np
from PIL import Image

from sp_art import GAME
from sp_dress_kit import grounded, save, trimmed
from sp_mason import rgb

WOOD = ['#1c2f3a', '#2c4046', '#474744', '#664c3c', '#876243', '#aa8051', '#cba268', '#eacb94']
STONE = ['#22343c', '#38303a', '#583234', '#793f36', '#99513f', '#b46a4e', '#cd8c69', '#e4b48e']
CLAY = ['#24363e', '#40343c', '#693d38', '#8c4c3a', '#ac6240', '#c87c50', '#dd9e70', '#f0c49a']
ROPE = ['#7a6444', '#b89a62', '#e2cc94']
IRON = ['#33474f', '#55656a', '#808c88', '#b2bab0']


def put(out, x, y, tone):
    if 0 <= y < out.shape[0] and 0 <= x < out.shape[1]:
        out[y, x] = (*rgb(tone), 255)


def picture(out):
    return trimmed(Image.fromarray(out.round().astype(np.uint8), 'RGBA'))


def strakes(rng, long):
    """the grain of four planks: short dashes a step lighter or darker than the plank"""
    grain = np.zeros((4, long))
    for plank in grain:
        x = 0
        while x < long:
            run = int(rng.integers(3, 12))
            plank[x:x + run] = rng.choice([-1, 0, 0, 0, 1])
            x += run

    return grain


def hull(out, at, size, seed, rise=0):
    (left, foot), (long, tall) = at, size
    rng = np.random.default_rng(seed)
    grain = strakes(rng, long)
    for x in range(long):
        along = (x + 0.5) / long
        end = abs(2 * along - 1)
        top = round((tall - 4) * end ** 5 + 0.8 * end)
        base = foot - round(rise * along)
        for y in range(top, tall):
            down = (y - top) / max(1, tall - 1 - top)
            plank = min(3, int(down * 4))
            seam = y > top + 1 and plank != min(3, int((y - 1 - top) / max(1, tall - 1 - top) * 4))
            step = 6.1 - 3.4 * down - 2.6 * max(0, along - 0.55) + grain[plank, x]
            step = 7 if y == top and along < 0.72 and x % 13 > 1 else step - 2 if seam else step
            put(out, left + x, base - tall + 1 + y, WOOD[int(np.clip(round(step), 1, 7))])

        put(out, left + x, base + 1, WOOD[0])


def lashing(out, x, rows, lean=2):
    """two turns of rope down over both hulls"""
    top, bottom = rows
    for turn in (0, 3):
        for y in range(top, bottom):
            across = x + turn + round(lean * np.sin(np.pi * (y - top) / (bottom - top)))
            if out[y, across, 3]:
                put(out, across, y, ROPE[2 if (y + turn) % 3 else 1])
                put(out, across + 1, y, ROPE[0])


def chock(out, x, y, size, tones):
    wide, tall = size
    for dy in range(tall):
        for dx in range(wide):
            put(out, x + dx, y + dy, tones[3 if dy == 0 else 1 if dx == wide - 1 or dy == tall - 1 else 2])


def dugouts():
    out = np.zeros((44, 64, 4))
    # nobody is seen through between them, nor under them
    for y in range(18, 26):
        for x in range(11 + abs(y - 21), 54 - abs(y - 21)):
            put(out, x, y, WOOD[0] if (x * 5 + y * 3) % 11 else WOOD[1])

    for y in range(36, 42):
        for x in range(12, 53):
            put(out, x, y, WOOD[0] if y < 40 or (x * 7) % 5 else WOOD[1])

    chock(out, 13, 37, (11, 6), STONE[1:5])
    chock(out, 42, 37, (11, 6), STONE[1:5])
    hull(out, (1, 36), (61, 15), 5)
    for x, y, tall in ((14, 20, 2), (44, 18, 4)):
        chock(out, x, y, (8, tall), WOOD[2:6])

    hull(out, (3, 19), (57, 15), 9, rise=2)
    lashing(out, 20, (5, 34))
    lashing(out, 45, (4, 34))

    return picture(out)


BLOCKS = [[(1, 20), (22, 14)], [(0, 13), (14, 22)], [(2, 19), (22, 15)]]
HIGH = 13


def block(out, box, rng):
    """porous: small pits with a lit lower lip, its arris worn round, teal creeping in from the lower right"""
    left, top, long = box
    for y in range(HIGH):
        for x in range(long):
            corner = (x in (0, long - 1)) and (y in (0, HIGH - 1))
            if corner:
                continue

            step = 5.0 - 1.5 * y / HIGH - 1.1 * x / long
            step += 1.7 if y == 0 else 0.8 if y == 1 or x == 0 else 0
            shade = (x - long + 5) + (y - HIGH + 4)
            step = step - 1.6 if x == long - 1 or y == HIGH - 1 else step
            tone = 1 if shade > 5 else 2 if shade > 3 else int(np.clip(round(step), 2, 7))
            put(out, left + x, top + y, STONE[tone])

    for _ in range(long // 3):
        x, y, wide = left + int(rng.integers(2, long - 4)), top + int(rng.integers(3, HIGH - 3)), int(rng.integers(1, 4))
        for dx in range(wide):
            put(out, x + dx, y, STONE[2])
            put(out, x + dx, y + 1, STONE[5 if y < top + 7 else 4])


def shovel(out):
    """leaned blade down, its shade on the blocks to its right"""
    for y in range(0, 32):
        x = 16 + y * 9 // 31
        if out[y, min(x + 4, 38), 3]:
            put(out, x + 3, y, STONE[1])
            put(out, x + 4, y, STONE[2])

        for dx, tone in enumerate(('#ecd6a4', '#c8a470', '#8a6a48')):
            put(out, x + dx, y, tone if y % 9 != 6 else '#b08c5c')

    for dx in range(-2, 6):
        put(out, 16 + dx, 0, '#ecd6a4' if dx < 4 else '#c8a470')
        put(out, 16 + dx, 1, '#8a6a48')

    wide = [4, 6, 8, 8, 8, 8, 8, 7, 6, 4, 2]
    for i, across in enumerate(wide):
        left = 27 - across // 2 + i // 4
        for dx in range(across + 2):
            tone = STONE[0] if dx >= across else IRON[3 if dx == 0 or i == 0 else 1 if dx > across * 0.65 else 2]
            put(out, left + dx, 32 + i, tone)

    for x, y in ((25, 38), (26, 39), (28, 36)):
        put(out, x, y, '#8c6448')


def laterite():
    rng = np.random.default_rng(3)
    out = np.zeros((44, 40, 4))
    out[6:42, 3:36] = (*rgb(STONE[0]), 255)
    for i, course in enumerate(BLOCKS):
        for left, long in course:
            block(out, (left, 4 + i * HIGH, long), rng)

    # moss on the top course, which has lain there a season
    for x, y in ((3, 4), (4, 4), (5, 4), (6, 5), (4, 5), (28, 4), (29, 4), (30, 5), (31, 4)):
        put(out, x, y, '#8e8c50' if y == 4 else '#5e6640')

    shovel(out)

    return picture(out)


# brick by brick, back to front: x, row of its foot, length, how lit
HEAP = [
    (13, 9, 9, 6), (8, 13, 10, 6), (19, 13, 9, 5), (5, 17, 9, 6), (15, 17, 10, 5), (26, 17, 8, 4),
    (1, 21, 9, 6), (11, 21, 9, 5), (21, 21, 10, 5), (32, 21, 7, 3),
]


def bricks():
    out = np.zeros((23, 40, 4))
    for x, foot, long, lit in HEAP:
        for y in range(4):
            for dx in range(long):
                edge = 1 if y == 0 else -2 if y == 3 or dx == long - 1 else 0
                put(out, x + dx, foot - 3 + y, CLAY[int(np.clip(lit + edge - (dx > long * 0.7), 1, 7))])

            put(out, x + long, foot - 3 + y, CLAY[0])

        for dx in range(long + 1):
            put(out, x + dx, foot + 1, CLAY[0])

    # one broken across, one fallen off
    for x, y, tone in ((17, 10, 1), (18, 11, 1), (30, 14, 2), (6, 14, 2)):
        put(out, x, y, CLAY[tone])

    return picture(out)


AIR, WET, RIPPLES = '#a9b6a0', '#33505a', ['#e4ead2', '#6f9a92']


def stump(tall=36):
    out = np.asarray(Image.open(GAME / 'backdrops/sambor-prei-kuk/dress/pass-stump-low.png').convert('RGBA')).astype(float)[:tall]
    out[..., :3] += (np.array(rgb(AIR)) - out[..., :3]) * 0.3
    solid = out[..., 3] > 0
    out[-3:][solid[-3:]] = (*rgb(WET), 255)
    for row, long, pale in ((-3, 9, 0), (-2, 6, 1), (-1, 12, 0)):
        for x in range(-row * 2, out.shape[1] - 2):
            if (x + row * 5) % 17 < long:
                out[row, x] = (*rgb(RIPPLES[pale]), 255)

    return picture(out)


def laid():
    made = {'hide-canoe': (dugouts(), 'canoe'), 'hide-laterite': (laterite(), 'laterite'), 'mo-heap': (bricks(), 'heap')}

    return {'mo-stump': stump(), **{name: grounded(one, 'mo', seed, thick=1.2) for name, (one, seed) in made.items()}}


if __name__ == '__main__':
    for NAME, ONE in laid().items():
        save(ONE, NAME)
        print(NAME, ONE.size)
