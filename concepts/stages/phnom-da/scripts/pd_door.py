"""Phnom Da's end door: the tower itself, from the painting `pd-door-end`.

As painted, its doorway is a sixth of its height: at the game's door size only a wall of it would be
on the screen. So it is taken apart and built again on the game's pixels: the porch, the stair and
the plinth at the doorway's size, the tower behind them a step smaller, the treads before the door,
a band of the pediment, a few courses of the wall and of two tiers taken out (`pd_quilt.py`). Whole,
it stands 129 w tall.

    ~/flux3-env/bin/python pd_door.py

writes phnom-da.png and its turned-round twin phnom-da-out.png to assets/sprites/props/doors/ and
prints the numbers src/data/doors.js needs (its `feetY` there is the porch's sill, not the foot).
"""
import numpy as np
from PIL import Image, ImageOps

from pd_art import GAME, painting
from pd_door_foot import LEDGE as LEDGE_ROW, calmed_wall, founded
from pd_door_plinth import lamp_out
from pd_door_form import formed, turning
from pd_door_light import folded, lamp_inside, sunlit
from pd_door_moss import overgrown
from pd_door_shapes import BOWL, PORCH, cut
from pd_door_wear import weathered
from pd_quilt import narrower, shorter
from pd_zone_court_loot import loot

DOORS = GAME / 'sprites/props/doors'
PICK = 'door-end'
PAINTED_WIDTH = 768
PAINT_COLOURS, COLOURS = 40, 26
# rows over the tower for the grass on its top
GRASS_ROOM = 5

# sprite pixels a painting pixel; the porch's gives a doorway 71 pixels tall
NEAR, FAR = 0.4, 0.3
# painting rows: the top of the plinth, on which the tower and the porch stand
PLINTH = 1078
# and the foot of the porch's pillars, which stand on the plinth itself, the treads before them left out
PILLARS = 1040
# painting columns: the wall just right of the porch, in both sizes one place
JOIN = (365, 370)
# painting rows and columns of the doorway's dark
DOORWAY = (233, 858, 281, 1036)

# game pixels taken out: three treads with the plinth's courses beside them, a band of the pediment,
# courses of the tower's wall, blocks of the plinth past the tower
TREADS_OUT, PEDIMENT_OUT, WALL_OUT, PLINTH_OUT = 21, 28, 40, 36
# courses out of two of the tower's tiers: how many rows, and the painting rows they lie in
TIERS_OUT = ((5, 330, 430), (5, 440, 560))
# the stair's treads on the game's pixels, a box and how far it comes down and across: the lowest,
# its foot on the ground, comes in under the third
TREADS = [
    ((40, 437, 90, 443), 21, 0), ((35, 443, 84, 450), 21, 0), ((29, 450, 79, 456), 21, 0),
    ((6, 477, 57, 485), 0, 17),
]
# the plinth's far corner behind the stair comes in with the foot
LEFT_END, LEFT_END_IN = (12, 431, 42, 450), 15
# where the plinth's near face starts, behind the treads' ends
FACE = 57


def at(scale, value):
    return round(value * scale)


def tower():
    whole = painting(PICK, at(FAR, PAINTED_WIDTH), PAINT_COLOURS)
    above = whole.crop((0, 0, whole.width, at(FAR, PLINTH)))

    lower = shorter(above, WALL_OUT, (at(FAR, 700), at(FAR, 1000)))
    for rows, first, last in TIERS_OUT:
        lower = shorter(lower, rows, (at(FAR, first), at(FAR, last)))

    return trimmed_top(lower)


def trimmed_top(picture):
    return picture.crop((0, picture.getchannel('A').getbbox()[1], picture.width, picture.height))


def plinth(near):
    canvas = Image.new('RGBA', near.size)

    left, high, right, low = LEFT_END
    canvas.alpha_composite(near.crop(LEFT_END), (left + LEFT_END_IN, high + TREADS_OUT))

    face = Image.new('RGBA', near.size)
    top = at(NEAR, PLINTH)
    face.alpha_composite(near.crop((FACE, top, near.width, near.height)), (FACE, top))
    face = shorter(face, TREADS_OUT, (at(NEAR, 1090), at(NEAR, 1200)))
    face = narrower(face, PLINTH_OUT, (at(NEAR, 420), at(NEAR, 735)))
    canvas.alpha_composite(face.crop((FACE + PLINTH_OUT, 0, face.width, face.height)), (FACE, 0))

    for box, down, across in TREADS:
        canvas.alpha_composite(near.crop(box), (box[0] + across, box[1] + down))

    return canvas


