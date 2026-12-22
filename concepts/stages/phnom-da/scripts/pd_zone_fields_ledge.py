"""The low banks of young rice in the near water before the landing."""
import numpy as np
from PIL import Image

from pd_art import home
from pd_kit_matter import noise
from pd_zone_fields_piers import stepped
from pd_zone_fields_tools import blank, picture

FOAM, UNDER = (206, 206, 190), (70, 60, 42)


def ledge(name, frame, seed):
    """A low bank of young rice standing in the near water: its foot worn uneven, a broken line of foam
    on it, its shade on the water under that."""
    bank = np.asarray(Image.open(home(f'dress/fields-bank-{name}-{frame}.png')).convert('RGBA'))
    height, width = bank.shape[:2]
    out = np.concatenate([bank, blank(width, 4)])
    # nearer the eye than the path, so a shade darker: the path stays the brightest line
    out[..., :3] = (out[..., :3] * np.array((0.84, 0.86, 0.84))).round().astype(np.uint8)
    worn = stepped(width, seed, 0, 3, (3, 8)) + np.where(np.minimum(np.arange(width), np.arange(width)[::-1]) < 4, 2, 0)
    foam = noise((max(32, width), 16), (5, 3), seed + 1)[0, :width]
    for x in range(width):
        foot = height - worn[x]
        out[foot:, x] = 0
        if not out[foot - 1, x, 3]:
            continue
        out[foot - 2:foot, x, :3] = (out[foot - 2:foot, x, :3] * 0.72).astype(np.uint8)
        out[foot, x] = (*FOAM, 230) if foam[x] > 0.1 else (*UNDER, 200)
        out[foot + 1, x] = (*UNDER, 150)
        if (x + frame) % 7 < 4:
            out[foot + 2, x] = (*UNDER, 90)

    return picture(out)
