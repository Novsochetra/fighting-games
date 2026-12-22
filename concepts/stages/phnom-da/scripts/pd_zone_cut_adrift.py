"""What the flood has carried off out of the quarry, and what it stands round: planks, a sledge's
runner, three boards, a mat of weed with sticks caught in it, and cut blocks left half sunk. Four
beats each: a thing afloat lies a row lower on two of them, a little foam caught on it and its own
colour smeared on the water under it. The light is from the left."""
import numpy as np

from pd_dress_hill_tone import WOOD
from pd_hill_kit import picture_of
from pd_zone_cut_blocks import block_face, mossy
from pd_zone_cut_stone import LEAF
from pd_zone_cut_wood import DARK, lashing, pole
from pd_zone_cut_wreck import basket, loose_board, wheel

RING, SHADE = (206, 200, 178), (38, 20, 18)
FRAMES = 4
# rows of a picture kept for what lies on the water under the thing
UNDER = 5


def flecked(out, row, ends, frame, rng):
    """Where it cuts the water: one line of its own dark, and three flecks of foam caught on it, one at each
    end and one between, no two as long, that creep along it."""
    first, last = ends
    for x in range(first + int(rng.integers(0, 3)), last - int(rng.integers(0, 3))):
        out[row, x] = (*SHADE, 170 if (x * 7 + first) % 11 else 90)
    middle = int(first + (last - first) * rng.uniform(0.3, 0.7))
    for start, long in ((first - 4, int(rng.integers(3, 7))), (middle, int(rng.integers(2, 5))),
                        (last - 1, int(rng.integers(4, 9)))):
        slid = max(start + (0, 1, 2, 1)[frame], 0)
        out[row, slid:slid + long] = (*RING, 225)
        if long > 4:
            out[row - 1, slid + 1:slid + long - 2] = (*RING, 150)


def laid_on_water(piece, frame, seed, floats=True):
    """`piece` cut on its last row by the water: dipped, wet along its foot, foam at it, mirrored."""
    piece = piece[:np.flatnonzero(piece[..., 3].any(1))[-1] + 1]
    rows, columns = piece.shape[:2]
    out = np.zeros((rows + UNDER, columns + 12, 4))
    dip = (0, 0, 1, 1)[frame] if floats else 0
    out[dip:rows, 6:6 + columns] = piece[:rows - dip]
    foot = np.flatnonzero(out[rows - 3:rows, :, 3].any(0))
    out[rows - 1, foot, :3] *= 0.55
    rng = np.random.default_rng(seed)
    gaps = rng.random(columns + 12)
    for x in range(foot.min() + 2, foot.max() - 1):
        for down in range(1, UNDER):
            if gaps[(x * 3 + down * 7 + frame) % len(gaps)] < 0.7 - down * 0.13:
                colour = out[max(rows - 2 - down, 0), x]
                if colour[3]:
                    out[rows + down, x] = (*(colour[:3] * 0.8), 200 - down * 34)
    flecked(out, rows, (foot.min(), foot.max() + 1), frame, rng)

    return picture_of(out)


def planks():
    out = np.zeros((9, 46, 4))
    pole(out, (17, 3), (44, 7), (4, 3), WOOD, 5, 0.7)
    pole(out, (1, 6), (37, 5), (5, 5), WOOD, 3, 0.0)
    for x in (6, 30):
        out[5, x, :3] = DARK

    return out


def runner():
    """The sledge's own runner, broken off: its turned-up nose out of the water, the rope
    it was drawn by still round it."""
    out = np.zeros((14, 40, 4))
    pole(out, (1, 11), (27, 10), (5, 5), WOOD, 12, 0.5)
    pole(out, (25, 10), (36, 3), (5, 4), WOOD, 13, 0.1)
    lashing(out, 26, 32, 5, 2)

    return out[:12]


