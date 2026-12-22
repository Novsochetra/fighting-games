"""The raiders' diggings under the temple, as the fall and the first hoist pass them: the Dig's own earth
all the way, the old brick footings that stand in it, the figs' roots through it, and the raiders' work
here and there: a lamplit drift, a shored bay, a frame of posts left standing, a cut boarded over.
"""
import numpy as np
from PIL import Image

import sp_art as art
import sp_ride_walls as walls
from sp_layers_east import Strip, glowing, toned
from sp_layers_east_gallery import drift
from sp_layers_east_plants import strands
from sp_layers_east_walls import beam, brace, column, post
from sp_ride_bunk import FLAME, bunk
from sp_ride_hollow import hollow
from sp_zone_dig_piers import footing_pier
from sp_zone_dig_rooms import ROOMS

BACK = 'backdrops/sambor-prei-kuk'
AMBER = (255, 176, 84)
TIMBER = [(46, 32, 30), (92, 64, 46), (142, 104, 70)]
ROOTS = [(40, 48, 48), (104, 106, 90), (170, 168, 138)]


def earth(height, across=0, down=0):
    # what the Dig's ground is laid from, so the way in and the way out are cut through the same earth
    fill = Image.open(art.GAME / BACK / 'fill-sp-dig.png').convert('RGBA')
    out = Image.new('RGBA', (walls.WIDTH, height))
    for y in range(-down, height, fill.height):
        for x in range(-across, walls.WIDTH, fill.width):
            out.paste(fill, (x, y))

    return out


def frame(width, height, thing, kind, braced=False):
    # two posts and a beam, one of them a little short of the other, before what was dug between them
    out = Strip(width, height)
    out.lay(hollow(width - 24, height - 8, thing, kind, width), 11, height - 1)
    left, right = (toned(post(height - off), 0.62).crop((3, 0, 13, height - off)) for off in (4, 0))
    out.lay(left, 2, height - 1).lay(right, width - 14, height - 1)
    if braced:
        out.lay(brace(width - 30, height - 24, TIMBER, 4), 13, height - 1)

    out.hang(toned(beam(width), 0.66), 0, 0)

    return out.image


def bays(count, seed, thing):
    # the raiders' boards over earth that would not stand, a few bays wide and no more
    rng = np.random.default_rng(seed)
    tall = walls.SHORED[1] - walls.SHORED[0]
    step = walls.BAY[1] - walls.BAY[0] - 8
    out = Image.new('RGBA', (count * step + 8, tall))
    for i in range(count):
        out.paste(walls.opaque(walls.cut(walls.BAY, walls.SHORED)), (i * step, 0))

    # one board or two is gone, and the drift behind them shows
    for i in rng.permutation(count)[:max(1, count // 2)]:
        left = i * step + 9 + int(rng.integers(0, 14))
        out.paste(hollow(13, tall - 20, thing, seed=seed), (left, 10))

    return out


# what stands in the earth, furthest back first: each kind's own maker, its left side and its top row
MAKERS = {
    'footing': footing_pier,
    'bays': lambda *spelled: toned(bays(*spelled), 0.86, 0.8),
    'frame': frame,
    'drift': drift,
    'bunk': bunk,
    'root': lambda height: toned(column(height), 0.62, 0.7),
    'strands': lambda width, height, seed: toned(strands(width, height, seed, ROOTS), 0.8),
    # and the ones nobody has a lamp in
    **ROOMS,
}


# where the flame is in each that has one, by how it is drawn
FLAMES = {
    'drift': lambda width, height: (width // 2, height - 32),
    'bunk': lambda width, height: (FLAME[0], height + FLAME[1]),
}


def lamps_of(places):
    """The middle of every flame in what stands in the wall."""
    lit = [(x, top, FLAMES[name](*size)) for name, x, top, *size in places if name in FLAMES]

    return [(x + dx, top + dy) for x, top, (dx, dy) in lit]


def diggings(height, places, *, shift=(0, 0), light, under=()):
    # the wall, and the middle of every lamp in it; `under` is what the earth lies under, each a picture
    # and its top row, and `shift` how far across and down the earth's own picture it starts
    strip = Strip(walls.WIDTH, height)
    strip.hang(earth(height, *shift), 0, 0)
    for course, top in under:
        strip.hang(course, 0, top)

    for name, x, top, *size in places:
        strip.hang(MAKERS[name](*size), x, top)

    lamps = lamps_of(places)
    shade = walls.opaque(walls.in_shade(np.asarray(strip.image.convert('RGB')), light, 0.86, lamps))

    return glowing(shade, [(x, y, 62, 46) for x, y in lamps], AMBER, 0.9, 0.1), lamps
