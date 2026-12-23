"""The rounds of light in the court's air: the moon's, the beam it sends down onto the altar, hers, and the fireflies. All are laid on
as light, so black is none. None of them has an edge the eye could follow: each goes down in many flat steps that
are hardly apart, two of them meet in a ragged line one pixel deep, and past the last of hers single pixels stand ever farther apart."""
import numpy as np
from PIL import Image

from bm_kit_heap_light import patchy
from bm_kit_matter import ramp


def scattered(height, width):
    """A number from 0 to 1 for every pixel, no two near ones alike and no grid in them: a checker laid over the sky's own weave
    would beat against it."""
    y, x = np.mgrid[:height, :width]

    return (52.9829189 * ((0.06711056 * x + 0.00583715 * y) % 1)) % 1


def ragged_round(size, colour, ends, uneven, seed, thins=0.0):
    """`ends`: where each of its steps ends, from the middle out (1 at the picture's side), every one as much of `colour` fainter
    as the one before. `thins`: over how much more of that way the last goes to single pixels."""
    y, x = np.mgrid[:size, :size] + 0.5 - size / 2
    around = np.arctan2(y, x)
    far = np.hypot(x, y) / (size / 2)
    far = far * (1 + uneven * (np.sin(around * 3 + seed) + 0.6 * np.sin(around * 5 + seed * 2.3))) + patchy((size, size), (9, 9), seed) * uneven * 0.5
    grain = scattered(size, size)
    level = sum(((end - far) * size / 4 + 0.5 > grain).astype(int) for end in ends)
    if thins:
        level = np.maximum(level, grain < np.clip(1 - (far - ends[-1]) / thins, 0, 1) ** 1.8 * (far >= ends[-1]))

    out = np.zeros((size, size, 4), np.uint8)
    out[..., :3] = (colour * (level / len(ends))[..., None]).round()
    out[..., 3] = np.where(level > 0, 255, 0)

    return Image.fromarray(out)


def her_disc():
    """Half as strong in the air as what the stones take of it (bm_scene_sanctuary_relit.py), so a tower far behind her stays
    the darker shape in it."""
    return ragged_round(132, ramp('#2e6870')[0], (0.24, 0.33, 0.42, 0.5, 0.58), 0.05, 4, 0.38)


def moonlight():
    return ragged_round(108, ramp('#1d4248')[0], (0.3, 0.42, 0.54, 0.66, 0.78, 0.9), 0.025, 9)


BEAM, FALLING = (104, 116), ramp('#1c3230')[0]
# the shafts of it, side by side: (how far from its middle, half as wide at its top, the row it comes out on, the row it ends on)
SHAFTS = ((-13, 5, 20, 108), (-3, 7, 4, 116), (-2, 2.5, 26, 100), (9, 4, 12, 104), (18, 2, 30, 88))


def moonbeam():
    """What the moon sends down through the mist onto the altar: shafts that lean to the left, part as they fall, and come to a
    point at both their ends."""
    width, height = BEAM
    y, x = np.mgrid[:height, :width]
    down = y / height
    middle, spread = 78 - 46 * down, 0.7 + 0.75 * down
    grain = scattered(height, width)
    level = np.zeros((height, width), int)
    for off, half, first, last in SHAFTS:
        share = np.clip((y - first) / (last - first), 0, 1)
        reach = half * spread * np.sqrt(np.clip(share * 3, 0, 1) * np.clip((1 - share) * 2.4, 0, 1))
        level += (reach - np.abs(x - middle - off * spread) + 0.5 > grain) & (reach > 0.4)

    out = np.zeros((height, width, 4), np.uint8)
    out[..., :3] = (FALLING * np.minimum(level, 3)[..., None] / 2).round()
    out[..., 3] = np.where(level > 0, 255, 0)

    return Image.fromarray(out)


# a firefly at its brightest: a pixel, and four beside it. As it dims these go first
FLY = {'a': '#4f5e24', 'c': '#f2f4a4'}


def spark():
    out = np.zeros((3, 3, 4), np.uint8)
    for y, row in enumerate(('.a.', 'aca', '.a.')):
        for x, key in enumerate(row):
            if key in FLY:
                out[y, x] = (*ramp(FLY[key])[0].astype(int), 255)

    return Image.fromarray(out)


GLOWS = {
    'fx/heap-moonlight': moonlight,
    'fx/heap-moonbeam': moonbeam,
    'fx/heap-her-disc': her_disc,
    'fx/heap-spark': spark,
}
