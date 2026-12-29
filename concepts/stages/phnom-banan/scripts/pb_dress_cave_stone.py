"""The stone of the caves, drawn pixel by pixel: a shape is a mask and a tone for each of its
pixels, lit from the upper left, with vertical flutes, overhanging lips and a dark right edge.
"""
import numpy as np
from PIL import Image

# darkest to lightest: the shrine's cream flowstone and the Deep's slate with guano on it
CREAM = [(22, 50, 54), (52, 96, 94), (96, 140, 124), (160, 184, 152), (214, 218, 172), (248, 240, 200)]
SLATE = [(16, 22, 32), (34, 44, 58), (54, 66, 80), (82, 90, 102), (124, 122, 118), (196, 180, 140)]


class Stone:
    def __init__(self, width, height, ramp, seed=1):
        self.width, self.height, self.ramp = width, height, ramp
        self.tone = np.full((height, width), -1)
        self.rng = np.random.default_rng(seed)
        self.flute = flutes(width, self.rng)

    def row(self, y, centre, half, lift=0):
        """Paints one row of a rounded body `half` wide each way of `centre`."""
        if not 0 <= y < self.height or half < 0.4:
            return

        low, high = int(round(centre - half)), int(round(centre + half))
        for x in range(max(low, 0), min(high + 1, self.width)):
            share = (x - centre) / max(half, 0.5)
            tone = band_of(share) + lift + self.flute[(x + y // 17) % self.width]
            self.tone[y, x] = int(np.clip(tone, 0, 5))

    def put(self, x, y, tone):
        if 0 <= x < self.width and 0 <= y < self.height:
            self.tone[y, x] = int(np.clip(tone, 0, 5))

    def shift(self, x, y, by):
        if 0 <= x < self.width and 0 <= y < self.height and self.tone[y, x] >= 0:
            self.tone[y, x] = int(np.clip(self.tone[y, x] + by, 0, 5))

    def weathered(self, pits=0.035):
        """Pits, flecks and broken growth lines, so no face of the stone is one smooth run."""
        for _ in range(int((self.tone >= 0).sum() * pits)):
            x, y = int(self.rng.integers(1, self.width - 1)), int(self.rng.integers(1, self.height - 1))
            self.shift(x, y, -1)
            self.shift(x, y - 1, 1)

        y = int(self.rng.integers(6, 14))
        while y < self.height - 4:
            for x in range(self.width):
                if (x + y) % 11 < 7:
                    sag = int(x % 9 > 4)
                    self.shift(x, y + sag, -1)
            y += int(self.rng.integers(9, 17))

    def picture(self, outline=True):
        tone = self.tone.copy()
        if outline:
            tone = rimmed(tone)

        out = np.zeros((self.height, self.width, 4), np.uint8)
        for index, colour in enumerate(self.ramp):
            out[tone == index] = (*colour, 255)

        return Image.fromarray(out)


def band_of(share):
    for edge, tone in ((-0.78, 3), (-0.3, 5), (0.12, 4), (0.45, 3), (0.74, 2)):
        if share < edge:
            return tone

    return 1


def flutes(width, rng):
    out = np.zeros(width, int)
    x = int(rng.integers(1, 4))
    while x < width:
        out[x] = -1
        x += int(rng.integers(3, 7))

    return out


def rimmed(tone):
    """A dark line on every edge turned from the light, a soft one on the lit side."""
    solid = tone >= 0
    pad = np.pad(solid, 1)
    open_right, open_left = solid & ~pad[1:-1, 2:], solid & ~pad[1:-1, :-2]
    open_below = solid & ~pad[2:, 1:-1]
    out = tone.copy()
    out[open_left] = np.minimum(out[open_left], 2)
    out[open_right | open_below] = 0

    return out
