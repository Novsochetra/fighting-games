"""The two raiders who leap aboard the hoist, from the galleries to its deck: how they wait and lean
out, gather at the sill, rise, tuck, reach for the deck and take the landing in their knees. Put
together from the river raiders' own frames, so face, hands and outline are theirs; written to
`assets/sprites/enemies/boarders.png`, a row for each of the four strips."""
import sys

import numpy as np
from PIL import Image

from np_art import MISSION

SPRITES = MISSION.parents[2] / 'apps/web/games/steel-and-dust-2/assets/sprites/enemies'
WIDE, TALL, FEET = 160, 96, 92
STRIPS = 7


def cell(name, row, column):
    sheet = Image.open(SPRITES / f'{name}.png').convert('RGBA')

    return np.asarray(sheet.crop((column * WIDE, row * TALL, (column + 1) * WIDE, (row + 1) * TALL))).copy()


def moved(picture, dx, dy):
    out = np.zeros_like(picture)
    rows, columns = np.nonzero(picture[..., 3])
    keep = (rows + dy >= 0) & (rows + dy < TALL) & (columns + dx >= 0) & (columns + dx < WIDE)
    out[rows[keep] + dy, columns[keep] + dx] = picture[rows[keep], columns[keep]]

    return out


def sunk(picture, first, last, by):
    """The knees taking the weight: `by` rows of the legs left out, everything over them that much lower."""
    drop = np.unique(np.linspace(first, last, by).round().astype(int))
    left = np.delete(np.arange(TALL), drop)
    out = np.zeros_like(picture)
    out[TALL - len(left):] = picture[left]

    return out


def leaned(picture, by, waist):
    """The body over the hips brought forward, most at the head, a row at a time."""
    top = np.flatnonzero(picture[..., 3].any(1))[0]
    out = picture.copy()
    for row in range(top, waist):
        out[row] = np.roll(picture[row], round(by * (waist - row) / (waist - top)), 0)

    return out


def upper(picture, waist):
    out = picture.copy()
    out[waist:] = 0

    return out


def part(picture, box):
    out = np.zeros_like(picture)
    left, top, right, bottom = box
    out[top:bottom, left:right] = picture[top:bottom, left:right]

    return out


def joined(*pictures):
    out = pictures[0].copy()
    for picture in pictures[1:]:
        solid = picture[..., 3] > 0
        out[solid] = picture[solid]

    return out


def outlined(picture):
    """Closes the dark line where two pieces were joined: a lit pixel never lies bare against the air."""
    solid = picture[..., 3] > 0
    light = picture[..., :3].astype(int).sum(-1) > 150
    bare = np.zeros_like(solid)
    for axis, step in ((0, 1), (0, -1), (1, 1), (1, -1)):
        bare |= solid & light & ~np.roll(solid, step, axis)

    out = picture.copy()
    out[bare, :3] = (22, 16, 20)

    return out


def unarmed(picture, over_body):
    """Legs without the weapon that hung across them: steel, pole and their dark line taken out, and what
    they crossed filled from the leg beside it (`over_body`), or left clear."""
    red, green, blue, solid = (picture[..., i].astype(int) for i in range(4))
    grey = (solid > 0) & (red > 84) & (green >= red - 4) & (np.abs(green - blue) < 40)
    near = np.zeros_like(grey)
    for dy in (-1, 0, 1):
        for dx in (-2, -1, 0, 1, 2):
            near |= np.roll(grey, (dy, dx), (0, 1))

    dark = (solid > 0) & (red + green + blue < 120)
    taken = grey | (near & dark)
    out = picture.copy()
    out[taken] = 0

    for _ in range(6 if over_body else 0):
        sides = [np.roll(out, step, 1) for step in (1, -1)]
        for side, other in (sides, sides[::-1]):
            fill = taken & (out[..., 3] == 0) & (side[..., 3] > 0) & (np.roll(other, 0, 1)[..., 3] > 0)
            out[fill] = side[fill]

        above = np.roll(out, 1, 0)
        fill = taken & (out[..., 3] == 0) & (above[..., 3] > 0) & (np.roll(out, -1, 0)[..., 3] > 0)
        out[fill] = above[fill]

    return out


def tidied(picture):
    """Crumbs of outline left standing alone in the air go."""
    solid = picture[..., 3] > 0
    beside = sum(np.roll(solid, (dy, dx), (0, 1)).astype(int) for dy in (-1, 0, 1) for dx in (-1, 0, 1)) - solid
    out = picture.copy()
    out[solid & (beside < 3)] = 0

    return out


def kicked(picture, box, slope):
    """A shin swung out from its knee: every row of `box` further forward than the one over it."""
    left, top, right, bottom = box
    out = picture.copy()
    out[top:bottom, left:right] = 0
    for row in range(top, bottom):
        by = round((row - top) * slope)
        piece = picture[row, left:right]
        solid = piece[..., 3] > 0
        out[row, left + by:right + by][solid] = piece[solid]

    return out


def without(picture, box):
    out = picture.copy()
    left, top, right, bottom = box
    out[top:bottom, left:right] = 0

    return out


def diver():
    idle = [cell('diver', 0, i) for i in range(4)]
    wait = [leaned(frame, 5, 66) for frame in idle]

    up = cell('diver', 5, 0)
    drawn_up = moved(unarmed(part(cell('diver', 1, 2), (40, 71, 68, 90)), True), 4, -3)
    leap = [
        sunk(leaned(cell('diver', 2, 1), 3, 66), 72, 88, 5),
        sunk(leaned(cell('diver', 2, 2), 5, 66), 70, 89, 11),
        up,
        tidied(outlined(joined(drawn_up, without(up, (40, 70, 70, 96))))),
        tidied(outlined(kicked(up, (71, 71, 84, 82), 0.42))),
        sunk(leaned(cell('diver', 2, 1), 7, 66), 69, 89, 13),
        sunk(leaned(idle[0], 3, 66), 72, 88, 5),
    ]

    return wait, leap


def oarsman():
    idle = [cell('oarsman', 0, i) for i in range(4)]
    wait = [leaned(frame, 4, 68) for frame in idle]

    up = cell('oarsman', 6, 1)
    low = cell('oarsman', 2, 6)
    tucked = moved(part(cell('oarsman', 4, 2), (55, 60, 92, 84)), 1, -3)
    stride = unarmed(part(cell('oarsman', 1, 0), (30, 66, 92, 96)), False)
    leap = [
        sunk(leaned(low, 2, 68), 74, 88, 3),
        sunk(leaned(cell('oarsman', 2, 1), 4, 68), 72, 89, 9),
        joined(up),
        tidied(outlined(joined(tucked, upper(up, 70)))),
        tidied(outlined(joined(moved(without(stride, (77, 60, 92, 80)), 2, -4), upper(up, 69)))),
        sunk(leaned(low, 6, 68), 70, 89, 10),
        sunk(low, 74, 88, 3),
    ]

    return wait, leap


def sheet():
    # the oarsman's feet stand four columns nearer than the diver's in his own sheet
    rows = [*diver(), *([moved(picture, 4, 0) for picture in strip] for strip in oarsman())]
    out = np.zeros((TALL * len(rows), WIDE * STRIPS, 4), np.uint8)
    for row, strip in enumerate(rows):
        for column, picture in enumerate(strip):
            out[row * TALL:(row + 1) * TALL, column * WIDE:(column + 1) * WIDE] = picture

    return Image.fromarray(out)


if __name__ == '__main__':
    path = sys.argv[1] if len(sys.argv) > 1 else SPRITES / 'boarders.png'
    sheet().save(path, optimize=True)
