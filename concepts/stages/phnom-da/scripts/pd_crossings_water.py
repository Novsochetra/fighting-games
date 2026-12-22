"""What boats and bodies throw up on the old canal, in the flood's own colours (`pd_fx_tools.py`): the
Tonle Sap's splash, fish and egrets turned from its blue night to silt and day, and a wake.
The water itself is the flood's."""
import numpy as np
from PIL import Image

from pd_art import GAME
from pd_fx_tools import FOAM, PEWTER, SILT, SPILL

BIRD = [(52, 52, 54), (104, 106, 104), (158, 160, 152), (206, 207, 196), (240, 238, 226), (252, 250, 240)]
FISH = [(40, 36, 34), (78, 74, 62), (124, 120, 100), (170, 166, 142), (214, 210, 186), (244, 240, 222)]


def sprite(path):
    return np.asarray(Image.open(GAME / 'sprites' / path).convert('RGBA')).copy()


def turned(pixels, ramp, floor=20):
    """A blue picture onto a ramp by its light; what was not blue in it (stones) stays."""
    rgb = pixels[..., :3].astype(float)
    blue = (pixels[..., 3] > 0) & (rgb[..., 2] >= rgb[..., 0])
    light = rgb @ np.array([0.3, 0.59, 0.11])
    share = np.clip((light - floor) / (250 - floor), 0, 1)
    index = (share * (len(ramp) - 1)).round().astype(int)
    out = pixels.copy()
    out[blue, :3] = np.array(ramp)[index[blue]]

    return out


def splash():
    return Image.fromarray(turned(sprite('fx/splash.png'), [SILT[2], *SPILL], 40))


def fish():
    return Image.fromarray(turned(sprite('lake/fish.png'), FISH))


def egret():
    """The Tonle Sap's egrets are blue with moonlight; these are white by day."""
    return Image.fromarray(turned(sprite('lake/egret.png'), BIRD, 40))


def wake(width=121, height=17, seed=12):
    """Broken level streaks behind a stern, thick by it and thinning out along the wake."""
    out = np.zeros((height, width, 4), np.uint8)
    rng = np.random.default_rng(seed)
    for _ in range(64):
        x = int(width * (1 - rng.random() ** 1.8)) - 2
        near = x / width
        y = 12 + int(round((rng.random() - 0.5) * (2 + 7 * (1 - near))))
        length = int(rng.integers(4, 9 + int(9 * near)))
        tone = [PEWTER[1], PEWTER[3], FOAM][min(2, int(near * 2.2 + rng.random() * 0.8))]
        out[np.clip(y, 0, height - 1), max(0, x - length) : max(0, x)] = (*tone, 255)

    return Image.fromarray(out)
