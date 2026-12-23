"""Decks a fighter stands on, each drawn whole: `WALK` is the row his feet are on. What holds a deck
up stands 48 or 40 under it, as the grounds they are set over ask."""
import numpy as np

from bm_props_bits import beam, cord
from bm_props_matter import blank, lay, put
from bm_props_parts import girt, knot, petals, roped, shaded
from bm_props_ropes import laid
from bm_props_shapes import stone
from bm_props_wood import bamboo, board, upright
from bm_props_worn import chipped, overgrown, stained, sunlit


def spliced_post(out, x, top):
    """A post that came up short: a board nailed and roped over the joint."""
    put(shaded(out, (x + 7, top, x + 10, top + 16), 0.2), upright(board, 6, 16, x, base=0.66), 'new_timber', x + 3, top)
    for y in (top + 2, top + 11):
        girt(out, y, x - 1, x + 10, thick=2)

    out.light[top + 7, x:x + 3], out.ink[top + 7, x:x + 3] = 0.05, 'new_timber'

    return out


def loading_deck(width=80, tall=40):
    """New boards on squared posts, wide enough to set blocks on: a pair of struts in one bay, one long brace
    in the other, the end of a rope left hanging."""
    out = blank(width, tall + 1)
    posts = (3, width // 2 - 5, width - 11)
    beam(out, (posts[0] + 8, 26), (posts[0] + 19, 12), 4.4, 'new_timber', 7, base=0.42)
    beam(out, (posts[1] + 1, 23), (posts[1] - 9, 12), 4.4, 'new_timber', 8, base=0.38)
    beam(out, (posts[1] + 7, 33), (posts[2] + 1, 12), 4.8, 'new_timber', 9, base=0.42)
    for i, x in enumerate(posts):
        put(out, upright(board, 8, tall - 6, 40 + i, base=0.56 - 0.04 * i), 'new_timber', x, 7)
        put(out, stone(12, 5, 50 + i, base=0.5, wear=0), 'stone', x - 2, tall - 4)

    spliced_post(out, posts[1], 18)
    put(out, board(width - 2, 7, 45, base=0.54), 'new_timber', 1, 6)
    shaded(out, (2, 13, width - 2, 16), 0.24)
    plank_ends(out, width, 3, low=6)
    for x in posts:
        knot(out, x + 1, 8)

    cord(out, (posts[2] + 2, 13), (posts[2] + 1, 20))

    return cord(out, (posts[2] + 1, 20), (posts[2] + 2, 27), light=0.6)


def plank_ends(out, width, seed, ink='new_timber', wides=(7, 11), tall=7, low=None):
    """Boards or split canes laid across, their pale ends toward us; the wide ones are nailed, and the one
    numbered `low` has sunk a pixel."""
    random = np.random.default_rng(seed)
    x, number = 0, 0
    while x < width - 1:
        wide = int(random.integers(*wides))
        wide = wide if width - 1 - x - wide >= wides[0] else width - 1 - x
        face = stone(wide + 1, tall, seed + x, base=0.66 + random.uniform(-0.07, 0.07), corner=0, wear=0, rough=0.06)
        if tall > 6:
            face[3, 2:-2] -= 0.12
            face[3, (wide + 1) // 2] = 0.2

        put(out, face, ink, x, 1 if number == low else 0)
        x, number = x + wide, number + 1

    return out


def shelf(up):
    """A plank shelf slung on two ropes `up` long, a cleat under each end."""
    out = blank(48, up + 10)
    for x in (5, 40):
        put(out, laid(up + 2, 4, 0.6).T, 'rope', x, 0)
        out.light[:up + 2, x + 3] = 0.1

    put(out, board(48, 7, 61, base=0.64), 'new_timber', 0, up)
    for x in (3, 38):
        put(out, stone(8, 5, x, base=0.46, wear=0), 'new_timber', x, up + 5)
        knot(out, x + 1, up - 5)

    return out


def lintel_ledge(tall=48):
    """A lintel across two standing stones in the court, level enough to jump to."""
    out = blank(48, tall + 1)
    for i, (x, wide) in enumerate(((4, 13), (31, 13))):
        y = 14
        for j, high in enumerate((13, 11, tall + 1 - 14 - 23)):
            slip = (j + i) % 2
            face = stone(wide - slip, high + 1, 70 + i * 5 + j, base=0.5 - 0.04 * j, wear=1)
            put(out, face, 'odd_stone' if (i, j) == (1, 1) else 'stone', x + slip, y)
            y += high

    lay(out, petals(48, 78), 0, 5)
    put(out, stone(48, 7, 77, base=0.6, wear=1), 'stone')
    shaded(out, (3, 16, 46, 19), 0.24)

    chipped(out, (47, 15, 3), (0, 6, 2), (43, 48, 3), seed=5)
    stained(stained(out, 7, 17, 20, 4), 38, 20, 13, 7)

    return overgrown(sunlit(out, 4, 0.5), (8, 12), (6, 4), 3)


# where the water shows along the foot of a pontoon: (from, how long), broken where the floats bite into it
WATER_LINES = {48: ((1, 9), (13, 4), (19, 7), (31, 3), (36, 8)), 80: ((1, 11), (15, 5), (22, 3), (29, 9), (43, 4), (50, 8), (62, 3), (68, 7))}
LASHINGS = {48: (9, 33), 80: (7, 31, 62)}


def pontoon(width):
    """The raiders' new walk on the water: board ends on long floats, lashed, wet at its foot."""
    out = blank(width, 15)
    joint = width * 5 // 8
    put(out, bamboo(width - joint - 2, 6, 85, base=0.4), 'bamboo', joint, 7)
    put(out, bamboo(joint + 3, 7, 81, base=0.48), 'bamboo', 1, 7)
    shaded(out, (2, 8, width - 2, 9), 0.2)
    plank_ends(out, width, 5, low=width // 16)
    for x in LASHINGS[width]:
        roped(out, x, 5, 14, thick=3)
        knot(out, x - 1, 6)

    for start, long in WATER_LINES[width]:
        out.ink[13, start:start + long] = 'water_moat'
        out.light[13, start:start + long] = np.linspace(0.95, 0.5, long)

    return out
