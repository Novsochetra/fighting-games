"""Small dripstones of the Shrine Cave, drawn a row at a time: a shrunk painting turns to specks at
this size. A spire is a stack of drips, lit on its left cheek, each drip lipping over the one below."""
import numpy as np
from PIL import Image

from pb_art import save
from pb_layers_day_kit import mix, rgb

CREAM = ['#fffbe2', '#f8e8bd', '#e3cd98', '#bfa87c', '#86988a', '#54807a']
# where across the stone each ink ends
CUTS = [0.15, 0.42, 0.6, 0.76, 0.89, 1.01]
TEAL = '#2f5f62'
# (column of its middle, height, width at the foot) of each stone, from the back to the front
GROUPS = {
    'zs-spires-22': [(14, 19, 7), (6, 29, 9), (11, 11, 8), (19, 7, 6)],
    'zs-spires-34': [(24, 36, 10), (10, 50, 12), (30, 17, 8), (17, 24, 11), (4, 13, 8)],
}
# stones that stand in the water at the foot of a bank
FEET = {
    'zs-foot': [(5, 12, 9), (19, 15, 10), (12, 21, 12), (26, 9, 8)],
}
ROOTS = {
    'zs-root-a': [(5, 13, 8), (22, 15, 9), (13, 26, 13), (8, 17, 7), (18, 20, 8)],
    'zs-root-b': [(20, 14, 9), (8, 24, 12), (14, 16, 9), (3, 11, 6)],
}


def half_widths(high, base, chance):
    """Half the stone's width by row from its tip: it widens, and swells over the end of each drip."""
    out, row = [], 0
    while row < high:
        long = int(chance.integers(4, 8))
        for i in range(min(long, high - row)):
            share = (row + i + 1) / high
            swell = 0.7 if i >= long - 3 and i < long - 1 else 0
            out.append((max(0.5, base / 2 * share ** 1.1 + swell), i == long - 1))

        row += long

    return out


def spire(out, place, inks, seed):
    """One stone with its foot on the picture's last row."""
    middle, high, base = place
    chance = np.random.default_rng(seed)
    top = out.shape[0] - high
    for i, (half, notch) in enumerate(half_widths(high, base, chance)):
        wide = 1 if i < 3 else max(2, round(half * 2))
        left = middle - wide // 2
        for x in range(wide):
            share = (x + 0.5) / wide
            level = next(step for step, end in enumerate(CUTS) if share < end)
            if notch and x > 0:
                level = min(5, level + 1)
            elif wide > 5 and 1 < x < wide - 2 and (x * 5 + i // 5 * 3 + seed) % 7 == 0:
                level = min(5, level + 1)

            if 0 <= left + x < out.shape[1]:
                out[top + i, left + x] = (*inks[level].round().astype(np.uint8), 255)


def group(stones, inks=None, seed=3):
    inks = inks or [rgb(ink) for ink in CREAM]
    wide = max(middle + base // 2 + 2 for middle, _, base in stones)
    out = np.zeros((max(high for _, high, _ in stones), wide, 4), np.uint8)
    for i, stone in enumerate(stones):
        spire(out, stone, inks, seed + i * 11)

    return Image.fromarray(out, 'RGBA')


def in_shade(share):
    return [mix(rgb(ink), rgb(TEAL), share) for ink in CREAM]


def roots(stones):
    # the same stones hung from the crust, in the shade under the floor
    return group(stones, in_shade(0.5), 7).transpose(Image.Transpose.FLIP_TOP_BOTTOM)


if __name__ == '__main__':
    for name, stones in GROUPS.items():
        save(group(stones), f'dress/{name}.png')

    for name, stones in FEET.items():
        save(group(stones, in_shade(0.2), 5), f'dress/{name}.png')

    for name, stones in ROOTS.items():
        save(roots(stones), f'dress/{name}.png')