def lowered(picture, foot, down):
    """What stands over the row `foot`, `down` rows lower."""
    out = Image.new('RGBA', picture.size)
    out.paste(picture.crop((0, 0, picture.width, foot)), (0, down))

    return out


# the canvas row of the plinth's top, on which the tower, the porch and the bowl stand
LEDGE = at(NEAR, PLINTH) + TREADS_OUT
PORCH_DOWN = LEDGE - at(NEAR, PILLARS)


def building():
    near = painting(PICK, at(NEAR, PAINTED_WIDTH), PAINT_COLOURS)
    porch = shorter(cut(near, PORCH, NEAR), PEDIMENT_OUT, (at(NEAR, 560), at(NEAR, 760)))
    behind = tower()

    canvas = plinth(near)
    canvas.alpha_composite(behind, (at(NEAR, JOIN[0]) - at(FAR, JOIN[1]), LEDGE - behind.height))
    canvas.alpha_composite(lowered(porch, at(NEAR, PILLARS), PORCH_DOWN))
    canvas.alpha_composite(lowered(cut(near, BOWL, NEAR), near.height - TREADS_OUT, TREADS_OUT))

    return canvas


def stair_columns(sprite, sill):
    """The columns the hero climbs, from the lowest tread's edge to where the stair is as high as the sill."""
    solid = np.asarray(sprite.getchannel('A')) > 0
    rise = sprite.height - 1 - sill
    foot = int(np.argmax(solid[-1]))

    return [foot, foot + rise]


def door():
    whole = building()
    left, top, right, bottom = whole.getchannel('A').getbbox()
    # drawn at half scale, a door is an even number of pixels wide
    right -= (right - left) % 2
    sprite = whole.crop((left, top, right, bottom))
    hole = [at(NEAR, DOORWAY[0]) - left, at(NEAR, DOORWAY[1]) + PORCH_DOWN - top,
            at(NEAR, DOORWAY[2]) - left, at(NEAR, DOORWAY[3]) + PORCH_DOWN - top]

    lit = turning(np.asarray(sunlit(sprite)).copy())
    built = folded(Image.fromarray(lit), COLOURS)
    sprite = founded(overgrown(lamp_inside(built, hole), GRASS_ROOM))
    opening = [hole[0], hole[1] + GRASS_ROOM, hole[2], hole[3] + GRASS_ROOM]

    return sprite, {'width': sprite.width, 'feetY': LEDGE - top + GRASS_ROOM - 1, 'opening': opening,
                    'steps': stair_columns(sprite, LEDGE - top + GRASS_ROOM)}


# the sprite column the raiders' loot stands on the plinth from: the court's offset 342
LOOT = 148


def with_loot(sprite):
    """The raiders' stack before the wall, and what it throws to its right: on this door only, as the
    one the next road begins at has nothing before it any more."""
    stack = loot()
    foot = LEDGE_ROW
    values = np.asarray(sprite).copy()
    shade = values[foot - stack.height + 6:foot, LOOT + stack.width:LOOT + stack.width + 5]
    shade[..., :3] = shade[..., :3] * 0.62
    out = Image.fromarray(values)
    out.alpha_composite(stack, (LOOT, foot - stack.height))

    return out


def within_palette(values, most=250):
    """The rarest colours over `most` go to the nearest of the rest."""
    flat = values.reshape(-1, 4)
    flat[flat[:, 3] == 0] = 0
    colours, places, counts = np.unique(flat, axis=0, return_inverse=True, return_counts=True)
    order = np.argsort(-counts)
    kept, rare = order[:most], order[most:]
    into = np.arange(len(colours))
    for one in rare:
        apart = ((colours[kept].astype(float) - colours[one]) ** 2).sum(axis=1)
        into[one] = kept[apart.argmin()]

    return colours[into[places.reshape(-1)]].reshape(values.shape)


def save(sprite, name):
    """A door has only a few colours and clear, so it keeps them in a palette, at a third the bytes."""
    values = within_palette(np.asarray(sprite).copy())
    colours, indices = np.unique(values.reshape(-1, 4), axis=0, return_inverse=True)
    indexed = Image.fromarray(indices.reshape(values.shape[:2]).astype(np.uint8), 'P')
    indexed.putpalette(colours[:, :3].flatten().tolist())
    indexed.info['transparency'] = bytes(colours[:, 3].tolist())
    indexed.save(DOORS / f'{name}.png', optimize=True)


if __name__ == '__main__':
    made, numbers = door()
    save(with_loot(Image.fromarray(weathered(lamp_out(formed(calmed_wall(np.asarray(made).copy())))))), 'phnom-da')
    save(ImageOps.mirror(made), 'phnom-da-out')
    print('phnomDaDoor', numbers)
