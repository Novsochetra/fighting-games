"""The fishermen's house on its stage, 207 wide: three bays of the ordered long house. Its ridge is drawn
level 48 rows over the floor, where one walks on it, and kicks up at both gables; the cap of the ridge
is a deck of its own (`brRidge96`), laid over it."""
import numpy as np
from PIL import Image

from pb_art import BACKDROPS
from pb_dress_day_tools import columns, rows, trim
from pb_fit import folded
from pb_bamboo_parts import post_run
from pb_bamboo_sheet import SCALE, enlarged, on_pixels
from pb_bridge_tones import deck_tones
from pb_zone_bridge_poles import keep
from pb_zone_bridge_things import ordered, seasoned
from pb_index import boxes_of

# rows of the picture: the walked ridge, 48 over the floor on row 68, and where the thatch ends
RIDGE, EAVES = 20, 40


def short_house():
    """The painted house with one length taken out of its first and one of its last bay, and the bay of
    the caged bird left out."""
    whole = ordered('fisher-house')
    house = trim(whole.crop(tuple(boxes_of(whole)[0])))
    short = columns(house, (0, 30), (60, 198), (340, 379))

    return rows(short, (0, 30), (36, 64), (67, 72))


def wanted_ridge(x, width):
    """The ridge's row at column x: level over the walk, up a hand at each gable, down past it."""
    away = abs(x - (width - 1) / 2) - 50
    if away <= 0:
        return RIDGE

    return RIDGE - round(min(9, (away / 34) ** 1.6 * 9))


def thatched(house):
    """The thatch redrawn column by column between the wanted ridge and its own ragged eaves, its rows
    kept in order, a few of them left out or told twice."""
    values = np.asarray(house)
    height, width = values.shape[:2]
    out = np.zeros((height + 8, width, 4), np.uint8)
    out[8 + 30:] = values[30:]
    for x in range(width):
        solid = np.flatnonzero(values[:30, x, 3] > 0)
        if not len(solid):
            continue

        top, foot = solid[0], solid[-1] + 1
        first = wanted_ridge(x, width) if 20 <= x < width - 20 else top + 8
        want = foot + 8 - first
        picked = np.round(np.linspace(0, foot - top - 1, max(1, want))).astype(int) + top
        out[first:first + len(picked), x] = values[picked, x]

    return Image.fromarray(out)


def weathered(house):
    """Grey gold thatch, darker and a little mossed to the right and under each ragged course."""
    out = seasoned(house, turn=11, fade=0.66, light=0.9)
    values = np.asarray(out).astype(float).copy()
    height, width = values.shape[:2]
    across = np.linspace(0, 1, width)[None, :, None]
    roof = values[:EAVES]
    roof[..., :3] *= 1.04 - 0.26 * across
    chance = np.random.default_rng(3)
    for _ in range(16):
        x, y = int(chance.integers(70, width - 14)), int(chance.integers(24, 36))
        for step in range(int(chance.integers(3, 9))):
            spot = min(height - 1, y + step // 4), min(width - 1, x + step)
            if values[spot][3] > 0:
                values[spot][:3] = (112, 116, 66)

    return Image.fromarray(np.clip(values, 0, 255).round().astype(np.uint8))


LAMP, REACH = (74, 37), 30


def unblackened(picture):
    """The painter's black goes to the dark of old wood."""
    values = np.asarray(picture).astype(float).copy()
    light = values[..., :3] @ (0.3, 0.59, 0.11)
    share = np.clip((52 - light) / 52, 0, 1)[..., None]
    values[..., :3] = values[..., :3] * (1 - share * 0.75) + np.array((50, 36, 30)) * share * 0.75 * (values[..., 3:] > 0)

    return Image.fromarray(values.round().astype(np.uint8))


def lamplit(house):
    """The lantern's light on the woven wall and on the floor under it, in three steps with a broken edge."""
    values = np.asarray(house).astype(float).copy()
    chance = np.random.default_rng(8)
    for y in range(EAVES - 4, values.shape[0]):
        for x in range(LAMP[0] - REACH, LAMP[0] + REACH):
            away = np.hypot((x - LAMP[0]) * 0.9, y - LAMP[1]) / REACH + chance.uniform(-0.05, 0.05)
            red, green, blue, there = values[y, x]
            if not there or away > 1 or red > 190:
                continue
            step = (0.5, 0.3, 0.14)[int(away * 3 - 1e-6)] if away > 0 else 0.5
            values[y, x, :3] = np.minimum(np.array((red, green, blue)) * (1 + step * np.array((1.5, 0.95, 0.35))) + step * np.array((34, 14, 0)), 255)

    return Image.fromarray(values.round().astype(np.uint8))


def cap(house, width=112, seed=7):
    """A second layer of the roof's own thatch over the ridge under one long pole, a little paler, its ragged
    edge shading what is under it."""
    random = np.random.default_rng(seed)
    roof = np.asarray(house).astype(float)
    top, left = int(np.argmax(roof[:, house.width // 2, 3] > 0)), (house.width - width) // 2
    out = np.zeros((20, width, 4))
    for x in range(width):
        near = min(x, width - 1 - x)
        deep = 9 + int(random.integers(0, 4)) - max(0, 6 - near)
        strand = roof[top : top + 13, left + (x + 41) % width]
        for row in range(deep):
            out[4 + row, x] = np.clip(strand[row] * ((1.1,) * 3 + (1,)), 0, 255)
        if near > 2:
            out[4 + deep, x] = (*roof[top + deep, left + x, :3] * 0.62, 255)
    sheet = enlarged(Image.fromarray(out.round().astype(np.uint8)))
    sheet.alpha_composite(post_run(3, width - 4).transpose(Image.ROTATE_90), (2 * SCALE, 4 * SCALE))

    return deck_tones(on_pixels(sheet), walk=20)


def stall():
    """The thatched stall of the last stub, in the house's own weather."""
    return folded(seasoned(Image.open(BACKDROPS / 'dress/fish-stall.png').convert('RGBA'), turn=11, fade=0.7, light=0.92), 16)


def build():
    keep('br-stall', stall())
    house = trim(folded(lamplit(unblackened(weathered(thatched(short_house())))), 16))
    keep('br-house', house)


if __name__ == '__main__':
    build()
