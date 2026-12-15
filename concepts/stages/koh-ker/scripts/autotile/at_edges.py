"""Block edges, as a hand-made tileset draws them: every open side of a block has a dark outline
with a lit rim inside it on the sunny left and a shade on the right, every outer corner is rounded,
and the top's grass mat wraps over the rounded corner and drips a few pixels down the side, so a
step or a riser reads as the edge of a block and never as earth cut through.

A `look` is the kit's own colours for this: its `outline` (its darkest), its `grass` (dark, middle
and light of its top mat), how deep its `mat` is under the walk line, and how far its `drips` run.
"""
import random

import numpy as np

CELL = 16
# a side's edge: the flat bands inside the outline (`lit` on the left, `shade` on the right), the
# softer step inside them (left, right), and how many columns past that are calmed; a kit may
# carry its own (`edge` in at_kits.py)
EDGE = {'lit': (1.3,), 'shade': (0.66,), 'soft': (1.12, 0.86), 'calm': 0}
CALM = 0.55
# how much shorter each drip is than the outermost one, column by column in from the side
DRIP_STEPS = (0, 0, 1, 2, 4)
TOP_RADIUS, BOTTOM_RADIUS = 4, 3


def tinted(pixel, factor):
    out = pixel.copy()
    out[:3] = np.clip(pixel[:3].astype(np.float64) * factor, 0, 255).astype(np.uint8)

    return out


def columns_of(side, count):
    return tuple(range(count)) if side == 'left' else tuple(CELL - 1 - i for i in range(count))


def sided(cell, side, look):
    # the outline down the open side, flat bands of lit (left) or shaded (right) colour inside it so
    # the edge reads clean over a busy texture, a softer step inside those, and past that the
    # texture calmed toward its middle colour for a few columns, so nothing busy crowds the edge
    style = look.get('edge') or EDGE
    flats = style['lit'] if side == 'left' else style['shade']
    soft = style['soft'][0 if side == 'left' else 1]
    edge, *inner = columns_of(side, 2 + len(flats) + style['calm'])
    middle = np.median(cell[cell[..., 3] > 0][:, :3], axis=0)
    out = cell.copy()
    for y in range(CELL):
        # a row of paint gets its whole edge, even where the painting's own rim was keyed thin
        if not out[y, list(inner), 3].any():
            continue

        for column in (edge, *inner):
            if not out[y, column, 3]:
                out[y, column] = [*np.rint(middle).astype(np.uint8), 255]
        for column, flat in zip(inner, flats):
            out[y, column, :3] = np.clip(middle * flat, 0, 255).astype(np.uint8)
        out[y, inner[len(flats)]] = tinted(out[y, inner[len(flats)]], soft)
        for column in inner[len(flats) + 1:]:
            calmed = out[y, column, :3] * (1 - CALM) + middle * CALM
            out[y, column, :3] = np.clip(np.rint(calmed), 0, 255).astype(np.uint8)
        out[y, edge] = look['outline']

    return out


def footed(cell, outline):
    out = cell.copy()
    for x in range(CELL):
        if out[CELL - 1, x, 3]:
            out[CELL - 2, x] = tinted(out[CELL - 2, x], 0.74)
            out[CELL - 1, x] = outline

    return out


def corner_mask(radius, side, top):
    # the pixels a rounded corner of `radius` leaves out, and the ring of its outline
    gone, ring = [], []
    for dy in range(radius):
        for dx in range(radius):
            reach = (radius - dx - 0.5) ** 2 + (radius - dy - 0.5) ** 2
            place = (dy if top else CELL - 1 - dy, dx if side == 'left' else CELL - 1 - dx)
            if reach > radius ** 2:
                gone.append(place)
            elif reach > (radius - 1.3) ** 2:
                ring.append(place)

    return gone, ring


def rounded(cell, side, top, colour):
    out = cell.copy()
    gone, ring = corner_mask(TOP_RADIUS if top else BOTTOM_RADIUS, side, top)
    for y, x in gone:
        out[y, x] = 0
    for y, x in ring:
        if out[y, x, 3]:
            out[y, x] = colour

    return out


def wrapped(cell, side, look, drips, seed):
    # the mat carried over the corner and down the side face in uneven drips, its own dark at the
    # outline, its light on the sunny rim
    out = cell.copy()
    chooser = random.Random(seed)
    dark, middle, light = look['grass']
    lit = light if side == 'left' else middle
    for i, column in enumerate(columns_of(side, len(DRIP_STEPS))):
        length = min(CELL, look['mat'] + max(0, chooser.randint(*drips) - DRIP_STEPS[i]))
        for y in range(length):
            if out[y, column, 3]:
                out[y, column] = dark if i == 0 or y == length - 1 else lit if i == 1 else middle

    return out


def top_corner(cell, side, look, drips, seed=3):
    # no drips: the side keeps its full rim from the corner down (earth's 8 px risers)
    out = sided(cell, side, look)
    if drips is not None:
        out = wrapped(out, side, look, drips, seed)

    return rounded(out, side, True, look['grass'][0])


def bottom_corner(cell, side, look, seed=5):
    # rounded under, with a little moss caught on the round
    out = rounded(footed(sided(cell, side, look), look['outline']), side, False, look['outline'])
    chooser = random.Random(seed)
    for column in columns_of(side, 7)[BOTTOM_RADIUS:]:
        if chooser.random() < 0.5 and out[CELL - 1, column, 3]:
            out[CELL - 1, column] = look['grass'][0]
            out[CELL - 2, column] = look['grass'][1]

    return out


def filleted(cell, corner, outline):
    # an inner corner: the two outlines that meet at it joined by a rounded fillet in its quarter
    out = cell.copy()
    top, side = corner
    y = 0 if top else CELL - 1
    x = 0 if side == 'left' else CELL - 1
    step_y = 1 if top else -1
    step_x = 1 if side == 'left' else -1
    for dy, dx in ((0, 0), (0, 1), (1, 0)):
        out[y + dy * step_y, x + dx * step_x] = outline

    return out
