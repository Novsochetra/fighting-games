"""The diggers' end of the Shrine Cave: the cave's own wall in lamp light, from the torn edge where the
mint of the day stops, and under the floor the hollow the diggers stand over, cold light coming up."""
import numpy as np
from PIL import Image

from pb_art import BACKDROPS, save
from pb_fit import folded
from pb_layers_cave_kit import TALL, placed, read
from pb_layers_day_kit import LIGHT, mix, rgb
from pb_zone_shrine_hollow import teeth

FROM, TO = 884, 1302
FLOOR = 171
# (offset, row, reach) of the lights that lie on the wall
LAMPS = [(1064, 100, 128), (1006, 150, 84), (1098, 156, 66)]
AMBER = ['#33302c', '#4b3c30', '#684b34', '#8a6239', '#b08045', '#d0a05c', '#e8c581']
# the painting of the Deep that is seen under the floor, and the offset it starts at
SEEN, HOLE = (84, 72, 276, 117), 960
MIST = '#5fa8a4'
COLD = ['#22343a', '#294a50', '#336468', '#4a8582', '#77aea0']


def rock_steps(x0, wide):
    wall = np.asarray(Image.open(BACKDROPS / 'pb-shrine-back.png').convert('RGB')).astype(float)
    light = wall @ LIGHT

    return light[:, (np.arange(wide) + x0) % light.shape[1]]


def torn_edge(seed=17):
    """The column the lamp-lit wall begins on, row by row: it leans in toward the squeeze's roof."""
    chance = np.random.default_rng(seed)
    out, bite = [], 0
    for row in range(TALL):
        if row % 3 == 0:
            bite = int(np.clip(bite + chance.integers(-2, 3), -5, 5))

        out.append(round(26 - 10 * np.sin(row / 216 * np.pi) + bite))

    return out


def lit(x, y, chips):
    # the light's own edge runs in upright chips, as the rock takes it
    worn = chips[x % len(chips)] + (x * 7 // 3 + y // 5) % 3
    glow = [max(0, 1 - (np.hypot(x - at, (y - row) * 1.25) + worn) / reach) for at, row, reach in LAMPS]

    return max(glow)


def wall():
    wide = TO - FROM
    rock, edge = rock_steps(96, wide), torn_edge()
    chips = np.repeat(np.random.default_rng(8).integers(-7, 8, 97), 3)
    out = np.zeros((TALL, wide, 4), np.uint8)
    for row in range(TALL):
        for i in range(max(0, edge[row]), wide):
            grain = (rock[(row + 30) % rock.shape[0], i] - 122) / 46
            if row < FLOOR:
                level = 1.3 + 3.6 * lit(FROM + i, row, chips) + grain * 0.75
                ink = rgb(AMBER[int(np.clip(round(level), 0, 6))])
            else:
                level = 0.2 + (row - FLOOR) / 13 + grain * 0.6
                ink = rgb(COLD[int(np.clip(round(level), 0, 4))])

            if i - edge[row] < 2:
                ink = mix(ink, rgb('#e9dfb4'), 0.7 - 0.3 * (i - edge[row]))

            out[row, i] = (*np.asarray(ink).round().astype(np.uint8), 255)

    return Image.fromarray(out, 'RGBA')


def in_lamp_light(piece, dim=0):
    values = np.asarray(piece).copy()
    shown = values[..., 3] > 0
    steps = np.clip(np.round((values[..., :3].astype(float) @ LIGHT) / 40 - dim), 0, 6).astype(int)
    values[shown, :3] = np.array([rgb(ink) for ink in AMBER])[steps[shown]].round().astype(np.uint8)

    return Image.fromarray(values, 'RGBA')


def columns():
    source = read('columns', 543, keyed=True, colours=40)

    return [(in_lamp_light(source.crop((138, 8, 188, 170)), 1), 1098 - FROM, 24),
            (in_lamp_light(source.crop((7, 8, 72, 170)), 2), 1168 - FROM, 24),
            (in_lamp_light(source.crop((192, 45, 268, 170)).resize((76, 125), 0), 2), 1042 - FROM, 62)]


def below(canvas):
    """What is seen of the Deep under the boards: its own columns, far down in the light that comes up
    from the blue stones, and the first of those."""
    view = np.asarray(read('cavern-deep', 418).crop(SEEN).convert('RGB')).astype(float)
    brow = teeth(view.shape[1], 9, 12)
    for i in range(view.shape[1]):
        for row in range(FLOOR, TALL):
            far = mix(view[row - FLOOR, i], rgb(MIST), round((0.12 + (row - FLOOR) / 110) * 10) / 10)
            ink = rgb(COLD[0]) if row < FLOOR + 8 + brow[i] else far
            canvas[row, HOLE - FROM + i] = (*ink.round().astype(np.uint8), 255)

    whole = Image.fromarray(canvas, 'RGBA')
    for name, x in (('cv-aqua-small-0', 1040), ('cv-aqua-fan-0', 1088), ('cv-aqua-tiny-0', 1122)):
        stone = Image.open(BACKDROPS / f'dress/{name}.png').convert('RGBA')
        whole.paste(stone.crop((0, 0, stone.width, stone.height - 5)), (x - FROM, TALL + 5 - stone.height), stone.crop((0, 0, stone.width, stone.height - 5)))

    return whole


def camp():
    base = placed(TO - FROM, [(wall(), 0, 0)])
    stones = placed(TO - FROM, [(piece, x, top) for piece, x, top in columns()])
    values = np.asarray(stones).copy()
    values[FLOOR:] = 0

    whole = placed(TO - FROM, [(base, 0, 0), (Image.fromarray(values, 'RGBA'), 0, 0)])

    return folded(below(np.asarray(whole).copy()), 40)


if __name__ == '__main__':
    save(camp(), 'shrine-diggers.png')
