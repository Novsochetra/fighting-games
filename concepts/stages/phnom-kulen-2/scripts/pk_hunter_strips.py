"""How the painted pictures of an effect become the strip the game reads: cut, toned, and laid with one point of each on
the anchor. Nothing is drawn.
"""
from collections import namedtuple

import numpy as np
from PIL import Image

from pk_art import backdrop_colour, grown, raw_path
from pk_hunter_tones import toned

PAINTED = 4
# a gap of clear columns so wide parts two pictures of a row
APART = 8
EDGE = 2

# the pictures numbered `takes` of a row of a painting. `points` are the spots in the painting, one for each picture of
# the row, that come on the anchor: without them it is the middle of what stands on the ground, or so far back from
# its `front`. `ends` are the columns two pictures part at where no clear gap does
Row = namedtuple('Row', 'painting rows count takes tones points front ends', defaults=(None, None, None))
Cut = namedtuple('Cut', 'picture size anchor')


def cleared(picture):
    """only what touches the magenta can be its rim: the glass has lilac facets of its own, which pk_art's way would grey"""
    rgb = np.asarray(picture.convert('RGB')).astype(int)
    red, green, blue = rgb[..., 0], rgb[..., 1], rgb[..., 2]
    clear = (np.abs(rgb - backdrop_colour(rgb)).sum(-1) < 90) | ((red > green + 90) & (blue > green + 75))
    rim = grown(clear, 3) & ~clear & (red > green + 14) & (blue > green + 22)
    dark = np.minimum(green, blue)
    rgb[rim] = np.repeat(dark[rim][:, None], 3, 1)
    rgb[clear] = 0

    return Image.fromarray(np.dstack([rgb, np.where(clear, 0, 255)]).astype(np.uint8))


def columns_of(picture, count):
    """the `count` pictures of a row, parted at its widest clear gaps"""
    filled = np.flatnonzero((np.asarray(picture)[..., 3] > 0).any(0))
    steps = np.diff(filled)
    gaps = sorted(np.argsort(steps)[::-1][: count - 1])
    starts = [filled[0], *(filled[i + 1] for i in gaps)]
    ends = [*(filled[i] + 1 for i in gaps), filled[-1] + 1]
    assert min([steps[i] for i in gaps] or [APART]) >= APART, (count, [int(steps[i]) for i in gaps])

    return list(zip(starts, ends))


def foot_of(picture):
    """the middle of what stands on the ground"""
    solid = np.asarray(picture)[-6 * PAINTED:, :, 3] > 0
    across = np.flatnonzero(solid.any(0))

    return int(across[0] + across[-1] + 1) // 2


def anchor_of(row, i, cut, corner):
    if row.points:
        return tuple((spot - at) / PAINTED for spot, at in zip(row.points[i], corner))

    across = cut.width - row.front if row.front else foot_of(cut)

    return across / PAINTED, cut.height / PAINTED


def cuts_of(row, tones):
    top, bottom = row.rows
    painting = cleared(Image.open(raw_path(row.painting)))
    strip = painting.crop((0, top, painting.width, bottom))
    columns = list(zip(row.ends, row.ends[1:])) if row.ends else columns_of(strip, row.count)
    for i, (left, right) in enumerate(columns):
        if i in row.takes:
            cut = strip.crop((left, 0, right, strip.height))
            box = cut.getbbox()
            cut = cut.crop(box)
            size = tuple(max(1, round(side / PAINTED)) for side in cut.size)
            yield Cut(toned(cut, tones[row.takes.index(i)]), size, anchor_of(row, i, cut, (left + box[0], top + box[1])))


def strip_of(pictures, anchors):
    spots = [(round(x), round(y)) for x, y in anchors]
    left, top = (max(spot[way] for spot in spots) + EDGE for way in (0, 1))
    width, height = (
        first + max(one.size[way] - spot[way] for one, spot in zip(pictures, spots)) + EDGE
        for way, first in enumerate((left, top))
    )
    strip = Image.new('RGBA', (width * len(pictures), height))
    for i, (one, (x, y)) in enumerate(zip(pictures, spots)):
        strip.paste(one, (i * width + left - x, top - y))

    return strip, (width, height), (left, top)
