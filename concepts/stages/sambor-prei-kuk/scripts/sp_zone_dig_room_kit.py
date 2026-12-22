"""The bare opening and its shoring that every one of the raiders' unlit rooms is built from (sp_zone_dig_rooms.py)."""
import numpy as np
from PIL import Image

import sp_ride_hollow as inside
from sp_layers_east import toned
from sp_layers_east_walls import beam, post
from sp_zone_dig_draw import LOG, SHADE, lay


def numbers(image):
    return np.asarray(image.convert('RGBA')).astype(float)


def pictured(values):
    return Image.fromarray(np.clip(np.rint(values), 0, 255).astype(np.uint8), 'RGBA')


def room(width, height, kind, seed, dim=1.0):
    """A bare opening: its back wall, the end of the wall it was cut through, its floor. And the floor's row."""
    values = inside.back_wall(width, height, kind, seed)
    values[..., 3] = 255
    values[..., :3] *= dim
    random = np.random.default_rng(seed)
    floor = inside.sill(values, random)
    inside.jamb(values[:floor - 1], random)

    return values, floor


def stand(values, piece, x, foot):
    """`piece` on the floor or a shelf, its shade on the wall right of it."""
    top = foot + 1 - piece.shape[0]
    solid = piece[..., 3] > 0
    for y, x0 in zip(*np.nonzero(solid)):
        row, column = top + y, x + x0 + 2
        if row < values.shape[0] and column < values.shape[1] and not solid[y, min(piece.shape[1] - 1, x0 + 2)]:
            values[row, column, :3] *= 0.8

    lay(values, piece, (top, x))


def plank(values, left, right, top):
    """A shelf on two pegs let into the wall."""
    values[top, left:right] = (*LOG[4], 255)
    values[top + 1, left:right] = (*LOG[2], 255)
    values[top + 2, left:right, :3] = values[top + 2, left:right, :3] * 0.5 + SHADE * 0.4
    for x in (left + 4, right - 7):
        values[top + 2:top + 5, x:x + 3] = (*LOG[1], 255)
        values[top + 2:top + 4, x, :3] = LOG[3]


def shored(values, width, height, tops=(0, 0)):
    """Two posts and the beam they hold, in front of the room laid 11 in from the left."""
    canvas = np.zeros((height, width, 4))
    lay(canvas, values, (6, 11))
    for x, top in ((1, tops[0]), (width - 12, tops[1])):
        lay(canvas, numbers(toned(post(height - top), 0.62).crop((3, 0, 14, height - top))), (top, x))

    lay(canvas, numbers(toned(beam(width), 0.66)), (0, 0))

    return canvas


def ragged_rim(values, seed):
    """The hole's own sides, broken a stone at a time."""
    random = np.random.default_rng(seed)
    height, width = values.shape[:2]
    for y in range(0, height, 5):
        left, right = int(random.integers(0, 5)), int(random.integers(0, 5))
        values[y:y + 5, :left] = 0
        values[y:y + 5, width - right:] = 0
