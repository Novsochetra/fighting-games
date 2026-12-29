"""The Deep's own colours, and its light: a painted stone keeps its drawing and takes its tone from
where it stands, whole stones at a time, so lamplight falls on stones and never as a disc.
"""
import numpy as np
from PIL import Image

from pb_zone_deep_labels import labels_of

RAMPS = {
    'slate': ['0b1820', '122630', '1b3541', '284957', '3a606d', '527b86', '75999f', 'a2bfbd'],
    'umber': ['15161a', '241f1f', '3a2e27', '554432', '735d42', '937a57', 'b39a72', 'd3bd92'],
    'guano': ['3c4a4c', '5c6764', '838572', 'aca688', 'cfc7a2', 'e6dfbf', 'f4efd8', 'fdfbee'],
    # by a torch
    'slate-warm': ['14161a', '262424', '3d3630', '5a4b3b', '7d674a', 'a38559', 'c9a56a', 'ecca8c'],
    'umber-warm': ['1c1416', '3a211a', '61361f', '8c5025', 'b8702f', 'dc963f', 'f3bd62', 'fde09a'],
    'guano-warm': ['4a3a2c', '755638', 'a37c48', 'cda35c', 'e9c67a', 'f8df9c', 'fdefc0', 'fffbe4'],
    # by the crystals, and in the shaft and the spray of the fall
    'slate-cold': ['0b1c24', '10303a', '18454f', '256069', '3a7f86', '5aa1a3', '86c2bd', 'b9e2d8'],
    'umber-cold': ['14191d', '20282a', '34403d', '4c5b53', '697a6c', '8c9a86', 'b2bda3', 'd6dcc2'],
    'guano-cold': ['2f4a4c', '4b6a69', '6d8d86', '94ada1', 'b6cabb', 'd2e0cf', 'e6efe0', 'f4f9ee'],
}
STEPS = 8


def rgb(tone):
    return [int(tone[i:i + 2], 16) for i in (0, 2, 4)]


TABLE = {name: np.array([rgb(tone) for tone in tones], np.uint8) for name, tones in RAMPS.items()}
# half way into either light
for kind in ('slate', 'umber', 'guano'):
    for air in ('warm', 'cold'):
        both = zip(TABLE[kind], TABLE[f'{kind}-{air}'])
        TABLE[f'{kind}-half-{air}'] = np.array([(one.astype(int) + other) // 2 for one, other in both], np.uint8)
KINDS = ('slate', 'umber', 'guano')
AIRS = ('', '-half-warm', '-warm', '-half-cold', '-cold')
HALF, WHOLE = 0.3, 0.62
LOOKUP = np.stack([np.stack([TABLE[kind + air] for air in AIRS]) for kind in KINDS])


def luminance(values):
    return values[..., :3].astype(float) @ np.array([0.3, 0.59, 0.11])


def kinds_of(values):
    """0 slate, 1 the ochre rock, 2 guano; and how light each pixel was painted, 0 to 7."""
    red, _, blue = (values[..., i].astype(int) for i in range(3))
    light = luminance(values)
    kind = np.zeros(light.shape, int)
    kind[(red > blue + 26)] = 1
    kind[(light > 168) & (red > blue)] = 2
    slate = np.digitize(light, (36, 50, 66, 82, 100, 124, 160))
    ochre = np.digitize(light, (40, 62, 88, 112, 138, 164, 190))
    guano = np.digitize(light, (150, 160, 172, 188, 206, 226, 242))

    return kind, np.choose(kind, [slate, ochre, guano])


def stones_of(values, solid):
    """Numbers for what lies between the dark joints; the joints themselves are 0."""
    faces = solid & (luminance(values) > 58)

    return labels_of(faces)


def by_stone(field, stones, count, cell=(18, 14)):
    """The field's mean over each stone; a stone longer than `cell` is lit part by part."""
    high, wide = field.shape
    rows, columns = np.mgrid[0:high, 0:wide]
    parts = stones * 100000 + (rows // cell[0]) * 400 + columns // cell[1]
    _, inverse = np.unique(parts, return_inverse=True)
    inverse = inverse.reshape(field.shape)
    mean = np.bincount(inverse.ravel(), field.ravel()) / np.bincount(inverse.ravel())
    out = mean[inverse]
    out[stones == 0] = field[stones == 0]

    return out


def relit(values, level, warm, cold):
    """`level` how many steps lighter or darker, `warm` and `cold` the share of either light."""
    solid = values[..., 3] > 0
    stones, count = stones_of(values, solid)
    kind, step = kinds_of(values)
    level, warm, cold = (by_stone(field, stones, count) for field in (level, warm, cold))
    air = np.zeros(kind.shape, int)
    air[cold > HALF] = 3
    air[cold > WHOLE] = 4
    air[(warm > HALF) & (warm >= cold)] = 1
    air[(warm > WHOLE) & (warm >= cold)] = 2
    at = np.clip(step + np.round(level).astype(int), 0, STEPS - 1)
    # the guano is pale by itself: only close by a light does it reach its last tones
    at = np.where((kind == 2) & (np.maximum(warm, cold) < 0.85), np.minimum(at, 5), at)
    out = values.copy()
    out[..., :3] = LOOKUP[kind, air, at]
    out[~solid] = 0

    return out


def pictured(values):
    return Image.fromarray(values.astype(np.uint8), 'RGBA')
