"""What is seen through the three low openings nothing slides past behind: a barred window under the hall's west
floor, a door beyond the store's own wall, and the breach in the wall under the raiders' shoring, with the flooded
gallery going on behind it to one lit door. Painted into the wall itself, so each is there wherever the eye stands."""
import numpy as np

from bm_kit_matter import noise
from bm_scene_pass_bond import small_stones
from bm_scene_pass_court import court
from bm_scene_pass_parts import LEFT, clear, lipped, spread

# each opening's columns between its piers and its rows down to the floor before it
BARS, DOOR, BREACH = (419, 453, 158, 193), (803, 842, 158, 193), (624, 680, 146, 201)
# a turned baluster from its head: half its width on every row, and again from the start
TURNED = (2, 2, 1, 2, 2, 2, 1, 1)
AIR_TOP = 6


def pixels(out, rows, columns, light, ink='slate'):
    """`light` over a part of the wall, an offset of the zone for each column."""
    part = np.s_[rows[0]:rows[1], columns[0] - LEFT:columns[1] - LEFT]
    out.light[part], out.ink[part] = light, ink


def walled(out, box, base):
    """The stones of the wall behind, in the shade of the floor over them and wet along their foot."""
    left, right, top, foot = box
    stones = spread(small_stones(base=base, bite=0.7), right - left, foot - top, left, top + 90)
    down = np.arange(foot - top)[:, None]
    light = stones.light - 0.12 * np.clip(1 - down / 9, 0, 1) - 0.05 * (down > foot - top - 6)
    pixels(out, (top, foot), (left, right), np.clip(light, 0.08, 0.7))


def framed(out, box, lit_from):
    """The stone round an opening: its head in shade, the jamb that is turned to the light pale, a sill that takes it."""
    left, right, top, foot = box
    pixels(out, (top - 5, foot + 4), (left - 4, right + 4), 0.4)
    pixels(out, (top - 5, top - 4), (left - 4, right + 4), 0.66)
    pixels(out, (top - 4, foot + 3), (left - 4, left - 3), 0.58)
    pixels(out, (top - 5, foot + 4), (right + 3, right + 4), 0.1)
    pixels(out, (top - 1, top), (left - 1, right + 1), 0.06)
    bright, dark = ((right, right + 1), (left - 1, left)) if lit_from == 'left' else ((left - 1, left), (right, right + 1))
    pixels(out, (top, foot), bright, 0.8)
    pixels(out, (top, foot), dark, 0.12)
    pixels(out, (foot, foot + 1), (left - 3, right + 3), 0.92)
    pixels(out, (foot + 1, foot + 2), (left - 3, right + 3), 0.6)
    pixels(out, (foot + 2, foot + 4), (left - 4, right + 4), 0.14)


def aired(out, box, seed, tone=0.0, **look):
    """The court through an opening, in its own few values."""
    left, right, top, foot = box
    view = court(right - left, foot - top, seed=seed, **look)
    pixels(out, (top, foot), (left, right), np.clip((view + tone) / AIR_TOP, 0, 1), 'air')


def lane(out, span, rows, bright, seed):
    """The day of a door on wet paving: broken bars that spread and fade the nearer they come."""
    random = np.random.default_rng(seed)
    for row in range(*rows):
        down = (row - rows[0]) / max(1, rows[1] - rows[0])
        half = (span[1] - span[0]) / 2 * (1 + 0.5 * down)
        middle = (span[0] + span[1]) / 2 + random.uniform(-1, 1)
        for first, last in ((middle - half, middle - half * random.uniform(0, 0.3)), (middle + half * random.uniform(0.1, 0.4), middle + half)):
            if random.random() < 0.85 - 0.4 * down and last - first > 1:
                pixels(out, (row, row + 1), (round(first), round(last)), bright - 0.3 * down, 'wet')


def bars(out):
    """Three stone balusters in their frame, the day behind them, its light on the sill and on the wet floor."""
    left, right, top, foot = BARS
    walled(out, BARS, 0.36)
    window = left + 5, right - 5, top + 6, foot - 11
    framed(out, window, 'left')
    aired(out, window, 5, -1.1, foot=None, tree=None, top_leaves=((0.1, 0.1), (0.9, 0.9)))
    for middle in range(window[0] + 4, window[1], 8):
        for row in range(window[2], window[3]):
            half = TURNED[(row - window[2]) % len(TURNED)] if window[2] + 1 < row < window[3] - 2 else 3
            pixels(out, (row, row + 1), (middle - half, middle + half + 1), 0.34)
            pixels(out, (row, row + 1), (middle - half, middle - half + 1), 0.62)
            pixels(out, (row, row + 1), (middle + half, middle + half + 1), 0.16)

        pixels(out, (window[2], window[2] + 2), (middle - 3, middle + 4), 0.2)

    lane(out, (window[0] + 3, window[1] + 2), (foot - 3, foot), 0.7, 4)


