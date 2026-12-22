"""The old sluice of the fields, built of its own painting's stones at their own pixels."""
import numpy as np
from PIL import Image

from pd_dress_water_finish import few, no_pink, split_toned
from pd_dress_water_paint import FIELD_AIR
from pd_dress_water_tools import own

SLUICE = 'tile-fields-sluice'


def aged(piece):
    """The sluice's brick is a fresh orange: older, wetter, in the fields' light."""
    return split_toned(piece, FIELD_AIR['shadow'], FIELD_AIR['light'], 0.24, 0.74)


def culvert():
    """The brick culvert in the dike's face: behind its arch the tunnel goes on, brick in shade with
    water on its floor, never a flat black hole. Its sides are toothed, as broken brickwork ends."""
    arch = aged(no_pink(own(SLUICE, (80, 72, 135, 114))))
    pixels = np.asarray(arch).copy()
    height, width = pixels.shape[:2]
    rows, columns = np.mgrid[0:height, 0:width]
    hole = (pixels[..., 3] == 0) & (columns > 8) & (columns < width - 9)
    courses = pixels[:, :9, :3].astype(float)
    plain = courses[pixels[:, :9, 3] > 0].mean(0)
    for row in range(height):
        inside = np.nonzero(hole[row])[0]
        for x in inside:
            depth = min(x - inside.min(), inside.max() - x, 7)
            # what lies back there is seen soft, and the water on the floor throws the day up at it
            brick = plain + (courses[(row + 3) % height, x % 9] - plain) * 0.45
            day = np.clip((row - height + 20) / 14, 0, 1) ** 1.6 * 0.3
            shade = brick * (0.48 - 0.03 * depth) + np.array((12, 15, 14))
            pixels[row, x] = (*(shade + (np.array((150, 140, 116)) - shade) * day).round(), 255)
    for i, colour in enumerate(((150, 140, 116), (112, 98, 70), (98, 84, 58), (92, 78, 54), (86, 73, 50), (82, 69, 48))):
        pixels[height - 6 + i, hole[height - 6 + i], :3] = colour
    for course, bite in enumerate((5, 0, 7, 2, 0, 6, 3, 7, 1, 5, 0)):
        pixels[course * 4:course * 4 + 4, :bite] = 0
        pixels[course * 4:course * 4 + 4, width - (bite * 3) % 8:] = 0

    return few(Image.fromarray(pixels), 24)


def built_pieces():
    return {
        'culvert': culvert(),
    }
