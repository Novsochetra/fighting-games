"""What is seen in the raiders' openings that the two rides pass (sp_ride_diggings.py): not a dark shape but a room dug a
little way in. Its back wall is brick or the earth's own stones in blue-teal shade, darkest under the beam; the end of the
wall it was cut through is lit down its left side, its trodden floor is lit along the front, and the diggers left
one thing in each: baskets, a coil of rope on its peg, a root come through, a candle far in.
"""
import numpy as np
from PIL import Image

import sp_art as art
from sp_rope_coil import coil
from sp_zone_dig_masonry import Bond, Masonry

DRESS = art.GAME / 'backdrops/sambor-prei-kuk/dress'
# from the shade between the stones to a stone the light reaches
WALL = ['#1f2d34', '#293a41', '#34474c', '#415458', '#516364', '#66756f']
FLOOR = [(134, 122, 98), (98, 94, 82), (56, 62, 64)]
JAMB = [(122, 112, 94), (92, 92, 84), (62, 72, 74)]
# how much of a thing's own colour is left in there, and what the shade makes of the rest
KEPT, COOL = 0.62, np.array((0.8, 0.92, 0.94))
ROPE = [(182, 154, 104), (138, 116, 82), (90, 82, 66)]
ROOT = [(150, 150, 128), (100, 106, 96), (58, 68, 70)]
FLAME = [(255, 246, 214), (255, 206, 104), (240, 134, 48)]
WALL_DARK = (24, 34, 40)
# a candle's light in rings, the widest first: how far each reaches and what it makes of the wall
RINGS = [(18, (1.25, 1.06, 0.86)), (12, (1.7, 1.2, 0.76)), (7, (2.4, 1.5, 0.7))]


def back_wall(width, height, kind, seed):
    """Dark under the beam and in the corner by the lit side, a tone up toward the floor."""
    if kind == 'brick':
        bond = Bond(6, (9, 14), WALL, [(0, 0.22), (0.3, 0.46), (1, 0.52)], 0.5, 0.05, seed)
    else:
        bond = Bond(9, (9, 17), WALL, [(0, 0.24), (0.3, 0.44), (1, 0.5)], 0.7, 0.08, seed)

    wall = Masonry(bond, (height, width))
    wall.step += np.interp(np.arange(height), [0, 3, 8, height * 0.5, height], [-2.4, -1.6, -0.8, 0.1, 0.5])[:, None]

    return wall.picture()


def shaded(values, light=1.0):
    """A thing of the zone's dressing as it stands in there."""
    rgb = values[..., :3]
    grey = rgb @ np.array([0.3, 0.59, 0.11])
    values[..., :3] = (rgb * KEPT + grey[..., None] * (1 - KEPT)) * COOL * light
    values[values[..., 3] < 255] = 0

    return values


def dressed(name, box, light=1.0):
    return shaded(np.asarray(Image.open(DRESS / f'{name}.png').convert('RGBA').crop(box)).astype(float), light)


def lay(values, piece, x, foot):
    """`piece` with its last row on `foot`, cut where the room ends."""
    top = foot + 1 - piece.shape[0]
    for y, row in enumerate(piece):
        for i, pixel in enumerate(row):
            if pixel[3] and 0 <= top + y < values.shape[0] and 0 <= x + i < values.shape[1]:
                values[top + y, x + i] = pixel


def contact(values, left, right, foot):
    """The shade a thing stands in, on the floor and a little up the wall behind it."""
    values[foot, left:right, :3] = FLOOR[2]
    values[foot - 3:foot, right:right + 3, :3] = values[foot - 3:foot, right:right + 3, :3] * 0.74


def baskets(values, floor):
    """Three of spoil, one on the two."""
    one = dressed('di-baskets', (3, 0, 17, 14), 1.12)
    left = values.shape[1] - 36
    contact(values, left, left + 30, floor)
    for x, up in ((left, 0), (left + 15, 0), (left + 8, 10)):
        lay(values, one if up else one[:, ::-1], x, floor - up)


