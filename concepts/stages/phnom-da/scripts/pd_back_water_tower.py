"""The hill's one tower as the fields, the canal and the village see it. Cut out of `pd-tower-mid` and mended by hand
in the Pixelize editor, once for each size it is seen at (`by-hand/far-tower-*.png`), in the brick's own dark reds; here
the air lies over all of it alike, so that ledges, shade and doorway keep their order."""
import numpy as np
from PIL import Image

from pd_art import MISSION
from pd_back_water_kit import aired, common_colour, picture_of, pixels_of

BY_HAND = MISSION / 'by-hand'
# how far to both sides of the tower the hill's trees reach
TREES = 14


def with_tower(layer, size, place, air, share):
    """A finished layer with the tower over its hill's own: laid last, so that no other pixel of it changes."""
    tower = aired(Image.open(BY_HAND / f'far-tower-{size}.png').convert('RGBA'), air, share)

    left, top = place
    around = (left - TREES, top, left + tower.width + TREES, top + tower.height)
    out = layer.copy()
    out.paste(without_brick(layer.crop(around)), around[:2])
    out.alpha_composite(tower, place)

    return out


def without_brick(trees):
    """The hill is coloured by brightness, which leaves specks of brick in the trees beside the tower."""
    pixels = pixels_of(trees)
    solid = pixels[..., 3] > 0
    brick = solid & (pixels[..., 0] > pixels[..., 1].astype(int) + 8)
    for y, x in np.argwhere(brick):
        near = (slice(max(y - 1, 0), y + 2), slice(max(x - 1, 0), x + 2))
        if (solid & ~brick)[near].any():
            pixels[y, x, :3] = common_colour(pixels, solid & ~brick, y, x)

    return picture_of(pixels)
