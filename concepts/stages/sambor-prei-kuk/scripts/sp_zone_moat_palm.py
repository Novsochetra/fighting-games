"""The sugar palm that grew up out of the broken span's last pier and leans out over the gap to the sun:

    dress/mo-palm.png          its trunk, drawn along its own bend: ringed with the scars of old leaves, out low
                               over the water and then up; its head stands on it by the next one, as wide as this
    dress/mo-palm-crown-*.png  its head, the nearer of the forest painting's two sugar palms cut free of the
                               other, turned to our sun and folded onto the zone's tones, its fruit under the
                               leaves, in four breaths of the wind
    dress/mo-palm-foot.png     its root fibres over the lip of the pier and down its bricks

    ~/ComfyUI-Installs/ComfyUI/ComfyUI/.venv/bin/python3 sp_zone_moat_palm.py
"""
import numpy as np
from scipy import ndimage

from sp_dress_kit import cut
from sp_zone_moat_lib import own_palette, rgb, save

LEAF = ['#22383e', '#2f474a', '#435450', '#5f6844', '#7b7f4a', '#9a9c58', '#b9b468', '#d6cc84']
DEAD = ['#2b3436', '#4a3634', '#69453a', '#8a5a44', '#aa7452', '#c89468', '#dfb486']
BARK = ['#2c3c42', '#43535a', '#5e6c6e', '#7f8a84', '#a3a89c', '#c6c6b2', '#e0dcc6']
FIBRE = ['#2c3438', '#4a4440', '#6e6050', '#968268', '#b8a582', '#d2c29c']
FRUIT = ['#23262e', '#2f2c34', '#473430', '#6a4a3a', '#a07a58']
WIDE, TALL = 118, 124
# where the head's heart and the trunk's foot are in the pictures
HEART, FOOT = (38, 40), (92, TALL - 1)

PAINTED = ('sp-forest-mid', (1157, 7, 1554, 672))
# where the nearer palm ends and the one behind it begins, row by row in the painting
NEARER = [
    (0, 58), (13, 58), (15, 61), (17, 66), (20, 68), (23, 70), (26, 67), (30, 65), (33, 69), (36, 73), (41, 73), (44, 72), (47, 70),
    (50, 67), (54, 64), (58, 61), (62, 58), (66, 55), (70, 51), (79, 46), (84, 40),
]
SKIRT_FROM, HEAD_ENDS = 56, 76
# lines of the painting left out, so its head is the size of the landing's palms and no pixel of it is mixed
LEFT_OUT_ROWS = (9, 19, 33, 41, 52, 58, 61, 63, 65, 67, 69, 71, 73)
LEFT_OUT_COLUMNS = (17, 23, 30, 36, 43, 51, 57, 63, 69)
# the heart in the smaller head, and its fruit round it: across, down, half as wide
HEAD_HEART = (39, 32)
FRUITS = [(-9, 8, 3), (8, 7, 3), (0, 7, 3), (-5, 12, 3.4), (4, 12, 3.4)]


def light_of(values):
    return values[..., :3] @ (0.3, 0.59, 0.11)


def nearer(painted):
    """the near palm alone; its blades part at their ends, so what is dark between two pale ones is the day"""
    out = painted.copy()
    light = light_of(out)
    rng = np.random.default_rng(4)
    rows, ends = zip(*NEARER)
    for y in range(out.shape[0]):
        end = int(np.interp(y, rows, ends))
        out[y, end + 1:] = 0
        reach = int(rng.integers(3, 8)) if 14 < y < 72 else 0
        for x in range(end, end - reach, -1):
            if light[y, x] >= 105:
                break

            out[y, x] = 0

    return out[:HEAD_ENDS]


def ranked(light, ramp, low, high):
    step = np.clip(np.rint((light - low) / (high - low) * (len(ramp) - 1)), 0, len(ramp) - 1).astype(int)

    return np.array([rgb(tone) for tone in ramp], float)[step]


def head():
    painted = np.asarray(cut(*PAINTED, whole=True)).astype(float)[:84, :80]
    values = nearer(painted)
    solid = values[..., 3] > 0

    down = np.arange(values.shape[0])[:, None]
    red, green = values[..., 0], values[..., 1]
    dead = solid & (((red > green * 1.12) & (down > 26)) | (down > SKIRT_FROM))
    out = np.zeros_like(values)

    light = light_of(values)
    out[solid & ~dead, :3] = ranked(light[solid & ~dead], LEAF, 38, 205)
    out[dead, :3] = ranked(light[dead], DEAD, 22, 190)
    out[solid, 3] = 255
    out = np.delete(np.delete(out, LEFT_OUT_ROWS, axis=0), LEFT_OUT_COLUMNS, axis=1)

    return biggest(out)[:, ::-1]


def biggest(values):
    found, count = ndimage.label(values[..., 3] > 0, np.ones((3, 3)))
    largest = 1 + int(np.argmax(ndimage.sum(values[..., 3] > 0, found, range(1, count + 1))))
    values[found != largest] = 0

    return values


def fruit(out, middle, half):
    """a round one with the sun on its shoulder, its shade on what is under it"""
    yy, xx = np.mgrid[0:out.shape[0], 0:out.shape[1]]
    across, down = (xx - middle[0]) / half, (yy - middle[1]) / half
    away = np.hypot(across, down)
    out[(np.hypot(across - 1 / half, down - 1 / half) <= 1.05) & (out[..., 3] > 0), :3] *= (0.45, 0.55, 0.62)
    ball = away <= 1
    lit = -0.55 * across - 0.6 * down + 0.6 * np.sqrt(np.clip(1 - away ** 2, 0, 1))
    out[ball, :3] = ranked(lit[ball], FRUIT, -0.35, 1.0)
    out[ball, 3] = 255


