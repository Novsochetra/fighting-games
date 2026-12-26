"""The Gallop's lake, from the painting `np-water-plane-b` on the painter's own pixels: a calm deep
morning lake, its brush only just seen, straw under the horizon and dark jade at the raft. Its light is
gathered to one narrow road of the sun. The strokes that go by over it lie in lanes, each as fast as
its row stands far off (`render/scene/gallop/lake-lanes.js`, which holds the same LANES): the upper
half of that sheet is the quiet lake's, few and faint, the lower half is only shown in the sun's road.
"""
import numpy as np
from PIL import Image

from np_fit import folded
from np_gallop_brush import even_tone, strokes, tone
from np_gallop_sky import gallop_woods, painted_sky
from np_layers_water_kit import TALL, mix, rgb
from np_layers_water_shore import GALLOP_HORIZON, reflected_rows

GOLD = '#efd9a8'
FOAM = '#c3cfb4'
DEEP = '#26504f'
SHORE_LIGHT = '#dcc795'
SUN = 88
MIRRORED = 72

# the first row of each lane of ripples and how many it has; the last meets the raft's waterline
LANES = [(97, 2), (99, 2), (101, 3), (104, 3), (107, 4), (111, 4), (115, 5), (120, 5), (125, 6), (131, 6),
         (137, 7), (144, 7), (151, 8), (159, 8), (167, 9), (176, 9), (185, 10)]

# how much of the painter's light and dark the calm lake keeps, far off and near
CALM = (2, 4)
# the sun's road: how wide it is at the horizon and at its foot
ROAD = (9, 34)
# the painting's own glint lies here
GLINT = 142


def road_at(x, down):
    half = ROAD[0] + (ROAD[1] - ROAD[0]) * down

    return np.clip(1.25 - np.abs(x - SUN) / half, 0, 1)


def water_rows(plate):
    """The brush lies on the lake's own tone; far off under the sun its light strokes stand in gold,
    and nearer the running ones have the road to themselves."""
    width = plate.shape[1]
    along = np.arange(width)
    for row in range(GALLOP_HORIZON, TALL):
        deep = row - GALLOP_HORIZON
        down = deep / (TALL - GALLOP_HORIZON)
        at = (along + GLINT - SUN) % strokes().shape[1]
        light = strokes()[deep][at]
        calm = CALM[0] + (CALM[1] - CALM[0]) * down
        lake = even_tone(row) + np.clip(light, -1.6, 1.6)[:, None] * calm
        road = road_at(along, down)
        lit = np.clip(light + 1.1 * road - 1.1, 0, 1) * (road > 0) * max(0, 0.7 - 2.6 * down)
        plate[row] = lake + (rgb(GOLD) - lake) * (np.ceil(lit * 3) / 3)[:, None]


def calm_plate():
    sky = painted_sky()
    wide = np.concatenate([sky, sky[:, ::-1][:, :MIRRORED]], axis=1)
    plate = np.zeros((TALL, wide.shape[1], 3))
    top = folded(Image.fromarray(wide.round().astype(np.uint8)).convert('RGBA'), 18)
    plate[:GALLOP_HORIZON] = np.asarray(top)[..., :3]

    water_rows(plate)
    gallop_woods(plate)
    reflected_rows(plate, GALLOP_HORIZON, 5)
    plate[GALLOP_HORIZON] = mix(plate[GALLOP_HORIZON], rgb(SHORE_LIGHT), 0.5)
    done = Image.fromarray(np.clip(plate, 0, 255).round().astype(np.uint8)).convert('RGBA')

    return folded(done, 64)


def breaths(chance, wide):
    """Where the wind touches the water, between long calm stretches: 1 in the heart of a breath."""
    touched = np.zeros((TALL - GALLOP_HORIZON, wide))
    along = np.arange(wide)
    for first, rows in LANES:
        near = (first - GALLOP_HORIZON) / (TALL - GALLOP_HORIZON)
        for i in range(3):
            middle = (i + chance.uniform(0.1, 0.9)) * wide / 3
            away = np.abs((along - middle + wide / 2) % wide - wide / 2)
            lane = slice(first - GALLOP_HORIZON, first - GALLOP_HORIZON + rows)
            touched[lane] = np.maximum(touched[lane], np.clip(1.3 - away / (20 + 34 * near), 0, 1))

    return touched


def long_ones(line, least):
    """Without the crumbs of a stroke: they would only flicker as the lane goes by."""
    edges = np.flatnonzero(np.diff(np.concatenate([[0], line.astype(int), [0]])))
    kept = np.zeros_like(line)
    for start, stop in zip(edges[::2], edges[1::2]):
        kept[start:stop] = stop - start >= least

    return kept


def strokes_of(where, inks):
    """The painter's strokes, whole, where `where` lets them; `inks` are (over which strength, or
    under it where that is less than nothing, in which ink, how much of it far off and near)."""
    light = strokes()
    sheet = np.zeros((*light.shape, 4))
    for deep in range(1, 99):
        row, near = GALLOP_HORIZON + deep, deep / len(light)
        for over, ink, (far_off, close) in inks:
            mine = where[deep] & ((light[deep] < over) if over < 0 else (light[deep] > over))
            mine = long_ones(mine, 3 + int(4 * near))
            sheet[deep, mine] = (*mix(tone(row), rgb(ink), far_off + (close - far_off) * near), 255)

    return sheet[1:99]


def lanes():
    quiet = breaths(np.random.default_rng(41), strokes().shape[1]) > 0.35
    calm = strokes_of(quiet, [(-1.1, DEEP, (0.16, 0.2)), (1.05, FOAM, (0.2, 0.17))])
    lit = strokes_of(np.ones_like(quiet), [(0.75, GOLD, (0.4, 0.2)), (1.3, GOLD, (0.75, 0.4))])

    return folded(Image.fromarray(np.concatenate([calm, lit]).round().astype(np.uint8), 'RGBA'), 24)


# the strip of far water before the near trees' feet: its rows, and the screen row its first lies on
BACK_ROWS, BACK_TOP, BACK_WIDE = 26, 178, 512


def back(frame):
    """Clear but for a slick here and there, so the lanes behind it are seen; each swells and shrinks:
    more or less of the same stroke of the painter's shows."""
    light = strokes()[-BACK_ROWS:, :BACK_WIDE]
    swell = 0.25 * np.sin(np.pi * (frame / 2 + np.arange(BACK_WIDE) / 64))
    sheet = np.zeros((BACK_ROWS, BACK_WIDE, 4))
    for row in range(3, 20):
        ink = tone(BACK_TOP + row)
        sheet[row, long_ones(light[row] > 1.35 + swell, 5)] = (*mix(ink, rgb(FOAM), 0.24), 255)
        sheet[row, long_ones(light[row] < -1.4 - swell, 5)] = (*mix(ink, rgb(DEEP), 0.22), 255)

    return Image.fromarray(sheet.round().astype(np.uint8), 'RGBA')


if __name__ == '__main__':
    from np_art import save

    for step in range(4):
        save(back(step), f'fx/gallop-flood-back-{step}.png')

    save(calm_plate().convert('RGB'), 'gallop-plate.png')
    save(lanes(), 'fx/gallop-lanes.png')
