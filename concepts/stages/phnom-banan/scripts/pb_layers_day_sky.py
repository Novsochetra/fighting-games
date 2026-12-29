"""The afternoon sky over the river and the bridge, one plate for both: the painted blue going over
into cream at the horizon, the great cloud bank of the mock river screen low over the plain with a
clear place on the right for the hill, the painted small clouds over it, and the far ranges."""
from pb_art import pieces
from pb_layers_day_kit import Image, art, blank, folded, np, rgb
from pb_layers_day_shore import distant_hills, near_to
from pb_layers_day_water import HORIZON, RIVER, glints as light_on, river
from pb_layers_day_kit import ramp

WIDTH = 470
SKY = [(0, '#7fb1c6'), (40, '#8dbaca'), (66, '#a3c6cd'), (84, '#c3d5cd'), (98, '#e2e0cc'), (108, '#f1e8cd')]
CREAM, HALF, SHADE = '#fdf6dc', '#e3e8d8', '#b9ced3'


def graded_sky(width, stops=None, rows=HORIZON, seed=5, steps=17):
    """The sky in quiet steps, each edge broken into level streaks as thin cloud breaks it."""
    chance = np.random.default_rng(seed)
    colours = ramp(stops or SKY)
    tones = np.array([colours(row) for row in np.linspace(0, rows - 1, steps)])
    level = np.arange(rows)[:, None] / (rows - 1) * (steps - 1) + np.zeros((1, width))

    for row in range(rows):
        x = -int(chance.integers(0, 30))
        while x < width:
            run = int(chance.integers(8, 46))
            level[row, max(0, x):x + run] += chance.normal(0, 0.24)
            x += run

    return tones[np.clip(np.round(level), 0, steps - 1).astype(int)]


def bank():
    """The mock's cumulus bank, 232 columns: three tones on clear, whole down to its last row, as the
    woods that hid its foot are not here."""
    values = np.asarray(art('mock-river', 460, keyed=False))[14:104, :232].copy()
    out = np.zeros_like(values)
    cream = near_to(values, ('f5f1d1', 'f3ebc4', 'e7d2af'), 6)
    half = near_to(values, ('dfeed1',), 6)
    out[cream] = (*rgb(CREAM).astype(int), 255)
    out[half] = (*rgb(HALF).astype(int), 255)
    for x in range(out.shape[1]):
        rows = np.flatnonzero(cream[:, x])
        if len(rows):
            hole = np.arange(90) > rows.min() + 12
            out[hole & (out[:, x, 3] == 0), x] = (*rgb(CREAM).astype(int), 255)

    return falling(out)


def falling(values, over=70):
    """The bank sinks away to its right end, so that it goes under behind the hills."""
    height, width = values.shape[:2]
    chance = np.random.default_rng(8)
    for x in range(width - over, width):
        near = (width - 1 - x) / over
        values[:round(height * (1 - near ** 0.6) + 3 * np.sin(x * 0.55) + chance.integers(0, 2)), x] = 0

    return Image.fromarray(values, 'RGBA')


def puff(cloud, left, right):
    """One heap of the bank, its cut sides rounded off."""
    values = np.asarray(cloud).copy()[:, left:right]
    height, width = values.shape[:2]
    across = np.abs(np.arange(width) - (width - 1) / 2) / (width / 2)
    foot = height - 14
    for x in range(width):
        reach = np.sqrt(max(0, 1 - across[x] ** 2.4)) * foot
        values[:max(0, round(foot - reach + 4 * np.sin(x * 0.9))), x] = 0

    return Image.fromarray(values, 'RGBA')


def shaded(cloud, amount=5):
    """The under side of each puff goes to the sky's blue, as the light stands over its left."""
    values = np.asarray(cloud).copy()
    solid = values[..., 3] > 0
    half = solid & (np.abs(values[..., :3].astype(int) - rgb(HALF)).sum(-1) < 6)
    under = np.zeros_like(half)
    under[:-amount] = ~solid[amount:]
    under[:-2] |= ~solid[2:]
    low = half & under
    values[low, :3] = rgb(SHADE)

    return Image.fromarray(values, 'RGBA')


def small_clouds():
    """The nine clouds of the painted river sky, each alone."""
    values = np.asarray(art('sky-river', None, keyed=False, colours=32)).copy()
    values[:, :][near_to(values, ('95bac5', '91b9c3', '99bec6', '9abec6'), 6)] = 0
    values[70:] = 0

    return [one for one in pieces(Image.fromarray(values, 'RGBA'), gap=2, smallest=60) if one.height < 30]


def plate():
    sky = Image.fromarray(np.dstack([graded_sky(WIDTH), np.full((HORIZON, WIDTH), 255)]).round().astype(np.uint8), 'RGBA')
    out = blank(WIDTH)
    out.alpha_composite(sky)
    cloud = shaded(bank())
    out.alpha_composite(cloud, (0, 14))
    low = shaded(puff(bank(), 90, 150))
    out.alpha_composite(low, (398, 58))
    out.alpha_composite(shaded(puff(bank(), 10, 66)), (436, 50))
    for cloud, x, y in zip(small_clouds(), (248, 330, 292), (52, 40, 66)):
        out.alpha_composite(cloud, (x, y))

    out.alpha_composite(distant_hills().crop((70, 0, 70 + WIDTH, 34)), (0, HORIZON - 31))
    water = np.dstack([river(WIDTH, ramp(RIVER)), np.full((216 - HORIZON, WIDTH), 255)])
    out.alpha_composite(Image.fromarray(water.round().astype(np.uint8), 'RGBA'), (0, HORIZON))

    return folded(out, 40)


def glints():
    return light_on(620)


if __name__ == '__main__':
    import sys
    plate().save(sys.argv[1])
