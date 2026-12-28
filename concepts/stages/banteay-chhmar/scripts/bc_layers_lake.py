"""The one lake that the Long Causeway and the Moat share: its sky, its water in flat level strokes that
grow to the front, and the leaves and blossoms that lie on it in fields.
"""
import numpy as np
from PIL import Image

from bc_fit import folded
from bc_layers_kit import TALL, mirrored, ramp, rgb, solid, stand, strokes, toned
from bc_layers_sky import air, clouded

HORIZON = 95
BLOSSOMS = {
    'large': ['.....h.....', '..h.hhh.h..', '..hhhhhhh..', 'h.hhbhbhh.h', 'hhhbbbbbhhh', '.hbbbybbbh.', '..bbsssbb..', '...sssss...'],
    'middle': ['...h...', '.hhhhh.', 'hhbhbhh', '.bbybb.', '..sss..'],
    'small': ['.h.', 'hhh', '.b.'],
    'bud': ['.h.', '.hh', 'hbb', '.b.', '.s.', '.s.', '.s.'],
}
PETALS = {'h': '#fff8e4', 'b': '#f2dfb8', 's': '#c8b088', 'y': '#e8a848'}


def water(width, stops, seed, sun):
    """From the pale far edge down to the deep: level strokes, calm lens-shaped patches of sky between."""
    rows = TALL - HORIZON
    down, across = np.mgrid[:rows, :width].astype(float)
    grow = strokes((rows, width), seed, 5, 22, lambda row: 0.7 + row / 26)
    # near the front a stroke is two rows deep
    thick = grow.copy()
    thick[48:] = grow[48 + (np.arange(rows - 48) // 2) * 2]
    east = (across - sun) / (down + 30) * 30
    calm = np.sin(east * 0.05 + down * 0.13) + np.sin(east * 0.021 - down * 0.23 + 2.0)
    field = (down / rows) ** 0.72 + (thick - 0.5) * (0.05 + 0.1 * down / rows) - np.clip(calm - 0.9, 0, 1) * 0.16

    return toned(np.clip(field, 0, 0.999), ramp(stops, 17))


def plate(width, sky, stops, clouds, seed):
    upper = clouded(air(width, HORIZON, sky), HORIZON, clouds)
    lower = water(width, stops, seed, sky['sun'])

    return folded(solid(np.concatenate([np.asarray(upper)[..., :3].astype(float), lower])), 32)


def blossom(kind):
    drawn = BLOSSOMS[kind]
    out = np.zeros((len(drawn), len(drawn[0]), 4), np.uint8)
    for y, line in enumerate(drawn):
        for x, mark in enumerate(line):
            if mark != '.':
                out[y, x] = (*rgb(PETALS[mark]).astype(int), 255)

    return Image.fromarray(out)


def pad(out, at, half, tones, chance):
    """One leaf on the water: lit at its back edge, a notch toward one side, its own dark line under it."""
    (x, row), (across, deep) = at, half
    under, shade, body, light = tones
    notch = chance.uniform(-0.8, 0.8)
    for i in range(-deep, deep + 2):
        reach = across * np.sqrt(max(0, 1 - (i / (deep + 0.5)) ** 2)) if i <= deep else across * 0.7
        left, right = int(round(x - reach)), int(round(x + reach))
        line = out[row + i, max(0, left):max(0, right + 1)] if row + i < TALL else out[:0, 0]
        line[:] = under if i > deep else light if i == -deep else body if i < deep or deep == 0 else shade
        if deep > 1 and 0 < i <= deep:
            cut = int(round(x + notch * across * i / deep))
            out[row + i, max(0, cut):max(0, cut + 2)] = under
        if deep > 1 and -deep < i < deep:
            lit = int(left + (right - left) * 0.3)
            out[row + i, max(0, left):max(0, lit)] = light if i < 0 else body


def field(canvas, stretch, look):
    """Leaves in drifts between two columns, from `rows[0]` back to `rows[1]` front, blossoms standing in them."""
    out = np.asarray(canvas).copy()
    chance = np.random.default_rng(look['seed'])
    (left, right), (back, front) = stretch, look['rows']
    tones = [(*rgb(tone).astype(int), 255) for tone in look['tones']]
    drift = chance.uniform(0, 6.28, 2)
    blooms = []
    for row in range(back, front + 1, look.get('step', 2)):
        near = (row - 95) / 90
        across = 2.2 + 13 * near ** 1.25
        x = left + chance.uniform(0, 3 * across)
        while x < right:
            ends = min((x - left) / 60, (right - x) / 60, 1)
            thick = np.sin(x * 0.021 + drift[0] + row * 0.05) + np.sin(x * 0.047 + drift[1] - row * 0.11)
            if thick > look['gaps'] + (1 - ends) * 1.6:
                size = across * chance.uniform(0.7, 1.2)
                pad(out, (int(x), row), (size, max(0, int(round(size * 0.24)))), tones, chance)
                if chance.random() < look['bloom']:
                    blooms.append((int(x), row))

            x += across * chance.uniform(1.7, 3.4)

    canvas = Image.fromarray(out)
    for x, row in blooms:
        kind = 'large' if row > 150 else 'middle' if row > 124 else 'small'
        kind = 'bud' if row > 124 and chance.random() < 0.3 else kind
        piece = blossom(kind)
        stand(canvas, mirrored(piece) if chance.random() < 0.5 else piece, x - piece.width // 2, row - 1)

    return canvas
