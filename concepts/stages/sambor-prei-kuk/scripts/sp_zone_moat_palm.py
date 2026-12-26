"""The sugar palm that leans out of the broken span's last pier to the sun, the middle one of the moat painting's three:

    dress/mo-palm.png          its trunk: the painted trunk's rows laid along the lean, out low over the water, then up
    dress/mo-palm-crown-*.png  its head (`by-hand/moat-palm-crown.png`, mended in Pixelize), in four breaths of wind
    dress/mo-palm-foot.png     its root fibres over the lip of the pier and down its bricks

    ~/ComfyUI-Installs/ComfyUI/ComfyUI/.venv/bin/python3 sp_zone_moat_palm.py
"""
from pathlib import Path

import numpy as np
from PIL import Image
from scipy import ndimage

import sp_art as art
from sp_dress_colour import toned
from sp_zone_moat_lib import own_palette, rgb, save

BARK = ['#2e3336', '#4a4442', '#675e55', '#877c6d', '#a99d88', '#c9bea4', '#e2dac0']
FIBRE = ['#2c3438', '#4a4440', '#6e6050', '#968268', '#b8a582', '#d2c29c']
WIDE, TALL, HEAD_TALL = 118, 124, 67
AIR = ((214, 222, 196), 0.05)

CROWN = Path(__file__).resolve().parents[1] / 'by-hand/moat-palm-crown.png'
# where the head's picture lies on the canvas, and its heart in it
HEAD_AT, HEART = (9, 1), (29, 28)
# each fan's sector round the heart, clockwise in degrees from the right, and how far it goes in each breath
FANS = [
    ((178, 232), [(0, 0), (0, 0), (-1, 0), (-1, 0)]),
    ((232, 270), [(0, 0), (-1, 0), (-1, 0), (-1, 1)]),
    ((270, 312), [(0, 0), (-1, 0), (-1, 0), (-1, 0)]),
    ((312, 375), [(0, 0), (0, 0), (-1, 0), (-1, -1)]),
    ((15, 38), [(0, 0), (0, 0), (0, 0), (-1, 0)]),
    ((38, 62), [(0, 0), (0, 0), (0, 0), (0, -1)]),
    ((118, 142), [(0, 0), (0, 0), (0, 1), (0, 1)]),
    ((142, 178), [(0, 0), (0, 0), (0, 0), (0, 1)]),
]
STILL_WITHIN = 13

TRUNK = ('sp-moat-mid', (1108, 436, 1160, 672))
# the trunk's bend, from under the head to the pier
BEND = [(38, 56), (41, 85), (64, 98), (97, 125)]


def sector(shape, ends):
    down, across = np.mgrid[0:shape[0], 0:shape[1]] - np.array(HEART[::-1])[:, None, None]
    turned = (np.degrees(np.arctan2(down, across)) - ends[0]) % 360

    return (np.hypot(across, down) > STILL_WITHIN) & (turned < ends[1] - ends[0])


def blown(head, breath):
    """whole fans of the head a pixel over, each still joined to what does not move"""
    out = head.copy()
    solid = head[..., 3] > 0
    for ends, moves in FANS:
        if not any(moves[breath]):
            continue

        fan = sector(head.shape, ends) & solid
        out[fan] = 0
        moved = np.roll(np.where(fan[..., None], head, 0), moves[breath][::-1], axis=(0, 1))
        out[moved[..., 3] > 0] = moved[moved[..., 3] > 0]

        joint = fan & (out[..., 3] == 0) & ndimage.binary_dilation(solid & ~fan, np.ones((3, 3)))
        out[joint] = head[joint]

    return out


def crown(breath):
    head = Image.fromarray(blown(np.asarray(Image.open(CROWN).convert('RGBA')), breath))
    out = Image.new('RGBA', (WIDE, HEAD_TALL))
    out.paste(head, HEAD_AT)

    return np.asarray(out).astype(float)


def painted_trunk():
    """row by row, without the red its pink ground left on the edges"""
    values = np.asarray(toned(art.keyed(*TRUNK, leaves=False), 0.8, 0.8, *AIR)).astype(float)
    red, green, blue = (values[..., i] for i in range(3))
    stained = (values[..., 3] > 0) & ((red > green * 1.1) | (blue > green * 1.28))
    values[stained, :3] = np.where(values[stained, :3].sum(axis=1, keepdims=True) < 330, rgb(BARK[0]), rgb(BARK[4]))

    return [row[row[:, 3] > 0] for row in values]


def stouter(rows, i):
    """wider by the middles of the rows beside it, so a trunk that leans is as thick as one that stands"""
    row = rows[i]
    middle = len(row) // 2
    above, below = rows[max(0, i - 2)], rows[min(len(rows) - 1, i + 2)]

    return np.concatenate([row[:middle], above[middle - 1:middle], below[middle:middle + 1], row[middle:]])


def along_bend(samples=500):
    share = np.linspace(0, 1, samples)[:, None]
    weights = [(1 - share) ** 3, 3 * (1 - share) ** 2 * share, 3 * (1 - share) * share ** 2, share ** 3]

    return sum(weight * np.array(spot, float) for weight, spot in zip(weights, BEND))


def trunk():
    middles = along_bend()
    runs = np.abs(np.gradient(middles, axis=0))
    steps = {}
    for (x, y), (across, down) in zip(middles, runs):
        steep = down >= across
        steps.setdefault((steep, round(y if steep else x)), (round(x), round(y)))

    out = np.zeros((TALL, WIDE, 4))
    rows = painted_trunk()
    for i, ((steep, _), (x, y)) in enumerate(steps.items()):
        row = stouter(rows, round(i * (len(rows) - 1) / (len(steps) - 1)))
        for side, colour in enumerate(row, -(len(row) // 2)):
            spot = (y, x + side) if steep else (y - side, x)
            if spot[0] < TALL and spot[1] < WIDE:
                out[spot] = colour

    return out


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
    save(trunk(), 'mo-palm', np.array([rgb(tone) for tone in BARK], float))
    save(foot(), 'mo-palm-foot', own_palette(FIBRE))
    for BREATH in range(4):
        HEAD = crown(BREATH)
        save(HEAD, f'mo-palm-crown-{BREATH}', np.unique(HEAD[HEAD[..., 3] > 0][:, :3], axis=0))
