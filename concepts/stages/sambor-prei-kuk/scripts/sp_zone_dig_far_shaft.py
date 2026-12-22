"""The one calm thing in the middle of the Dig: far behind the store the old wall is broken through, and through the
breach a shaft stands open to the day, cool and empty, with one pale root of the figs falling through it.

dig-far-shaft   its own layer between the zone's far and middle ones (sambor-prei-kuk-dig.js), its top the screen's

The brick is laid as the wells' is (sp_zone_dig_masonry.py) in few tones close to each other, so it rests the eye; the
root is laid row by row, its strands lit on their left as the great roots of the zone are.

Run after nothing: ~/ComfyUI-Installs/ComfyUI/ComfyUI/.venv/bin/python3 sp_zone_dig_far_shaft.py
"""
import numpy as np
from scipy import ndimage

from sp_zone_dig_draw import save
from sp_zone_dig_masonry import Bond, Masonry, rgb

SIZE = (150, 208)
# the shaft's far wall, from the shade at its foot to where the day lies on it
DAY = ['#1b2a33', '#22343e', '#2b404a', '#364d57', '#425b64', '#506a71', '#617a7f', '#75898b']
# the broken wall before it, in the far layer's own darks, and the raw ends the day finds
WALL = ['#10181e', '#151e24', '#1b2429', '#232a2d', '#2c3031', '#383a38', '#494943']
RAW_LIT, RAW = rgb('#46565a'), rgb('#34434a')
ROOT = ['#2e434c', '#425860', '#5b6f70', '#788984', '#949f93', '#abb2a1']
# the thin ones first, the trunk they leave over them: its way down as (x, y), how wide it starts and ends, a seed
STRANDS = [
    ([(136, 58), (146, 70), (149, 92), (156, 118), (155, 136)], (4, 1), 5),
    ([(126, 20), (112, 34), (107, 58), (110, 84), (104, 108)], (4, 1), 3),
    ([(131, 82), (124, 98), (123, 114), (117, 134)], (4, 1), 2),
    ([(131, 0), (127, 26), (133, 52), (130, 78), (137, 104), (134, 144)], (13, 2), 1),
]
# how far in from each side the breach's edge stands, by the row, before its bricks break it
LEFT = [(0, 26), (34, 20), (62, 25), (92, 34), (118, 52), (150, 76)]
RIGHT = [(0, 18), (28, 26), (58, 19), (88, 22), (116, 40), (150, 66)]


def far_wall():
    """Whole bricks take the day or do not; it comes from over the left, and goes out toward the foot."""
    height, width = SIZE
    wall = Masonry(Bond(4, (7, 13), DAY, [(0, 0.2), (1, 0.12)], 0.28, 0.01, 71), SIZE)
    for _, top, left, right in wall.bricks:
        middle = (left + right) / 2
        beam = 1 - abs(middle - (width * 0.4 + top * 0.22)) / 62
        day = max(0, beam) ** 0.7 * (1 - max(0, top - 40) / 120)
        rows = slice(max(0, top), top + 4)
        wall.step[rows, left:right] = 1 + (wall.step[rows, left:right] - 1) * 0.6 + day * 4.6

    return wall.picture()


def breach(edge):
    """The wall before it: which of its bricks still stand, their courses keeping the edge in steps."""
    height, width = SIZE
    wall = Masonry(Bond(6, (8, 14), WALL, [(0, 0.2), (0.5, 0.5), (1, 0.2)], 0.5, 0.04, 72), SIZE)
    stands = np.zeros(SIZE, bool)
    for _, top, left, right in wall.bricks:
        row, middle = top + 3, (left + right) / 2
        inside = np.interp(row, *zip(*edge[0])) < middle < width - np.interp(row, *zip(*edge[1]))
        stands[max(0, top):top + 6, left:right] = not inside

    return wall.picture(), stands


def lit_ends(values, stands, random):
    """The break's own thickness: pale where it looks up or to the left, from where the day comes."""
    before = np.pad(stands, ((0, 0), (1, 0)))[:, :-1]
    over = np.pad(stands, ((1, 0), (0, 0)))[:-1]
    for y, x in np.argwhere(stands):
        if y and not over[y, x]:
            values[y, x, :3] = RAW_LIT if random.random() < 0.6 else RAW
        elif not before[y, x] and x > SIZE[1] // 2 and random.random() < 0.75:
            values[y, x, :3] = RAW


def worn_away(stands, random):
    """What is left of the wall goes over into the dark round it brick by brick: nothing of it ends in a line."""
    height, width = SIZE
    keep = np.zeros(SIZE, bool)
    for top in range(0, height, 6):
        for x in range(0, width, 5):
            reach = 11 + int(random.integers(-4, 7))
            near = ~stands[max(0, top - 6):top + 12, max(0, x - reach):x + 5 + reach]
            keep[top:top + 6, x:x + 5] = near.any()

    return keep


def strand(values, points, wide, seed):
    """One root through `points` (x, y), `wide` across as it starts and as it ends: grooves run down it, and a few of its
    rows swell, so its sides are never ruled. Over the breach it is in the roof's shade: a scrap of it between the
    roof's teeth would shine there alone."""
    ys = np.arange(points[0][1], points[-1][1])
    xs = np.interp(ys, [y for _, y in points], [x for x, _ in points])
    for i, (y, x) in enumerate(zip(ys, xs)):
        share = i / len(ys)
        across = wide[0] + (wide[1] - wide[0]) * share + 0.7 * np.sin(y / 7 + seed)
        middle = x + 1.4 * np.sin(y / 11 + seed * 2)
        first, last = int(round(middle - across / 2)), int(round(middle + across / 2))
        for column in range(first, max(first + 1, last)):
            at = (column - first) / max(1, last - first - 1)
            tone = 4.6 - 3.7 * at + (at > 0) * 1.1 * np.sin(at * 9 + y / 9 + seed) - (at == 0) * 0.9
            tone -= max(0, y - 76) / 38 + float(np.clip((88 - y) / 9, 0, 2.8))
            if 0 <= y < SIZE[0] and 0 <= column < SIZE[1]:
                values[y, column] = (*rgb(ROOT[int(np.clip(round(tone), 0, len(ROOT) - 1))]), 255)


def root():
    values = np.zeros((*SIZE, 4))
    for points, wide, seed in STRANDS:
        strand(values, points, wide, seed)

    return values


def shaft():
    random = np.random.default_rng(73)
    values, stem = far_wall(), root()
    shade = np.roll(stem[..., 3] > 0, (2, 4), (0, 1)) & (stem[..., 3] == 0)
    values[shade, :3] = values[shade, :3] * 0.72 + np.array(rgb(DAY[0])) * 0.28
    values = np.where(stem[..., 3:] > 0, stem, values)

    front, stands = breach((LEFT, RIGHT))
    under = np.zeros(SIZE, bool)
    for down in range(1, 4):
        under |= np.roll(stands, (down, down), (0, 1)) & ~stands

    values[under, :3] *= 0.7
    values[stands] = front[stands]
    lit_ends(values, stands, random)
    values[..., 3] = np.where(worn_away(stands, random), 255, 0)

    labels, _ = ndimage.label(values[..., 3] > 0)
    values[labels != np.argmax(np.bincount(labels.ravel())[1:]) + 1] = 0

    return values


if __name__ == '__main__':
    save(shaft(), 'dig-far-shaft')
