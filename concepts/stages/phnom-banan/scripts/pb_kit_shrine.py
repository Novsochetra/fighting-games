"""The Shrine Cave's kit, `pb-shrine`: smooth cream limestone in flowing folds and rounded pads, mint and
teal in its shade, rust where water ran; stalactites of every length under its roofs, in groups."""
import numpy as np

from pb_kit_cave_flow import flow_field, hung_drips, stains, torn
from pb_kit_cave_matter import calmed, line, noise, paint, ramp, stacked
from pb_kit_cave_parts import CELL, ENDS, cast, in_half, rim_kit
from pb_kit_shrine_edges import BULGES, foot, side
from pb_kit_shrine_pad import WALK, crown, hang, nub, pool, skin, turned

CREAM = ramp('#16323a', '#234a50', '#3f625e', '#6c7664', '#988b6c', '#bfa77c', '#dcc592', '#f1e0b0', '#fdf4d6')
PALE = ramp('#16323a', '#234a50', '#3b6462', '#607c6f', '#8b957c', '#b4ac89', '#d4c89c', '#ecdfb6', '#fbf4d8')
MINT = ramp('#16323a', '#234a50', '#376866', '#56867e', '#7ca392', '#a2bfa6', '#c6d7b6', '#e3eac8', '#f8f8e0')
OCHRE = ramp('#1d3436', '#37473d', '#5f5a42', '#87704a', '#ab8a55', '#c9a768', '#e2c587', '#f2dfae', '#fff4d6')
STONE = np.array([CREAM, PALE, MINT, OCHRE])
WET = ramp('#4f9a94', '#8fd0c2', '#e4fbee')
RAMPS = (CREAM, PALE, MINT, OCHRE, WET)
SHADE = (22, 50, 58)

RUN, WALL = 480, (512, 256)
# the water of the chasm's pool, in the world's rows, which are the wall's own
WATER = 192
NUBS = ((37, 5, 2), (41, 3, 1), (118, 4, 1), (171, 7, 2), (176, 4, 2), (180, 3, 1), (262, 3, 1), (309, 5, 2), (398, 6, 2), (403, 4, 1), (446, 3, 1))
POOLS = ((62, 15), (78, 9), (214, 12), (341, 18), (360, 8))


def roof_shade(rows):
    """Rows 224 to 255 lie at the screen's top, over row 0: the roofs fall into shade up there. It comes
    in from row 204, under the view, so a wall laid a little out of step shows no line."""
    up = np.where(rows >= 224, 256 - rows, -rows)

    return np.maximum(np.clip((up + 70) / 90, 0, 1), np.clip((rows - 204) / 20, 0, 1)) * 1.6


def wall():
    tones, field = flow_field(WALL, 9, 3, dict(base=4.0, flute=0.7))
    tones = calmed(hung_drips(tones, field, 46, 3))
    rows = np.arange(WALL[1])[:, None]
    tones -= roof_shade(rows) + np.interp(rows, (WATER - 14, WATER - 3, WATER + 4), (0, 0.5, 1.1))
    where = noise(WALL, (80, 70), 23) + torn(WALL, 24) * 0.8
    kinds = np.where(where > 0.45, 2, np.where(where > 0.1, 1, 0))

    return paint(tones, STONE, np.where(stains(WALL, field, 33), 3, kinds))


def top(width, seed, ends=''):
    down = turned(hang(width, seed, 4, 11), ends)
    tones, wet = skin(down, seed, ends), np.full((32, width), np.nan)
    if not ends:
        crown(tones, seed + 3)
        for x, tall, half in NUBS:
            nub(tones, x, tall, half)
        for x, wide in POOLS:
            pool(tones, wet, x, wide)

    pale = line(width, 34, seed + 5) + 0.5 * line(width, 5, seed + 6) > 0.5

    return cast(stacked(paint(tones, STONE, pale[None] * 1), paint(wet, WET)), SHADE)


def tread(width, seed, ends):
    down = hang(width, seed, 4.2, 3.4).clip(4, 7)

    return in_half(paint(skin(down, seed, ends), CREAM)[WALK:])


def kit():
    # the fringe borrows this kit's colours
    from pb_kit_shrine_fringe import hanging

    wide = lambda key: RUN if key == 'run' else CELL
    tops = {key: top(wide(key), 60 + i, ends) for i, (key, ends) in enumerate(ENDS.items())}
    treads = {key: tread(wide(key), 80 + i, ends) for i, (key, ends) in enumerate(ENDS.items())}
    art = dict(side=lambda *asked: paint(side(*asked), CREAM), foot=lambda *asked: paint(foot(*asked), CREAM), sides=BULGES)

    return dict(rim_kit(art, tops, SHADE), treads=treads, fill=wall(), fringe=hanging())
