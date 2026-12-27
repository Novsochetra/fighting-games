"""What the years do to a stone of the Garuda Court. A stone here is the number of its tone on every pixel, from the lit
rim to the joint round it, and -1 where nothing is left.
"""
import numpy as np

RIM, LIGHT, HIGH, BODY, LOW, SHADE, DEEP, JOINT = range(8)


def pits(tones, rng):
    """The holes laterite is known by: a handful together, each with a lit lower lip."""
    tall, wide = tones.shape
    out, middle = tones.copy(), (rng.uniform(0.3, 0.7) * wide, rng.uniform(0.35, 0.65) * tall)
    for _ in range(max(3, wide // 6)):
        x = int(np.clip(middle[0] + rng.normal(0, 4.5), 2, wide - 4))
        y = int(np.clip(middle[1] + rng.normal(0, 2.2), 2, tall - 3))
        out[y, x:x + rng.integers(1, 3)] = DEEP
        out[y + 1, x:x + 2] = LIGHT

    return out


def turned_away(tones, path):
    """All that is left of a line, its column on each row from the top down, looks away from the sun: a step darker."""
    out = tones.copy()
    for y, x in enumerate(path):
        row = out[y, :x]
        row[(row >= 0) & (row < SHADE)] += 1

    return out


def split(tones, path):
    """A crack along such a line, dark to its end, its right lip lit."""
    out = tones.copy()
    for y, x in enumerate(path):
        out[y, x] = JOINT if y < len(path) * 0.7 else DEEP
        if y and x + 1 < tones.shape[1]:
            out[y, x + 1] = LIGHT

    return out


def crack(tones, rng):
    """From the upper edge down, aside in short steps."""
    tall, wide = tones.shape
    path = [int(wide * rng.uniform(0.35, 0.65))]
    for _ in range(int(tall * rng.uniform(0.6, 0.95)) - 1):
        path.append(int(np.clip(path[-1] + rng.choice([-1, 0, 0, 1]), 2, wide - 3)))

    return split(tones, path)


def stain(tones, rng):
    """What the rain washed down: a darker sheet from the joint above, ending in tongues."""
    tall, wide = tones.shape
    out, left = tones.copy(), int(wide * rng.uniform(0.1, 0.4))
    reach = np.interp(np.arange(wide - left - 1), np.arange(0, wide, 3), rng.uniform(0.2, 0.95, len(range(0, wide, 3))))
    for i, down in enumerate(reach[:int(wide * 0.42) + 3]):
        column = out[1:max(3, int(down * (tall - 1))), left + i]
        column[(column > LIGHT) & (column < SHADE)] += 1

    return out


def chip(tones, rng, hand):
    """An upper corner broken off aslant: the break has the light."""
    tall, wide = tones.shape
    out, size = tones.copy(), min(tall - 2, int(rng.integers(3, 5)))
    for y in range(size):
        gone = size - y + int(rng.integers(0, 2))
        out[y, slice(0, gone) if hand == 'l' else slice(wide - gone, wide)] = -1
        out[y, gone if hand == 'l' else wide - gone - 1] = RIM

    return out


WEAR = {
    'pits': pits, 'crack': crack, 'stain': stain,
    'chip-l': lambda tones, rng: chip(tones, rng, 'l'), 'chip-r': lambda tones, rng: chip(tones, rng, 'r'),
}
