"""What the old canal does to all the wood that stands in it, whatever it was once: gone as grey as bark, wet and dark
in a ragged line over the water, foam broken at each foot, and its colours torn on the water under it."""
import numpy as np

from pd_back_water_fields import tones
from pd_zone_canal_wet import SILT, broken

MOSS = tones('38482f', '56693d')
MUD = np.array((116, 104, 72))
# how dark the wood is, row by row over the water
WET = (0.6, 0.6, 0.72, 0.72, 0.8, 0.84, 0.88, 0.9, 0.92, 0.94, 0.95, 0.96, 0.97)


def on_silt(line, reach=5):
    """A row of a thing (its RGBA) as its colours lie on the water under it: run together into level strokes, a
    quarter darker, some of the silt in them."""
    solid = (line[:, 3:] > 0).astype(float)
    spread = np.ones(reach * 2 + 1)
    near = np.stack([np.convolve(line[:, i] * solid[:, 0], spread, 'same') for i in range(3)], 1)
    count = np.maximum(np.convolve(solid[:, 0], spread, 'same'), 1)[:, None]

    return (near / count * 0.56 + MUD * 0.2).astype(int)


def weathered(pixels):
    """Broken long ago: its splinters gone as grey as the bark."""
    rgb = pixels[..., :3].astype(int)
    fresh = (rgb.sum(-1) > 400) | ((rgb[..., 0] > rgb[..., 2] + 50) & (rgb.sum(-1) > 260))
    pixels[fresh, :3] = (pixels[fresh, :3] * (0.6, 0.68, 0.82)).astype(np.uint8)


def in_the_flood(pixels, line, seeds=(17, 61)):
    """`pixels` stood in the water on its row `line`; what lies under that is only its picture on the water."""
    foam, damp = seeds
    foot = pixels[line - 1, :, 3] > 0
    for x in range(pixels.shape[1]):
        wet = 6 + 4 * broken(x, damp) + (x * 5 % 7) // 2
        for over in range(1, wet + 1):
            pixels[line - over, x, :3] = pixels[line - over, x, :3] * WET[over - 1]

    dry = pixels[:line].copy()
    shown = [on_silt(dry[line - 1 - down * 2]) for down in range(pixels.shape[0] - line)]
    pixels[line:] = 0
    for x in range(pixels.shape[1]):
        if foot[max(0, x - 3):x + 4].any() and broken(x, foam):
            pixels[line - (0 if foot[x] else 1), x] = (*SILT[3], 235)
        for down in range(1, pixels.shape[0] - line):
            source = dry[line - 1 - down * 2, x]
            if source[3] > 200 and (broken(x + down * 11, 60 + down) or down % 3 == 1):
                pixels[line + down, x] = (*shown[down][x], 232 - down * 6)
