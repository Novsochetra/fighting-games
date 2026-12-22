"""The flood that follows him down the old shaft: on either side a few strands, torn and thin where they
leave the lip and joined and heavier as they fall, with drops thrown off beside them. Colder and whiter
than the boards that fall with it. It never runs straight: it strikes the stones that jut from the shaft
(`JUTS`, which `pd_rides_fall_wall.py` lays), bursts wide on each and goes on beside its old way. Four
frames that come round again, the water a dozen rows further down on each."""
import numpy as np
from PIL import Image

from pd_fx_tools import wavy

TALL, TURN, STEP = 760, 48, 12
COLD = np.array([(92, 98, 100), (134, 144, 146), (176, 188, 190), (212, 221, 220), (240, 245, 242)], float)
# the stones it strikes: across from the shaft's middle, the row of the shaft their tops lie on, how
# far to the side it goes on from there
JUTS = dict(l=((-37, 246, 3), (-34, 402, -5), (-39, 574, 4)), r=((36, 318, -4), (31, 506, 4)))
# the picture begins this many rows over the shaft's own
OVER = 64
# each strand: its middle, how wide it is once whole, the rows it takes to come together
LEFT = (40, [(14, 5.0, 210), (20, 6.6, 320), (27, 2.4, 520)], 25, JUTS['l'], -55)
RIGHT = (32, [(13, 2.4, 420), (19, 4.6, 260)], 15, JUTS['r'], 19)


def struck(juts, row):
    """How burst the water is on this row, and how far off its first way."""
    gone = [(row - OVER - top, aside) for _, top, aside in juts if row >= OVER + top]
    burst = max((np.exp(-down / 9) for down, _ in gone), default=0)

    return burst, sum(aside * min(down / 5, 1) for down, aside in gone)


def strand(out, spot, frame, juts, seed):
    middle, wide, whole = spot
    size = (TURN * 2, out.shape[1])
    grain = np.roll(wavy(size, 1.6, 15, seed), STEP * frame, axis=0)
    fine = np.roll(wavy(size, 1.1, 5, seed + 1), STEP * frame, axis=0)
    sway = wavy((TALL, 8), 8, 130, seed + 2)[:, 0] * 2.2
    swell = 1 + wavy((TALL, 8), 8, 44, seed + 3)[:, 0] * 0.45
    for row in range(TALL):
        come = min(1, 0.25 + row / whole)
        burst, aside = struck(juts, row)
        half = wide * (0.45 + 0.55 * come) * swell[row] / 2 * (1 + burst * 2.3)
        torn = 0.4 - come * 0.85 + burst * 0.6
        for x in range(out.shape[1]):
            side = (x + 0.5 - middle - sway[row] - aside) / half
            flow = grain[row % (TURN * 2), x]
            if abs(side) > 1 or flow < torn - 0.25 * (1 - abs(side)):
                continue
            tone = 2.5 + flow * 1.0 + fine[row % (TURN * 2), x] * 0.7 - side * 0.7
            alpha = 235 if abs(side) < 0.72 else 150
            out[row, x] = (*COLD[int(np.clip(round(tone), 0, 4))], alpha)


def drops(out, frame, seed, count=5):
    """Loose water beside the strands, a few drops to each turn of the loop, none two abreast."""
    rng = np.random.default_rng(seed)
    for _ in range(count):
        x, at, long = int(rng.integers(0, out.shape[1])), int(rng.integers(0, TURN)), int(rng.integers(2, 6))
        every = TURN * int(rng.integers(1, 3))
        for top in range((at + STEP * frame) % every, TALL - 6, every):
            if not out[top:top + long, x, 3].any():
                out[top:top + long, x] = (*COLD[3], 200)


def spray(out, juts, left, frame, seed):
    """White thrown up off each stone, other drops on every frame."""
    rng = np.random.default_rng(seed + frame)
    for across, top, _ in juts:
        row = OVER + top
        for _ in range(40):
            x = round(across - left + rng.normal(0, 8))
            y = row + 1 - int(abs(rng.normal(0, 5.5)))
            if 0 <= x < out.shape[1]:
                out[y:y + 1 + int(rng.random() < 0.3), x] = (*COLD[4 if y > row - 3 else 3], 235)


def water(side, frame):
    """`fall-water-l` or `-r`: the drops come round every fourth frame, as the strands do."""
    width, strands, seed, juts, left = side
    out = np.zeros((TALL, width, 4))
    for i, spot in enumerate(strands):
        strand(out, spot, frame, juts, seed + i * 7)
    drops(out, frame, seed + 40)
    spray(out, juts, left, frame, seed + 80)

    return Image.fromarray(np.clip(out, 0, 255).round().astype(np.uint8))


def pictures():
    return {f'ride/fall-water-{name}-{frame}': water(side, frame)
            for name, side in (('l', LEFT), ('r', RIGHT)) for frame in range(4)}
