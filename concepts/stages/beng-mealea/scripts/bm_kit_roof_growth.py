"""What a dry roof has had to bear: rounds of lichen that pale a stone, faces of the ridge that burst and
show its dark core, and grass in the open joints."""
import numpy as np

from bm_kit_matter import noise
from bm_kit_roof_light import WARM, surface


def lichen(tones, band, spots, seed):
    """`spots` are (x, y, how wide): a scatter of crusts, none round, each a step paler than its stone."""
    height, width = tones.shape
    random = np.random.default_rng(seed)
    y, x = np.mgrid[0:height, 0:width]
    rough = noise((width, height), (3, 2), seed)
    out, on = tones.copy(), band.copy()
    for column, row, wide in spots:
        for _ in range(int(random.integers(2, 5))):
            middle = column + random.integers(-wide, wide + 1), row + random.integers(-3, 4)
            mine = np.hypot((x - middle[0]) * 0.7, y - middle[1]) + rough * 1.5 < random.uniform(0.9, 2.1)
            out[mine] += 0.9
            on[mine] = WARM

    return out, on


def burst(tones, band, road, spots, seed):
    """`spots` are (x, how wide): a bite out of the ridge's lower edge, dark under the break and the stone of
    its bed set back in it. Each is its own shape, highest where the joint let go."""
    random = np.random.default_rng(seed)
    top = surface(road)
    for x, wide in spots:
        peak, highest = random.uniform(0.25, 0.75) * wide, int(random.integers(5, 8))
        foot = top[x] + 10
        for i in range(wide):
            slope = 1 - abs(i - peak) / max(peak, wide - peak)
            high = round(highest * slope ** 0.6 + random.uniform(-0.8, 0.8))
            for up in range(max(1, high)):
                bed = 3.3 if i % 9 else 1.0
                tones[foot - up, x + i] = 0.6 if high - up <= 3 else bed
                band[foot - up, x + i] = WARM

            tones[foot - max(1, high), x + i] += 0.9

    return tones, band


def dry_grass(size, spots, seed):
    """Tufts of dead grass, `spots` as (x, the row it is rooted on, how tall)."""
    width, height = size
    random = np.random.default_rng(seed)
    out = np.full((height, width), np.nan)
    for x, y, tall in spots:
        for blade in range(int(random.integers(4, 7))):
            lean, long = random.uniform(-0.55, 0.55), int(random.integers(max(2, tall - 3), tall + 1))
            for i in range(long):
                column = round(x + blade - 2 + lean * i * i / long)
                out[y - i, column % width] = 1.6 + 3.2 * i / long + (0.6 if lean < 0 else 0)

    return out
