"""What the weather has done to the old water gate's bricks: pale lichen in patches, wet run down from under its
kerbs, and the rain's haze between it and the lane."""
import numpy as np

from pd_fx_tools import wavy
from pd_zone_canal_gate_bricks import HEIGHT, HIGH, LINE, LOW, WIDTH

LICHEN = [np.array(tone) for tone in ((138, 148, 134), (166, 172, 152))]
LIME = np.array((186, 186, 174))
STAIN = (0.62, 0.68, 0.74)
HAZE = np.array((126, 146, 154))
HAZY = 0.2


def lichen(pixels, mask, chance):
    """Round crusts on the faces the light gets to, paler in their middle, never on a joint's dark."""
    grain = wavy((HEIGHT, WIDTH), 5, 3, 71)
    rows, columns = np.mgrid[0:HEIGHT, 0:WIDTH]
    for _ in range(26):
        x, y = int(chance.integers(8, WIDTH - 6)), int(chance.integers(HIGH + 10, LINE - 26))
        wide, tall = chance.uniform(3, 8), chance.uniform(2, 4.5)
        away = ((columns - x) / wide) ** 2 + ((rows - y) / tall) ** 2 + grain * 0.5
        bright = pixels[..., :3].sum(-1) > 210
        for tone, reach, share in ((LICHEN[0], 1, 0.4), (LICHEN[1], 0.36, 0.55)):
            crust = mask & bright & (away < reach)
            pixels[crust, :3] = (pixels[crust, :3] * (1 - share) + tone * share).astype(np.uint8)


def weeps(pixels, mask, spans, chance):
    """Dark runs of wet under the kerb's joints, broad at their head, a thread at their end, a little lime left at the
    very top of some: the one water that still falls plays over the picture (`pd_zone_canal_trickle.py`)."""
    for (left, right), top in spans:
        x = left + int(chance.integers(4, 9))
        while x < right - 3:
            run(pixels, mask, (x, top + 8), int(chance.integers(12, 34)), chance)
            x += int(chance.integers(9, 21))


def run(pixels, mask, head, long, chance):
    x, top = head
    limed = chance.random() < 0.5
    for step in range(long):
        share = step / long
        wide = 4 if share < 0.2 else 3 if share < 0.5 else 2 if share < 0.8 else 1
        x += int(chance.random() < 0.07)
        for column in range(x, min(x + wide, WIDTH)):
            row = top + step
            if not (row < HEIGHT and mask[row, column] and chance.random() < 0.96 - share * 0.4):
                continue

            pixels[row, column, :3] = pixels[row, column, :3] * (np.array(STAIN) + (1 - np.array(STAIN)) * share * 0.6)
            if limed and step < 5 and column < x + 2:
                pixels[row, column, :3] = pixels[row, column, :3] * 0.62 + LIME * 0.38


def hazed(pixels, mask):
    """A step of the rain's air over all of it, less toward the water, where it is wet and dark."""
    rows = np.arange(HEIGHT)
    share = np.interp(rows, [LOW, LINE - 16, LINE], [HAZY, HAZY * 0.8, 0.05])[:, None, None]
    share = np.round(share * 40) / 40
    laid = pixels[..., :3] * (1 - share) + HAZE * share
    pixels[..., :3] = np.where(mask[..., None], laid, pixels[..., :3]).astype(np.uint8)
