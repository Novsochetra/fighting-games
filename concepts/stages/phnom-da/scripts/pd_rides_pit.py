"""What shows under the yard's plank cover: the far side of the old shaft in the bricks the fall goes down
past, wet along two of its courses, the candle beside the cover shining in on the top one, and a root of the
frangipani that has found its way in."""
import numpy as np

from pd_fx_tools import wavy

JOINT = (30, 13, 16)
BRICK = np.array([(56, 26, 24), (80, 40, 32), (106, 58, 44), (132, 76, 57)], float)
# the storm's grey where water runs along a course, and where it only wets it
SHEEN, DAMP = (168, 150, 138), (150, 98, 76)
WET_COURSES = (1, 3)
COURSES = (8, 6, 9, 7, 8, 6, 9, 8, 7, 9)
# the candle on the sill over it: its column in the cover's picture and how far it reaches in
CANDLE, REACH = 32, (17, 15)
FLAME = np.array((1.75, 1.3, 0.95))
ROOT = [(44, 24, 20), (96, 66, 46), (146, 110, 78)]
# `(column, row)` along it, from between the boards to the shaft's right side
ROOT_WAY = [(50, 3), (53, 8), (59, 12), (64, 18), (66, 25), (73, 33), (75, 44)]


def brick(back, box, tone, rng):
    """One brick: its brow a tone over its face, its foot one under it, worn in patches."""
    left, top, wide, tall = box
    shape = back[top:top + tall, left:left + wide].shape[:2]
    tones = np.full(shape, float(tone)) + (rng.random(shape) < 0.12) * rng.choice((-1, 1))
    tones[:1] += 1
    tones[-1:] -= 0.8
    tones[:, :1] += 0.4
    back[top:top + tall, left:left + wide] = BRICK[np.clip(np.round(tones), 0, 3).astype(int)]


def shaft_back(tall, wide):
    """Its courses, no two as tall, no two bricks as long; one here and there has come out."""
    rng = np.random.default_rng(23)
    back = np.full((tall, wide, 3), JOINT, float)
    worn = wavy((tall, wide), 22, 9, 24)
    top = -3
    for course, high in enumerate(COURSES):
        x, first = -int(rng.integers(2, 12)), max(top, 0)
        foot = min(top + high - 1, tall)
        while x < wide and first < foot:
            long = int(rng.choice((8, 11, 14, 17, 21)))
            left, right = max(x, 0), min(x + long, wide)
            gone = rng.random() < 0.07
            if right > left:
                tone = 1.2 + worn[min(first + 2, tall - 1), min(left + 4, wide - 1)] * 0.9 + rng.uniform(-0.6, 0.6)
                brick(back, (left, first, right - left, foot - first), -0.4 if gone else tone, rng)
            x += long + 1
        if course in WET_COURSES:
            wetted(back[first], rng)
        top += high

    return mortared(back, worn)


def mortared(back, worn):
    """The joints filled in where the wall is whole: only the open ones stay dark."""
    joint = (back == JOINT).all(-1)
    filled = joint & (worn > 0.1)
    back[filled] = BRICK[0] * 0.9

    return back


def wetted(row, rng):
    """Water lying along one course's brow, in runs."""
    x = int(rng.integers(0, 6))
    while x < len(row):
        long = int(rng.integers(3, 12))
        row[x:x + long] = DAMP
        row[x + 1:x + max(long // 2, 2)] = SHEEN
        x += long + int(rng.integers(4, 13))


def lit_by_candle(back):
    """Its light through the gap beside the first plank, in steps, strongest on the top course."""
    rows, columns = np.mgrid[0:back.shape[0], 0:back.shape[1]]
    away = np.hypot((columns - CANDLE) / REACH[0], (rows - 5) / REACH[1])
    share = np.round(np.clip(1.15 - away, 0, 1) * 4)[..., None] / 4

    return back * (1 + (FLAME - 1) * share) + np.array((26, 10, 0)) * share


def rooted(back):
    """The root across it, lit on its upper side, its shade on the bricks under it."""
    for (x, row), (to_x, foot) in zip(ROOT_WAY, ROOT_WAY[1:]):
        steps = max(abs(to_x - x), foot - row) * 2
        for step in range(steps):
            share = step / steps
            column, down = round(x + (to_x - x) * share), round(row + (foot - row) * share)
            for side, tone in enumerate((ROOT[2], ROOT[1], ROOT[0])):
                if down + side < back.shape[0]:
                    back[down + side, column] = tone

    return back
