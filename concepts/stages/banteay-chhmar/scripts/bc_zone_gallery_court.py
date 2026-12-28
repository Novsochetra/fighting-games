"""The court behind the Carved Gallery, and past the wall's broken end what its last arches frame: the
sorting yard far below in the raiders' lamplight, across the inner moat (`gallery-yard`). It is the
yard's own two planes at half their size, so the next zone is known when one comes to it.
"""
import numpy as np
from PIL import Image

from bc_art import LAYERS, graded, put, save
from bc_ec_lib import small
from bc_layers_temple_yard import yard_far, yard_mid

# where the court's ground breaks off, always behind the wall's end as the camera goes by
EDGE = 1276
LOW = 146
HAZE, LAMP = (104, 126, 132), (255, 214, 128)


def far_yard():
    """Its far wall over its ground with the stacks, the shed and the tripod."""
    wall = small(yard_far().crop((0, 88, 500, 208)), 0.5, 20)
    ground = small(yard_mid().crop((110, 48, 618, 200)), 0.5, 32)
    canvas = Image.new('RGBA', (1480 - EDGE, 216))
    put(canvas, wall, 0, 194)
    put(canvas, ground.crop((0, 0, 1480 - EDGE, ground.height)), 0, 206)

    return hazed(graded(canvas, (0.98, 1.02, 0.98), 0.8))


def hazed(picture):
    """Dusk between here and there: the small stones melt together, the lamps burn through."""
    values = np.asarray(picture).astype(float)
    red, green, blue = values[..., 0], values[..., 1], values[..., 2]
    solid = values[..., 3] > 0
    burning = solid & (red > 172) & (red > blue + 44)
    near = solid & ~burning & (red > blue + 34) & (green > 110)
    share = np.where(near, 0.1, 0.24)[..., None] * (solid & ~burning)[..., None]
    values[..., :3] += (np.array(HAZE) - values[..., :3]) * share
    values[burning, :3] = LAMP

    return Image.fromarray(values.round().astype(np.uint8))


def court():
    values = np.asarray(Image.open(LAYERS / 'gallery-court.png').convert('RGBA')).copy()
    values[LOW - 24:, EDGE:] = 0
    whole = Image.fromarray(values)
    whole.alpha_composite(far_yard(), (EDGE, 0))

    return whole


if __name__ == '__main__':
    save(court(), 'gallery-yard.png')