def coiled(values, floor):
    """Rope for the hoist, hung in turns on a peg, and a basket to go up on it."""
    left, top = values.shape[1] - 25, 12
    lay(values, coil(17, 27, ROPE, WALL_DARK).astype(float), left, top + 28)
    middle = left + 9
    values[top - 2:top + 1, middle - 2:middle + 3] = (*JAMB[0], 255)
    values[top + 1, middle - 2:middle + 3] = (*WALL_DARK, 255)
    contact(values, 6, 20, floor)
    lay(values, dressed('di-baskets', (3, 0, 17, 14), 1.12), 6, floor)


def rooted(values, floor):
    """Roots come through the back wall, and the earth they brought down."""
    random = np.random.default_rng(9)
    height, width = values.shape[:2]
    for start, long in ((width * 0.62, height - 9), (width * 0.76, height // 2)):
        x = start
        for y in range(1, long):
            x += float(random.choice([-0.7, 0, 0, 0.5])) - (0.12 if y > long * 0.5 else 0)
            wide = 3 if y < long * 0.45 else 2 if y < long * 0.8 else 1
            x = min(x, width - wide - 1)
            for i in range(wide):
                values[y, int(x) + i] = (*ROOT[min(2, i + (wide < 3) * (i > 0))], 255)

            values[y, int(x) + wide, :3] = WALL_DARK

    heap = dressed('di-soil', (0, 0, 34, 15), 1.15)
    lay(values, heap, max(2, width // 2 - 12), floor)


def candle(values, floor):
    """Far in, on the floor: small steps of its light on the wall behind it."""
    x, y = values.shape[1] // 2, floor - 5
    rows, columns = np.mgrid[:floor, :values.shape[1]]
    far = np.hypot(columns - x, (rows - y) * 0.86)
    # each ring lies in the one round it, so only what it adds is laid
    laid = np.ones(3)
    for reach, light in RINGS:
        values[:floor][far < reach, :3] *= np.array(light) / laid
        laid = np.array(light)

    values[y + 1:floor + 1, x] = (*FLOOR[0], 255)
    values[y - 1:y + 1, x] = (*FLAME[0], 255)
    values[y - 2, x], values[y - 3, x] = (*FLAME[1], 255), (*FLAME[2], 255)


THINGS = {'baskets': baskets, 'coil': coiled, 'root': rooted, 'candle': candle}


def jamb(values, random):
    """The end of the wall it was cut through, down its left side: stone by stone, each lit on its top."""
    y = 0
    while y < values.shape[0]:
        tall, wide = int(random.integers(5, 10)), int(random.integers(3, 6)) if values.shape[1] > 20 else 2
        rows = slice(y, y + tall)
        dim = 1 if y > 5 else 0.7
        values[rows, :wide, :3] = np.array(JAMB[1]) * dim
        values[y, :wide, :3] = np.array(JAMB[0]) * dim
        values[y + tall - 1:y + tall, :wide, :3] = WALL_DARK
        values[rows, wide - 1, :3] = np.array(JAMB[2]) * dim
        values[rows, wide, :3] = WALL_DARK
        y += tall


def sill(values, random):
    """Its floor, trodden: pale along the front in runs, a crumb or two on it. Gives back the row things stand on."""
    height, width = values.shape[:2]
    values[height - 5:, :, :3] = FLOOR[1]
    values[height - 5, :, :3] = FLOOR[2]
    x = 0
    while x < width:
        run = int(random.integers(3, 9))
        values[height - 3 - int(random.integers(0, 2)):height - 2, x:x + run, :3] = FLOOR[0]
        x += run + int(random.integers(0, 3))

    values[height - 1, :, :3] = FLOOR[2]

    return height - 4


def hollow(width, height, thing, kind='brick', seed=1):
    """The room, as wide and tall as its opening, for its posts and beam to stand in front of."""
    random = np.random.default_rng(seed)
    values = back_wall(width, height, kind, seed)
    values[..., 3] = 255
    floor = sill(values, random)
    jamb(values[:floor - 1], random)
    THINGS[thing](values, floor)

    return Image.fromarray(np.clip(np.rint(values), 0, 255).astype(np.uint8), 'RGBA')
