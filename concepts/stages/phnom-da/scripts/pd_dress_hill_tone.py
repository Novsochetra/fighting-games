"""The hill's colours: each zone's temperature, its deepest shade, and the ramps of its own ground,
so that a stone from another sheet is the same stone as the road."""
import numpy as np
from PIL import Image

from pd_art import graded

# every zone's deepest colour and its temperature: painted black outlines go to the first, and
# all its pieces share the second; `cool` is how far blue may pass the other two, as the sheets'
# shadows are violet and the game's are not
ZONES = {
    'cut': {'dark': (34, 14, 12), 'multiply': (0.97, 0.96, 0.92), 'saturation': 0.92, 'cool': 0},
    'cave': {'dark': (26, 21, 19), 'multiply': (1.0, 0.96, 0.9), 'saturation': 0.9, 'cool': 2},
    'terrace': {'dark': (32, 21, 21), 'multiply': (1.0, 1.0, 0.96), 'saturation': 0.76, 'cool': 6},
    'court': {'dark': (26, 20, 30), 'multiply': (1.05, 1.0, 0.92), 'saturation': 0.95, 'cool': 22},
    'raid': {'dark': (24, 20, 18), 'multiply': (1.12, 1.1, 1.06), 'saturation': 0.95, 'cool': 8},
}


# dark to light, from the tile kits
RAMPS = {
    'cut': [
        (42, 16, 16), (69, 24, 17), (95, 33, 19), (122, 44, 22),
        (147, 57, 26), (173, 74, 32), (200, 98, 42), (240, 140, 70),
    ],
    'cave': [
        (36, 30, 26), (58, 49, 41), (81, 70, 58), (106, 93, 76),
        (132, 118, 95), (160, 146, 117), (191, 178, 145), (235, 227, 200),
    ],
    'terrace': [
        (40, 22, 22), (62, 32, 27), (83, 39, 29), (113, 53, 38),
        (142, 70, 48), (167, 88, 58), (189, 110, 74), (209, 141, 100),
    ],
    'court': [
        (40, 21, 26), (70, 35, 31), (97, 47, 38), (124, 62, 46),
        (150, 80, 56), (175, 103, 71), (201, 134, 96), (243, 213, 140),
    ],
}
MOSS = [(40, 46, 24), (62, 70, 32), (88, 96, 41), (116, 122, 54), (150, 152, 76)]
DRIPSTONE = [(81, 70, 58), (124, 111, 88), (160, 146, 117), (191, 178, 145), (216, 205, 171), (235, 227, 200)]

SANDSTONE = [
    (56, 54, 44), (92, 90, 72), (126, 120, 98), (160, 150, 128),
    (186, 176, 151), (212, 203, 174), (236, 226, 196),
]
WOOD = [(30, 24, 20), (60, 46, 34), (94, 72, 50), (134, 106, 72), (172, 142, 98), (208, 180, 130)]
BARK = [(34, 26, 22), (58, 46, 38), (86, 72, 58), (116, 100, 80), (146, 130, 104), (172, 156, 126)]


def toned(picture, zone):
    """The zone's temperature, and its deepest colour in place of black."""
    look = ZONES[zone]
    warm = graded(picture, look['multiply'], look['saturation'])
    pixels = np.asarray(warm).astype(float)
    cool = pixels[..., :2].min(-1) + look['cool']
    pixels[..., 2] = np.minimum(pixels[..., 2], cool)
    dark = np.array(look['dark'], float)
    pixels[..., :3] = dark + pixels[..., :3] * (255 - dark) / 255
    pixels[pixels[..., 3] == 0] = 0

    return Image.fromarray(np.clip(pixels, 0, 255).round().astype(np.uint8))


def lightness(pixels):
    return pixels[..., :3].astype(float) @ np.array([0.3, 0.59, 0.11])


def ramped(picture, ramp, wanted=None, low=None, high=None):
    """Its colours moved onto a ramp, dark to light, each at the lightness it had among the others.
    `wanted(pixels)` keeps it to a part of them."""
    pixels = np.asarray(picture).copy()
    mine = pixels[..., 3] > 0
    if wanted is not None:
        mine &= wanted(pixels)
    if not mine.any():
        return picture

    light = lightness(pixels)
    low = np.percentile(light[mine], 4) if low is None else low
    high = np.percentile(light[mine], 98) if high is None else high
    steps = np.clip(np.round((light - low) / max(high - low, 1) * (len(ramp) - 1)), 0, len(ramp) - 1).astype(int)
    pixels[mine, :3] = np.array(ramp)[steps[mine]]

    return Image.fromarray(pixels)


def is_reddish(pixels):
    red, green, blue = (pixels[..., i].astype(int) for i in range(3))

    return (red > green * 1.32 + 6) & (red > blue + 14)


def is_greystone(pixels):
    red, green, blue = (pixels[..., i].astype(int) for i in range(3))

    return (green >= red - 5) & (green - blue < 26) & (green - red < 30) & (green > 34)


def rocky(picture):
    """Dripstone and loose rock off any sheet, in the cave's own colours."""
    return ramped(picture, RAMPS['cave'], low=16, high=236)


def stony(picture, zone):
    """Laterite and brick off any sheet, in the colours of the zone's own ground. A brick's joints
    are no darker than the ground's."""
    look = ramped(picture, RAMPS[zone][2 if zone == 'terrace' else 0 :], is_reddish)

    return ramped(look, SANDSTONE, is_greystone, low=44, high=226) if zone == 'terrace' else look