def door(out):
    """The store goes on behind its own wall: a door in the next, a step before it, and the day beyond that."""
    left, right, top, foot = DOOR
    walled(out, DOOR, 0.33)
    opening = left + 16, right - 9, top + 7, foot - 4
    framed(out, opening, 'right')
    aired(out, opening, 14, -0.9, foot=(0.75, 0.96), lean=0.0, tree=0.1, top_leaves=((0.9, 0.0),))
    pixels(out, (foot - 3, foot - 2), (opening[0] - 7, opening[1] + 6), 0.8)
    pixels(out, (foot - 2, foot - 1), (opening[0] - 7, opening[1] + 6), 0.46)
    lane(out, (opening[0] - 4, opening[1] - 2), (foot - 1, foot), 0.8, 8)

    # what is left of its lintel leans beside it
    for row in range(16):
        first = left + 3 + row // 5
        pixels(out, (foot - 18 + row, foot - 17 + row), (first, first + 7), 0.44 - 0.012 * row)
        pixels(out, (foot - 18 + row, foot - 17 + row), (first, first + 2), 0.68)
        pixels(out, (foot - 18 + row, foot - 17 + row), (first + 6, first + 7), 0.1)

    pixels(out, (foot - 18, foot - 17), (left + 3, left + 9), 0.86)


# the gallery beyond the breach: the row its water starts on, its columns as (middle, half a width, foot), its door
LINE, COLUMNS, FAR_DOOR = 181, ((632, 4, 187), (671, 5, 188)), (645, 657, 160, 180)


def breach(out):
    """Under the shoring the wall has gone too: two squat columns in the water, a door far behind between them and
    its light all the way down into the hole in the floor."""
    left, right, top, foot = BREACH
    x, y = np.arange(left, right)[None].astype(float), np.arange(top, foot)[:, None].astype(float)
    middle = (FAR_DOOR[0] + FAR_DOOR[1]) / 2
    near = np.clip(1.25 - np.hypot((x - middle) / 27, (y - 170) / 25), 0, 1)
    stones = spread(small_stones(base=0.34, bite=0.6), right - left, foot - top, left, 30).light
    pixels(out, (top, foot), (left, right), np.clip(stones * (0.75 + 0.75 * near), 0.1, 0.62))

    streaks = noise((right - left, foot - top), (13, 1.4), 12)
    water = 0.3 + 0.34 * near + 0.16 * (streaks > 0.45) - 0.1 * (streaks < -0.5)
    pixels(out, (LINE, foot), (left, right), water[LINE - top:], 'wet')
    pixels(out, (LINE, LINE + 1), (left, right), 0.66, 'wet')

    framed(out, (*FAR_DOOR[:3], FAR_DOOR[3] - 3), 'left')
    aired(out, (*FAR_DOOR[:3], FAR_DOOR[3] - 3), 3, 0.0, foot=None, tree=0.12, top_leaves=((0.9, 0.05),))
    lane(out, FAR_DOOR[:2], (LINE + 1, foot), 0.94, 5)

    for middle, half, stands in COLUMNS:
        column(out, middle, half, (top, stands))


def column(out, middle, half, rows):
    """A plain shaft on a wider foot, the side that is turned to the door in its light, and broken up in the water."""
    top, foot = rows
    toward = 1 if middle < sum(FAR_DOOR[:2]) / 2 else -1
    for row in range(top, foot + 8):
        wet = row >= foot
        if wet and (row - foot) % 3 == 2:
            continue

        wide = half + (2 if foot - 4 <= row < foot else 1 if foot - 6 <= row < foot - 4 else 0)
        sway = round(np.sin(row * 1.7)) if wet else 0
        ink = 'wet' if wet else 'slate'
        pixels(out, (row, row + 1), (middle - wide + sway, middle + wide + 1 + sway), 0.2 if wet else 0.3, ink)
        side = middle + toward * wide + sway
        if not wet:
            pixels(out, (row, row + 1), (min(side, side - toward), max(side, side - toward) + 1), 0.64, ink)

    pixels(out, (foot - 4, foot - 3), (middle - half - 2, middle + half + 3), 0.6)


# how far each stone round the breach stands into it, from its top down: at its left and at its right
LIPS = ((9, 5), (4, 8), (7, 2), (1, 6), (5, 4))


def lipped_round(out, masonry):
    """The ends of the wall's own courses on both sides of the breach, one after the other."""
    left, right, top, _ = BREACH
    for i, (first, last) in enumerate(LIPS):
        rows = top + i * 9, min(top + i * 9 + 9, LINE + 2)
        for at, wide, end in ((left, first, left + first - 1), (right - last, last, right - last)):
            pixels(out, rows, (at, at + wide), masonry.light[rows[0]:rows[1], at - LEFT:at - LEFT + wide])
            pixels(out, rows, (end, end + 1), 0.72)
            pixels(out, (rows[1] - 1, rows[1]), (at, at + wide), 0.07)

    return out


def seen_through(out, masonry):
    for draw in (bars, door, breach):
        draw(out)

    return lipped_round(out, masonry)