# the cover's old boards after a flood or two: soaked, moss begun on one
SOAKED = [(30, 24, 20), (56, 44, 34), (84, 66, 48), (112, 90, 66), (140, 116, 88), (168, 146, 116)]
# `(left, row, long, thick, how far its right end is lower, its light)`
BOARDS = [(11, 2, 21, 3, -1, 3.4), (0, 4, 29, 4, 1, 3.9), (25, 5, 17, 3, 2, 3.0)]


def boards():
    """Three boards off the raiders' decks, jammed together by the water and drifting as one: a short one
    across the back of a long, a third askew at their end, half under."""
    rng = np.random.default_rng(14)
    out = np.zeros((11, 44, 4))
    for left, row, long, thick, slope, light in BOARDS:
        own = rng.normal(0, 0.5, (thick, long // 4 + 1)).repeat(4, axis=1)[:, :long]
        for x in range(long):
            top = row + round(slope * x / long)
            for down in range(thick):
                tone = light + 1.4 * (down == 0) - 1.4 * (down == thick - 1) + own[down, x] - 1.2 * (x == long - 1)
                if not (x == 0 and down == thick - 1):
                    out[top + down, left + x] = (*SOAKED[int(np.clip(round(tone), 0, 5))], 255)
    for x, row in ((5, 5), (22, 6), (17, 2)):
        out[row, x, :3] = DARK
    out[4, 8:14, :3] = LEAF[2]
    out[4, 9:12, :3] = LEAF[3]

    return out[:10]


def weed():
    """A mat of weed and straw with two sticks in it, as it lies against a pier."""
    rng = np.random.default_rng(23)
    out = np.zeros((10, 34, 4))
    pole(out, (4, 8), (17, 1), (2, 2), WOOD, 8, 0.6)
    pole(out, (31, 7), (20, 3), (2, 1), WOOD, 9, 0.3)
    for x in range(1, 33):
        tall = round(1.5 + 3.2 * np.sin(np.pi * x / 34) + rng.uniform(-0.8, 1.4))
        for up in range(tall):
            tone = 4 if up == tall - 1 and rng.random() < 0.35 else 3 if up == tall - 1 else 2 if up > 1 else 1
            out[9 - up, x] = (*LEAF[tone], 255)
        if rng.random() < 0.18:
            out[9 - max(tall - 1, 0), x] = (196, 170, 104, 255)

    return out


def sunken(first, second, seed):
    """Two cut blocks where the crane let them go, `(left, top, wide, slope)` each: gone in at a corner,
    each column a little deeper than the last, darker than the benches, as they lie nearer the eye."""
    rows, columns = 15, max(first[0] + first[2], second[0] + second[2]) + 1
    out = np.zeros((rows, columns, 4))
    for i, (left, top, wide, slope) in enumerate((second, first)):
        face = np.zeros((rows + 8, wide, 4))
        block_face(face, (0, 0, wide, rows + 8), 2.7 + i * 0.7, seed + i)
        mossy(face, 2, 0, wide // 2, seed + 5 + i)
        for x in range(wide):
            start = top + round(x * slope) if slope > 0 else top - round((wide - 1 - x) * slope)
            out[start:rows, left + x] = face[:rows - start, x]
    out[..., :3] *= (0.66, 0.7, 0.76)

    return out


PIECES = {'plank': (planks, True), 'runner': (runner, True), 'straw': (boards, True), 'weed': (weed, True),
          'blocks-a': (lambda: sunken((0, 2, 24, 0.24), (20, 8, 15, -0.2), 31), False), 'basket': (basket, False),
          'wheel': (wheel, False), 'loose-a': (lambda: loose_board(0), True), 'loose-b': (lambda: loose_board(1), True)}


def adrift():
    out = {}
    for seed, (name, (draw, floats)) in enumerate(PIECES.items()):
        for frame in range(FRAMES):
            out[f'cut-adrift-{name}-{frame}'] = laid_on_water(draw(), frame, 60 + seed, floats)

    return out
