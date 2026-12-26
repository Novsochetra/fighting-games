"""What stands loose on the Gallery Roofs, out of ChatGPT's sheets `watch-r`, `hides-r`, `camp-r` and `small-r`: the
raiders' lookout and the trunk that bridges the first bay, what one hides behind, the cooking fire, the stone lamp
that lights by itself, and the small things."""
import numpy as np

from bm_new_field_things import on_foot
from bm_new_sheet import pieces, saved

ART = 'apps/web/games/steel-and-dust-2/assets/backdrops/beng-mealea'


def reduced(part, width, rows):
    """Smaller, of its own pixels only: each spot takes the one of those it covers that is nearest to their mean."""
    small = np.zeros((rows, width, 4), int)
    down, across = part.shape[0] / rows, part.shape[1] / width
    for y in range(rows):
        band = part[int(y * down) : max(int(y * down) + 1, int(np.ceil((y + 1) * down)))]
        for x in range(width):
            spot = band[:, int(x * across) : max(int(x * across) + 1, int(np.ceil((x + 1) * across)))].reshape(-1, 4)
            solid = spot[spot[:, 3] > 0]
            if len(solid) * 2 >= len(spot):
                small[y, x] = solid[np.abs(solid[:, :3] - solid[:, :3].mean(axis=0)).sum(axis=1).argmin()]

    return small


# the tones of what the key has blushed, for one step of light
STONE, STRAW, WOOD = (1.32, 0.95, 0.56), (1.22, 1.02, 0.5), (1.3, 0.95, 0.66)


def clean(part, tone):
    """No red of the key on thin things: such a pixel keeps its light and takes the thing's own tone."""
    red, green, blue = (part[..., i] for i in range(3))
    blush = (part[..., 3] > 0) & (red > green * 1.22) & ((blue > green * 0.72) | (red > green * 1.7))
    light = part[..., :3] @ np.array([0.3, 0.59, 0.11])
    part = part.copy()
    part[blush, :3] = np.minimum(light[blush][:, None] * np.array(tone), 255)

    return part


# the sheet is a little redder than the roofs it was painted for
LESS_RED = np.array([0.95, 1.0, 0.84])


def matched(part):
    """In the roofs' own brown; fire stays fire."""
    warm = (part[..., 0] < 215) & (part[..., 3] > 0)
    part = part.copy()
    part[warm, :3] = np.minimum(part[warm, :3] * LESS_RED, 255)

    return part


def by(part, share):
    return reduced(part, round(part.shape[1] * share), round(part.shape[0] * share))


def cuts(name):
    return [part for _, _, part in pieces(name)]


def decks():
    watch, _, _, trunk, _ = (clean(part, WOOD) for part in cuts('watch-r'))
    # its posts are cut to the height it stands over the first roof
    saved(reduced(watch, 50, 78)[:50], f'{ART}/decks/roofs-watch.png')
    saved(reduced(trunk, 116, 52), f'{ART}/decks/roofs-trunk.png')


def hides():
    sail, sledge, jars, _ = (matched(part) for part in cuts('hides-r'))
    saved(reduced(sail, 44, 44), f'{ART}/dress/roofs-tarp.png')
    saved(reduced(sledge, 42, 46), f'{ART}/dress/roofs-sledge.png')
    saved(reduced(jars, 44, 48), f'{ART}/dress/roofs-jars.png')


def fires():
    parts = [matched(part) for part in cuts('camp-r')]
    for index, part in enumerate(parts[:6]):
        saved(reduced(part, 58, 35), f'{ART}/dress/roofs-pot-{index}.png')

    lamps = on_foot(parts[6:])
    # out, and lit
    for index in (0, 2):
        saved(reduced(lamps[index], 22, 40), f'{ART}/dress/roofs-lamp-{index}.png')


# the sheet's pieces by their order on it: (name, piece, how large)
SMALL = [
    ('bud-0', 0, 0.68), ('buds', 5, 0.62), ('bud-fallen', 6, 0.68),
    ('grass-0', 7, 0.8), ('grass-1', 8, 0.8), ('grass-2', 9, 0.8), ('grass-3', 10, 0.9),
    ('fern-0', 11, 0.8), ('fern-1', 12, 0.8), ('moss-0', 13, 0.8), ('moss-1', 14, 0.8), ('moss-2', 15, 0.8),
    ('rubble-0', 20, 0.8), ('rubble-1', 21, 0.8), ('coil', 23, 0.75), ('leaves', 25, 0.8),
    ('jar', 26, 0.72),
]
CANDLES = slice(27, 31)
TONES = {'grass': STRAW, 'fern': STRAW, 'moss': STRAW}


def small():
    parts = cuts('small-r')
    for name, index, share in SMALL:
        tone = TONES.get(name.split('-')[0], STONE)
        saved(by(clean(parts[index], tone), share), f'{ART}/dress/roofs-{name}.png')

    for index, part in enumerate(on_foot(parts[CANDLES])):
        saved(by(part, 0.7), f'{ART}/dress/roofs-candle-{index}.png')


def main():
    decks()
    hides()
    fires()
    small()


if __name__ == '__main__':
    main()
