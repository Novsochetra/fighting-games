"""Dry grass that people have worn away in places, and the marigolds that seed themselves in it."""
import numpy as np

from bc_kit_turf import WALK


def worn_through(turf, spots, seed):
    """Opens the grass over each (first column, how wide): the mat thins toward the gap from both ends."""
    random = np.random.default_rng(seed)
    out = turf.copy()
    width = out.shape[1]
    for left, wide in spots:
        for step in range(-6, wide + 6):
            x = (left + step) % width
            inside = min(step, wide - 1 - step)
            if inside >= 0:
                out[:, x] = np.nan
                # a blade or two is always left standing in the dust
                if random.random() < 0.14:
                    out[WALK - int(random.integers(1, 4)):WALK, x] = 5 + random.uniform(-1, 1.6)
                continue

            short = -inside / 6
            solid = np.flatnonzero(~np.isnan(out[:, x]))
            low = solid[solid >= WALK]
            out[WALK + max(1, round(len(low) * short)):, x] = np.nan

    return out


def marigolds(width, spots, seed):
    """Round orange heads two or three pixels over the straw, as tones: leaf, shade, petal, light, heart."""
    random = np.random.default_rng(seed)
    out = np.full((32, width), np.nan)
    for x, tall in spots:
        lean = int(random.integers(0, 2))
        for step in range(tall):
            out[WALK - 1 - step, (x + (step > tall // 2) * lean) % width] = 0
        if tall > 4:
            out[WALK - 3, (x + random.choice((-1, 1))) % width] = 0
        head, left = WALK - tall, x + lean - 1
        for row, tones in enumerate(((None, 3, 2), (3, 4, 2), (2, 2, 1))):
            for column, tone in enumerate(tones):
                if tone is not None:
                    out[head - 3 + row, (left + column) % width] = tone

    return out
