"""A lintel's legs as carved monolith pillars (round 1: the stacked blocks under the lintels read as a
ladder's rungs). Each leg is one stone from capital to base: shaded in the slab's own colours from
the shaded left to the sun's rose-gold rim on the right, with a sunk panel and a carved vine that
run only up and down, so nothing crosses it but the capital and the base.
"""
import numpy as np
from PIL import Image

from bs_cut import array, picture

OUTLINE = (54, 30, 34)
RIM = (255, 200, 146)


def ramp(slab, steps=6):
    # the slab's own stone from its shade to its light, so the legs are the lintel's stone
    values = array(slab.convert('RGBA'))
    solid = values[values[..., 3] > 0][:, :3]
    # warm stone only: the slab's teal shadow end is not its stone
    solid = solid[solid[:, 0] > solid[:, 2] + 30]
    order = np.argsort(solid.mean(axis=1))
    picks = [solid[order[int(share * (len(order) - 1))]] for share in np.linspace(0.15, 0.92, steps)]

    return [tuple(int(v) for v in colour) for colour in picks]


def shaft_row(width, tones):
    # outline, shade on the left, the light, the sun's rim on the right, outline
    inner = width - 5
    cols = [tones[min(len(tones) - 1, 1 + int(i / inner * (len(tones) - 1)))] for i in range(inner)]
    shade = [tuple(int(v * share) for v in tones[0]) for share in (0.55, 0.78)]

    return [OUTLINE, *shade, *cols, RIM, OUTLINE]


def carved(values, tones, seed):
    # a sunk panel down the middle with a vine climbing it, a few worn pixels; never a line across
    rng = np.random.default_rng(seed)
    height, width = values.shape[:2]
    left, right = width // 2 - 2, width // 2 + 1
    values[:, left, :3] = tones[0]
    values[:, left + 1:right, :3] = tones[2]
    values[:, right, :3] = tones[4]
    for y in range(height):
        values[y, left + 1 + (y // 3) % 2, :3] = tones[4] if y % 3 else tones[3]

    for _ in range(height // 5):
        y, x = rng.integers(0, height), rng.choice([1, 2, width - 3])
        values[y, x, :3] = tones[rng.integers(1, 4)]


def moulding(width, rows):
    # (extra width each side, tone index) per row, top to bottom; -1 is the outline
    return [(extra, tone) for extra, tone in rows][:width]


def stack(values, width, rows, tones, top):
    centre = values.shape[1] // 2
    for i, (extra, tone) in enumerate(rows):
        half = width // 2 + extra
        colour = OUTLINE if tone < 0 else tones[tone]
        values[top + i, centre - half:centre + half, :3] = colour
        values[top + i, centre - half:centre + half, 3] = 255
        values[top + i, centre + half - 1, :3] = RIM if tone >= 2 else OUTLINE
        values[top + i, centre - half, :3] = OUTLINE


CAPITAL = [(2, 5), (2, 3), (1, 2), (1, -1)]
BASE = [(1, 3), (2, 5), (2, 2), (2, -1)]


def pillar(width, height, tones, seed=0):
    values = np.zeros((height, width + 4, 4))
    values[:, 2:-2, :3] = np.array([shaft_row(width, tones)] * height, dtype=float)
    values[:, 2:-2, 3] = 255
    carved(values[:, 2:-2], tones, seed)
    # the capital's shadow down the shaft under it
    values[len(CAPITAL):len(CAPITAL) + 2, 2:-2, :3] *= 0.6
    stack(values, width, CAPITAL, tones, 0)
    stack(values, width, BASE, tones, height - len(BASE))

    return picture(values)


def lintel_on_pillars(slab, slab_rows, width, height):
    # the slab's top rows over two pillars standing on the ground `height` rows under its top
    tones = ramp(slab)
    out = Image.new('RGBA', (width, height))
    legs = height - slab_rows + 1
    leg_w = max(10, width // 5)
    for x, seed in ((2, 1), (width - leg_w - 6, 2)):
        out.alpha_composite(pillar(leg_w, legs, tones, seed), (x, slab_rows - 1))

    out.alpha_composite(slab.crop((0, 0, slab.width, slab_rows)), ((width - slab.width) // 2, 0))

    return out
