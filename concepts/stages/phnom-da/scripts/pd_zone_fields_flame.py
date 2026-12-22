"""The camp's fire, drawn as heat and not as shapes: a bed of coals whose heat goes up through noise
that streams with it, cooled at the sides and toward the tips, in five flat colours. The noise wraps in
time, so the last beat runs into the first."""
import numpy as np

from pd_kit_matter import noise
from pd_zone_fields_tools import blank, picture

HEAT = ((150, 44, 24), (206, 78, 30), (240, 134, 42), (252, 190, 84), (255, 238, 178))
STEPS = (0.2, 0.36, 0.56, 0.8, 1.06)
WIDE, TALL, BEATS = 28, 28, 8
# the tongues: across from the middle, how wide, how high, how far their tips lean with the wind
TONGUES = ((-1, 4.6, 23, 3), (-6, 3.2, 13, 1.5), (5, 3.4, 17, 3), (9, 2.2, 8, 1.5))


def streams(beat):
    """Two sheets of noise that climb a whole height each round, the finer one twice."""
    size = (WIDE, TALL)
    slow = np.roll(noise(size, (5, 8), 601), -round(beat / BEATS * TALL), 0)
    fast = np.roll(noise(size, (3, 5), 602), -round(2 * beat / BEATS * TALL), 0)

    return slow * 0.62 + fast * 0.42


def fire(beat):
    up = (TALL - 1 - np.arange(TALL))[:, None]
    x = np.arange(WIDE)[None] - WIDE / 2 + 0.5
    rough = streams(beat)
    heat = np.zeros((TALL, WIDE))
    for i, (middle, wide, high, lean) in enumerate(TONGUES):
        breath = 1 + 0.13 * np.sin((beat / BEATS + i * 0.37) * 2 * np.pi)
        share = np.clip(up / (high * breath), 0, 1.2)
        sway = lean * share ** 2 + np.sin((beat / BEATS - share * 0.9 + i * 0.21) * 2 * np.pi) * 1.3 * share
        reach = wide * np.clip(1 - share ** 1.35, 0, 1) ** 0.8 * (0.78 + 0.5 * np.sin(np.clip(share * 3.2, 0, np.pi)))
        tongue = 1.35 - np.abs(x - middle - sway) / np.maximum(reach, 0.4) - share * 0.72
        heat = np.maximum(heat, np.where(share < 1, tongue, 0))
    heat += rough * (0.18 + 0.32 * up / TALL) * (heat > 0)

    return heat


def flame(beat):
    heat = fire(beat)
    out = blank(WIDE, TALL)
    for step, colour in zip(STEPS, HEAT):
        out[heat > step] = (*colour, 255)

    return picture(alone_out(out))


def alone_out(pixels):
    """Single pixels let go of the fire only in its upper half, where they read as sparks."""
    solid = pixels[..., 3] > 0
    padded = np.pad(solid, 1)
    beside = sum(np.roll(np.roll(padded, dy, 0), dx, 1)[1:-1, 1:-1] for dy, dx in ((1, 0), (-1, 0), (0, 1), (0, -1)))
    pixels[solid & (beside == 0) & (np.arange(pixels.shape[0])[:, None] > TALL * 0.55)] = 0

    return pixels


def flame_pieces():
    return {f'fields-fire-{beat}': flame(beat) for beat in range(BEATS)}