def blown(values, breath):
    """the head leans from its heart, the skirt under it swings back, and clusters of blades flutter at its rim"""
    out = np.zeros_like(values)
    height, width = values.shape[:2]
    yy, xx = np.mgrid[0:height, 0:width]
    high = (HEAD_HEART[1] - yy) / HEAD_HEART[1]
    lean = np.rint(breath * np.where(high > 0, high * 0.75, high * 0.4)).astype(int)

    rim = np.hypot(xx - HEAD_HEART[0], yy - HEAD_HEART[1]) > 21
    wave = np.sin(xx / 5 + yy / 8 + breath * np.pi / 2) + np.sin(yy / 4 - xx / 9 + breath * np.pi / 2)
    flutter = (rim & (wave > 1.0)).astype(int)
    source = np.clip(xx - lean, 0, width - 1), np.clip(yy - flutter, 0, height - 1)
    out[...] = values[source[1], source[0]]

    return out


def crown(breath):
    still = head()
    for across, down, half in FRUITS:
        fruit(still, (HEAD_HEART[0] + across, HEAD_HEART[1] + down), half)

    out = np.zeros((still.shape[0] + 4, WIDE, 4))
    left, top = HEART[0] - HEAD_HEART[0], 2
    padded = np.zeros((still.shape[0], still.shape[1] + 6, 4))
    padded[:, 3:-3] = still
    leaned = blown(padded, breath)
    x0 = max(0, left - 3)
    part = leaned[:, x0 - left + 3:]
    out[top:top + part.shape[0], x0:x0 + part.shape[1]] = part

    return out


def way(share):
    """the trunk's middle: low out of the pier, then up to the light"""
    points = np.array([FOOT, (76, 98), (40, 98), (HEART[0], HEART[1] + 6)], float)
    left = 1 - share

    return left ** 3 * points[0] + 3 * left ** 2 * share * points[1] + 3 * left * share ** 2 * points[2] + share ** 3 * points[3]


def half_wide(share):
    foot = max(0, 1 - share / 0.16)

    return 3.1 + 1.2 * (1 - share) + 4.4 * foot ** 2


SAMPLES = 900
RINGS = 19


def scars(rng):
    """where each old leaf let go: how far up the trunk, and which of them are half grown over"""
    at = np.cumsum(rng.uniform(0.7, 1.35, RINGS))

    return at / at[-1], rng.random(RINGS) < 0.3, rng.normal(0, 0.3, (RINGS + 1, 5))


def trunk():
    out = np.zeros((TALL, WIDE, 4))
    shares = np.linspace(0, 1, SAMPLES)
    middles = np.array([way(share) for share in shares])
    marks = scars(np.random.default_rng(17))
    for y in range(TALL):
        for x in range(WIDE):
            gaps = np.hypot(middles[:, 0] - x, middles[:, 1] - y)
            nearest = int(gaps.argmin())
            share, half = shares[nearest], half_wide(shares[nearest])
            if gaps[nearest] > (half if 0 < nearest < SAMPLES - 1 else 1.5):
                continue

            along = middles[min(nearest + 1, SAMPLES - 1)] - middles[max(nearest - 1, 0)]
            out_from = (np.array((x, y)) - middles[nearest]) / half
            aside = np.sign(along[0] * out_from[1] - along[1] * out_from[0]) * np.hypot(*out_from)
            lit = 0.62 * np.sqrt(max(0, 1 - aside ** 2)) - 0.52 * (out_from @ (0.8, 0.6))
            tone = 0.7 + 5.6 * lit + scarred(share, (aside + 1) / 2, marks) - 3.4 * max(0, (share - 0.72) / 0.28)
            out[y, x] = (*rgb(BARK[int(np.clip(round(tone), 0, len(BARK) - 1))]), 255)

    return out


def scarred(share, across, marks):
    """a dark scar round the trunk and a lit swelling after each"""
    rings, grown_over, chips = marks
    sagged = share + 0.012 * np.sin(across * 3.1)
    ring = min(int(np.searchsorted(rings, sagged)), RINGS - 1)
    gap = abs(sagged - rings[ring]) * 118
    chip = chips[ring, min(4, int(across * 5))]
    if gap < 1 and not (grown_over[ring] and across > 0.5):
        return -1.7

    return chip + (0.5 if 1 <= gap < 2.4 and sagged > rings[ring] else 0)


FIBRES = 17
LONGER = {3: 7, 8: 5, 13: 9}


def foot():
    """root fibres from under the trunk over the pier's lip: a mat of them, then one by one down the brick"""
    rng = np.random.default_rng(9)
    out = np.zeros((25, 34, 4))
    for i in range(FIBRES):
        x = 8 + i * 18 / (FIBRES - 1)
        lean = (i / (FIBRES - 1) - 0.5) * 1.5
        shade = 4.7 - 2.4 * i / FIBRES + rng.normal(0, 0.8)
        for y in range(min(22, int(rng.integers(4, 10)) + LONGER.get(i, 0))):
            x += lean * max(0, 1 - y / 6) + rng.choice([0, 0, 0, 0.8, -0.8]) * (y > 3)
            out[y + 1, round(x) + 1] = (*rgb(FIBRE[0]), 255)
            out[y, round(x)] = (*rgb(FIBRE[int(np.clip(round(shade - y * 0.12), 1, 5))]), 255)

    return out


if __name__ == '__main__':
    PALETTE = np.array([rgb(tone) for tone in {*LEAF, *DEAD, *BARK, *FRUIT}], np.float64)
    save(trunk(), 'mo-palm', PALETTE)
    save(foot(), 'mo-palm-foot', own_palette(FIBRE))
    for BREATH in range(4):
        save(crown(BREATH), f'mo-palm-crown-{BREATH}', PALETTE)
