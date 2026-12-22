"""The colours of pd_dress_water.py: a material's own ramp, and each zone's air laid over it."""
import numpy as np
from PIL import Image

from pd_dress_water_finish import LUMA, split_toned

# brightness -> colour, from the zone's outline to its light
RAMPS = {
    'bark': [(0, (26, 16, 18)), (45, (60, 40, 34)), (80, (94, 68, 54)), (120, (130, 105, 83)), (165, (168, 144, 114)), (225, (208, 188, 156))],
    'timber': [(0, (14, 18, 24)), (45, (46, 48, 50)), (80, (88, 80, 70)), (120, (132, 119, 97)), (165, (176, 160, 128)), (225, (222, 208, 174))],
    'straw': [(0, (20, 18, 20)), (45, (76, 58, 40)), (80, (120, 92, 58)), (120, (162, 132, 84)), (165, (202, 174, 118)), (225, (236, 216, 166))],
    'sack': [(0, (24, 24, 22)), (45, (64, 58, 46)), (80, (104, 95, 74)), (120, (146, 135, 105)), (165, (186, 175, 140)), (225, (228, 219, 186))],
    'pot': [(0, (18, 16, 14)), (45, (62, 55, 36)), (80, (102, 88, 56)), (120, (142, 119, 75)), (165, (194, 160, 106)), (225, (232, 208, 160))],
    'clay': [(0, (20, 14, 18)), (45, (70, 40, 36)), (80, (122, 68, 48)), (120, (166, 100, 66)), (165, (206, 146, 100)), (225, (238, 206, 160))],
    'dark-clay': [(0, (16, 14, 20)), (45, (54, 42, 44)), (80, (92, 70, 62)), (120, (132, 102, 82)), (165, (180, 146, 112)), (225, (224, 200, 164))],
    'iron': [(0, (12, 14, 20)), (45, (40, 46, 54)), (80, (72, 80, 88)), (120, (108, 116, 120)), (165, (152, 158, 156)), (225, (212, 212, 200))],
    'rice': [(0, (16, 28, 22)), (45, (38, 64, 36)), (80, (72, 108, 42)), (120, (120, 152, 52)), (165, (176, 196, 82)), (225, (226, 226, 146))],
    'krama': [(0, (40, 14, 14)), (60, (134, 34, 30)), (95, (176, 52, 40)), (130, (196, 74, 54)), (190, (232, 214, 178)), (240, (246, 234, 204))],
}

FIELD_AIR = {'shadow': (52, 62, 56), 'light': (238, 230, 204), 'amount': 0.2, 'saturation': 0.88}
VILLAGE_AIR = {'shadow': (40, 54, 64), 'light': (236, 216, 180), 'amount': 0.16, 'saturation': 0.94}
ANY_AIR = {'shadow': (46, 52, 58), 'light': (240, 226, 196), 'amount': 0.1, 'saturation': 0.92}


def ramped(picture, ramp, only=None, box=None, lift=0):
    """Puts a piece, or the part of it in `box` or marked by `only`, on a material's own colours by
    brightness, so a jar is clay and not the sheet's one blue-green."""
    pixels = np.asarray(picture.convert('RGBA')).copy()

    mask = pixels[..., 3] > 0
    if only is not None:
        mask &= only(pixels)
    if box is not None:
        left, top, right, bottom = box
        inside = np.zeros(mask.shape, bool)
        inside[top:bottom, left:right] = True
        mask &= inside

    stops = RAMPS[ramp]
    levels = [level for level, _ in stops]
    bright = pixels[..., :3].astype(float) @ LUMA + lift
    toned = np.dstack([np.interp(bright, levels, [colour[i] for _, colour in stops]) for i in range(3)])
    pixels[mask, :3] = toned.round()[mask]

    return Image.fromarray(pixels)


def is_teal(pixels):
    red, green, blue = (pixels[..., i].astype(int) for i in range(3))

    return (green >= red - 6) & (blue >= red - 34) & (np.maximum(green, blue) - red < 90)


def is_sack(pixels):
    red, green, blue = (pixels[..., i].astype(int) for i in range(3))

    return (green >= red - 1) & (np.abs(green - blue) < 60)


def is_green(pixels):
    red, green, blue = (pixels[..., i].astype(int) for i in range(3))

    return (green > red + 8) & (green > blue + 26)


def is_red(pixels):
    red, green, blue = (pixels[..., i].astype(int) for i in range(3))

    return (red > green + 45) & (red > blue + 25) & (blue > green - 24)


def fields(picture):
    return split_toned(ramped(picture, 'rice', only=is_green), **FIELD_AIR)


def village(picture, ramp='timber', lift=14):
    return split_toned(ramped(picture, ramp, only=is_teal, lift=lift), **VILLAGE_AIR)


def anywhere(picture):
    return split_toned(ramped(picture, 'rice', only=is_green), **ANY_AIR)
