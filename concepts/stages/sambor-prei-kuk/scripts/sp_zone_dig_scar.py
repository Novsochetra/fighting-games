"""Where the old footing let its lump go (dress/dig-lump-scar): not a dark shape but the wall broken open. The core's
small bricks stand in it at their own depths, each lit on its top, in shade under the lip and lighter to the foot,
where the raiders' fire is; the facing is chewed round it and shows its raw break; a root end hangs in.

Run after sp_zone_dig_lump.py: ~/ComfyUI-Installs/ComfyUI/ComfyUI/.venv/bin/python3 sp_zone_dig_scar.py
"""
import numpy as np
from scipy import ndimage

from sp_zone_dig_draw import SHADE, save
from sp_zone_dig_lump import LUMP, lump_shape
from sp_zone_dig_masonry import Bond, Masonry, rgb

# how far the picture goes past the lump: to either side of it, and over it. Both stand on the same row
ASIDE, OVER = 5, 6
CORE = ['#14191d', '#1c1d1f', '#272120', '#35281f', '#473325', '#5d422d', '#765437']
RAW, RAW_LIT, RAW_SHADE = rgb('#6b4730'), rgb('#96683f'), rgb('#3a2a24')
ROOT = [(128, 116, 88), (84, 80, 66), (46, 50, 48)]
# bricks of the core that stand out of it, as [row, column]
PROUD = [(13, 24), (18, 13), (23, 25)]


def core(shape):
    """Its bricks in the notch: dark under the lip, lighter down to the fire, three of them proud of the rest."""
    height, width = shape.shape
    wall = Masonry(Bond(5, (6, 10), CORE, [(0, 0.12), (0.5, 0.22), (1, 0.3)], 0.45, 0.05, 11), (height, width))
    wall.step += np.linspace(-0.8, 0.9, height)[:, None]
    for _, top, left, right in wall.bricks:
        if any(top <= y < top + 5 and left <= x < right for y, x in PROUD):
            rows = slice(max(0, top), top + 4)
            wall.step[rows, left:right - 1] += 1.9
            wall.step[max(0, top), left:right - 1] += 1.6
            wall.step[top + 4:top + 6, left:right] = 0

    wall.step[rows_near(shape, 2)] -= 2
    wall.step[rows_near(shape, 5)] -= 0.7

    return wall.picture()


def rows_near(shape, reach):
    """What of it lies within `reach` rows under its own upper edge."""
    near = np.zeros(shape.shape, bool)
    for far in range(1, reach + 1):
        near |= shape & ~np.pad(shape, ((far, 0), (0, 0)))[:-far]

    return near


def chewed(shape, random):
    """The facing's edge gone a pixel or two further, in runs, never at one depth for long."""
    out = shape.copy()
    for y in range(0, shape.shape[0], 2):
        xs = np.flatnonzero(shape[y])
        if len(xs):
            left, right = (int(reach) for reach in random.integers(0, 4, 2))
            out[y:y + 2, xs[0] - left:xs[-1] + 1 + right] = True

    for x in range(0, shape.shape[1], 3):
        rows = np.flatnonzero(out[:, x:x + 3].any(axis=1))
        if len(rows) and rows[0]:
            out[max(0, rows[0] - int(random.integers(0, 4))):rows[0], x:x + 3] = True

    return out


def raw_break(values, shape, random):
    """The facing's thickness: its raw brick lit where it looks up or left, in shade under the lip."""
    height, width = shape.shape
    for y, x in np.argwhere(shape):
        sides = [y and shape[y - 1, x], x and shape[y, x - 1], x + 1 < width and shape[y, x + 1]]
        if not sides[2] and random.random() < 0.85:
            values[y, x, :3] = RAW_LIT if random.random() < 0.35 else RAW
        elif not sides[0]:
            values[y, x, :3] = SHADE if random.random() < 0.75 else RAW_SHADE
        elif not sides[1]:
            values[y, x, :3] = RAW_SHADE


def root_end(values, at, long):
    """A root that ran through the lump, torn off short: thinner, darker and turned aside at its end."""
    y, x = at
    for i in range(long):
        left = x + (0, 0, 1, 1, 1, 0, 0, -1, -1, -2, -3, -3)[min(i, 11)]
        tone = min(2, i * 3 // long)
        values[y + i, left] = (*ROOT[tone], 255)
        if i < long * 0.6:
            values[y + i, left + 1] = (*ROOT[min(2, tone + 1)], 255)


def scar():
    random = np.random.default_rng(66)
    height, width = LUMP
    shape = np.zeros((height + OVER, width + 2 * ASIDE), bool)
    shape[OVER:, ASIDE:-ASIDE] = lump_shape()
    shape = chewed(shape, random)

    values = core(shape)
    raw_break(values, shape, random)
    root_end(values, (OVER + 1, ASIDE + 8), 12)
    values[..., 3] = np.where(shape, 255, 0)

    # it is open at its foot: the core ends brick by brick there too, and what is loose at its corners is gone
    foot = np.repeat(random.integers(0, 4, values.shape[1] // 4 + 1), 4)[:values.shape[1]]
    foot[:ASIDE + 4] = foot[-ASIDE - 6:] = 6
    for x, short in enumerate(foot):
        values[values.shape[0] - short:, x, 3] = 0

    return whole(values)


def whole(values):
    """No crumb of it left hanging beside it."""
    labels, _ = ndimage.label(values[..., 3] > 0)
    values[labels != np.argmax(np.bincount(labels.ravel())[1:]) + 1] = 0

    return values


if __name__ == '__main__':
    save(scar(), 'dress/dig-lump-scar')
