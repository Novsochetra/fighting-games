"""The light of the camp's fire (`fx/moat-firelight-0..3`), of the candles (`fx/moat-candlelight-0..2`) and of the
ferry's gong (`fx/moat-gong-light-0..4`): two clear tones added to what they fall on, each with one clean edge, a little
larger and smaller from beat to beat. The fire's lies on the paving and the foot of what stands by it, and never on the
air behind; what of it reaches the moat is broken by the ripple (`fx/moat-warm-water-0..3`)."""
import numpy as np
from PIL import Image

from bm_kit_matter import noise

FIRE, CANDLE = 4, 3
# more of red than of green, so moss in it goes to rust and never to lemon
OUTER, INNER = (78, 26, 4), (128, 48, 10)
# by day a candle lights no more than the stone it stands on
DIM = ((30, 18, 4), (62, 38, 8))


def pools(size, middle, reaches, seed=0, colours=(OUTER, INNER)):
    """Flat ellipses, the outer tone and the inner one, `reaches` (across, down) of each."""
    wide, tall = size
    y, x = np.mgrid[0:tall, 0:wide]
    out = np.zeros((tall, wide, 4), np.uint8)
    for (across, down), colour in zip(reaches, colours):
        ragged = 1 + 0.05 * np.sin(x * 0.9 + seed * 2.1)
        on = np.hypot((x - middle[0]) / across, (y - middle[1]) / down) < ragged
        out[on] = (*colour, 255)

    return Image.fromarray(out)


def firelight(frame):
    by = (0, 2, 1, 3)[frame]

    return pools((72, 14), (36, 5), ((30 + by, 8), (15 + by, 5)), frame)


def candlelight(frame):
    by = (0, 1, 0.5)[frame]

    return pools((30, 8), (15, 4), ((11 + by, 3), (6 + by, 1.8)), frame, DIM)

# where the gong's light falls as it runs over, how far right of the gong; the first is while no sun is on it, a faint
# warmth right under it
THROWN = ((0, 0.45), (-16, 1), (-4, 1), (8, 1), (22, 1))
# more red than green, or boards that are nearly as light as light goes would turn a flat yellow
GOLD, HEART = np.array([88, 40, 12]), np.array([128, 70, 34])


def gong_light(which):
    """One flat patch of gold on the boards under the gong and its broken twin on the water before them, 90 wide."""
    along, strength = THROWN[which]
    out = np.zeros((34, 90, 4), np.uint8)
    y, x = np.mgrid[0:34, 0:90]
    at = 34 + along + (y - 4) * 0.5
    far = np.hypot((x - at) / 13, (y - 3) / 4)
    broken = np.hypot((x - at) / (15 - (y - 14) * 0.3), (y - 20) / 9) + ((y * 5 + x // 5) % 4) * 0.14
    for reach, colour in ((1, GOLD), (0.55, HEART)):
        on = ((far < reach) & (y < 8)) | ((broken < reach) & (y > 13) & (y % 2 == 0))
        out[on, :3], out[on, 3] = colour * strength, 255

    return Image.fromarray(out)


GLINTS, HOT, EMBER = 4, (255, 196, 96), (216, 112, 44)


def warm_water(frame):
    """A flame in the ripple: short level lights under each other, wider and further apart toward the viewer."""
    out = np.zeros((12, 34, 4), np.uint8)
    x = np.arange(34)
    for row in range(12):
        swing = np.sin(row * 1.9 + frame * np.pi / 2) * (0.6 + row * 0.22)
        half = (5 + row * 0.7) * (0.55 + 0.45 * np.cos(row * 2.4 - frame * np.pi / 2))
        far = np.abs(x - 16.5 - swing) / max(half, 0.8)
        open_water = noise((34, 48), (6, 1.2), 17)[(row * 4 + frame) % 48] > -0.42 + row * 0.05
        on = (far < 1) & open_water & (row % 3 != 2) & (row < 11)
        out[row, on] = (*EMBER, 255)
        out[row, on & (far < 0.45) & (row < 8)] = (*HOT, 255)

    return Image.fromarray(out)
