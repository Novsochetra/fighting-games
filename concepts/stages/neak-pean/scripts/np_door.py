"""Neak Pean's end door, the low gate pavilion at the far end of the Island (`chatgpt/rework/i-gate-first`): its brick
worn from red to brown, its sandstone toward the sanctuary's honey grey, put onto the game's pixels, two of
them to a world pixel, and written with its turned-round twin to assets/sprites/props/doors/. Behind its
doorway goes on a shaded walk under trees, along an old wall (`chatgpt/rework/o-far`).
Prints the numbers src/data/doors.js needs.

    PYTHONDONTWRITEBYTECODE=1 ~/flux3-env/bin/python np_door.py
"""
import numpy as np
from PIL import Image, ImageOps

from np_art import GAME, MISSION, graded, trimmed
from np_settle import settled
from np_zone_island_kit import picture_of, reworked, unplummed, values_of

NAME = 'i-gate-first'
DOORS = GAME / 'sprites/props/doors'
# the painting's 1470 columns at 4.6 of them to a pixel
WIDE, COLOURS = 320, 60
# a little of noon on the dark stone; how much of its red the brick keeps, and what light turns it brown
SUN, WORN, BROWN = (1.1, 1.08, 1.0), 0.66, (0.96, 1.08, 1.12)
# the sandstone of its frame and pediment
HONEY = (1.2, 1.08, 1.14)
# the walk behind the doorway: its painting's width, the column and row it is seen from, and its shade
WALK_WIDE, WALK, SHADE, DIM = 256, (44, 94), (0.62, 0.66, 0.64), 0.8
# a row and a column inside the doorway, clear of the lamp that hangs in it
INSIDE = (150, 90)
# the rows and columns the marigolds hang in, and the ember of the hanging lamp, in the painting on the
# game's pixels; and how much the ember glows
GARLAND, EMBER = (slice(70, 125), slice(78, 126)), (slice(100, 118), slice(122, 138))
GLOW = (1.12, 1.1, 1.0)


def garlanded(small):
    """The marigolds and the lamp's ember in the orange they are painted in: with so little of it in so much
    red stone the fold to a few colours turns them red."""
    source = Image.open(MISSION / 'chatgpt/rework' / f'{NAME}.png').convert('RGB')
    painted = np.asarray(source.resize(small.size, Image.BOX)).astype(float)
    red, green, blue = (painted[..., i] for i in range(3))
    orange = (red > 105) & (green > red * 0.36) & (blue < green * 0.62) & (blue < red * 0.3)
    values = values_of(small)
    for box, light in ((GARLAND, 1), (EMBER, GLOW)):
        hung = orange[box] & (values[box][..., 3] > 0)
        values[box][hung, :3] = np.round(painted[box][hung] / 24) * 24 * light

    return picture_of(values)


def worn(picture):
    """Old brick and old sandstone, each by a light of its own; the marigolds and the leaves stay."""
    values, brown, honey = (values_of(one) for one in (picture, graded(picture, BROWN, WORN), graded(picture, HONEY)))
    red, green, blue = (values[..., i] for i in range(3))
    gold = (red > green * 1.45) & (green > blue * 1.9)
    brick = (red > green * 1.45) & ~gold
    stone = (red >= green) & ~brick & ~gold
    for mask, light in ((brick, brown), (stone, honey)):
        values[mask] = light[mask]

    return picture_of(values)


def gate():
    whole = trimmed(graded(worn(unplummed(garlanded(reworked(NAME, WIDE, COLOURS)))), SUN))

    return whole.crop((whole.width % 2, 0, whole.width, whole.height))


def with_walk(sprite, opening):
    """The gate with the walk behind it, wherever it was clear between its posts."""
    left, top, right, foot = opening
    # beside the garland the doorway is a row higher than where it is measured, and so is its sill
    top, foot = top - 2, foot + 2
    painted = graded(reworked('o-far', WALK_WIDE, 32, False), SHADE, DIM)
    seen = values_of(sprite)
    view = values_of(painted.crop((*WALK, WALK[0] + right - left, WALK[1] + foot - top)))
    hole = seen[top:foot, left:right]
    clear = hole[..., 3] == 0
    hole[clear] = view[clear]

    return picture_of(seen)


def opening_of(sprite):
    def reach(line, start, step):
        at = start
        while line[at + step]:
            at += step

        return at

    clear = np.asarray(sprite)[..., 3] == 0
    row, column = INSIDE
    left, right = reach(clear[row], column, -1), reach(clear[row], column, 1) + 1
    top, foot = reach(clear[:, column], row, -1), reach(clear[:, column], row, 1) + 1

    return [left, top, right, foot]


def steps_of(sprite, sill):
    """The columns the hero climbs over, from the first step's foot to the first as high as the sill, and
    never steeper than one to one, as at the other roads' doors."""
    solid = np.asarray(sprite)[..., 3] > 0
    tops = np.where(solid.any(0), solid.argmax(0), sprite.height)
    foot = int(np.flatnonzero(solid.any(0))[0])

    return [foot, int(max(np.flatnonzero(tops <= sill)[0], foot + sprite.height - 1 - sill))]


if __name__ == '__main__':
    sprite = gate()
    opening = opening_of(sprite)
    sprite = with_walk(settled(sprite, 0.016), opening)
    sprite.save(DOORS / 'neak-pean.png', optimize=True)
    ImageOps.mirror(sprite).save(DOORS / 'neak-pean-out.png', optimize=True)
    print('neakPeanDoor', {'width': sprite.width, 'feetY': sprite.height - 1, 'opening': [int(side) for side in opening],
                           'steps': steps_of(sprite, opening[3])})
