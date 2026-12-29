"""The rimstone terraces of the Shrine Cave: five basins of the ordered picture `rimstone`, turned so
that they pour down to the right, each standing before the next; and the small one that is the step up
out of the low hall. Their brims are level: the game lays the water, its line and its falls."""
import numpy as np
from PIL import Image

from pb_art import labelled, pieces, save, trimmed
from pb_fit import folded
from pb_layers_cave_kit import mirrored, read
from pb_layers_day_kit import LIGHT, mix, rgb
from pb_zone_shrine_hollow import hollow, pool

FROM, TO, TOP = 224, 508, 96
TALL = 226 - TOP
# still water stands at their feet, under the walk line
SUMP = 201
SHADE = [(0, '#1d4247'), (70, '#2a5458'), (105, '#477a78'), (135, '#6f9f94'), (170, '#a3c4ae')]
# (the painting's basin, left edge, walk row), from the back to the front
BASINS = [
    ('wide', 356, 184),
    ('low', 370, 168),
    ('middle', 327, 152),
    ('high', 281, 136),
    ('middle', 224, 152),
    ('tall', 250, 120),
]
SHADOWED = ('high', 'low')


def ramp(light):
    rows, inks = zip(*SHADE)

    return np.stack([np.interp(light, rows, [rgb(ink)[i] for ink in inks]) for i in range(3)], axis=-1)


def teal_shade(values):
    """The picture's slate shade goes over to the cave's teal at its own light."""
    red, green, blue = (values[..., i].astype(float) for i in range(3))
    light = values[..., :3].astype(float) @ LIGHT
    cold = (blue > red - 14) & (light < 178)
    values[cold, :3] = ramp(light)[cold].round().astype(np.uint8)

    return values


def basins():
    """The six basins by name, without the water painted on them and the thread that runs off them."""
    found = pieces(mirrored(read('rimstone', 543, keyed=True, colours=40)), gap=1, smallest=40)
    names = ['wide', 'tall', 'high', 'middle', 'low', 'small']

    return {name: unwatered(piece) for name, piece in zip(names, found)}


def unwatered(piece):
    values = np.asarray(piece).copy()
    red, green, blue = (values[..., i].astype(int) for i in range(3))
    light = values[..., :3].astype(float) @ LIGHT
    thread = (np.arange(values.shape[1]) >= values.shape[1] - 12) & (blue >= red - 12) & (light > 176)
    values[thread] = 0
    water = (blue > red + 4) & (np.arange(values.shape[0])[:, None] < 8)
    values[water] = 0

    return lonely_off(mended(Image.fromarray(teal_shade(level(values)), 'RGBA')))


def mended(piece):
    """Where the thread ran over the lip its last columns are whole again."""
    values = np.asarray(piece).copy()
    for row in range(5, 14):
        solid = np.nonzero(values[row, :, 3])[0]
        for column in range(solid[0] + 1, solid[-1]) if len(solid) else []:
            if not values[row, column, 3]:
                values[row, column] = values[row, column - 1]

    return Image.fromarray(values, 'RGBA')


def lonely_off(piece):
    """Only the basin itself: splashes and specks left of its thread go."""
    values = np.asarray(piece).copy()
    labels, count = labelled(values[..., 3] > 0)
    sizes = [(labels == label).sum() for label in range(1, count + 1)]
    values[labels != 1 + int(np.argmax(sizes))] = 0

    return trimmed(Image.fromarray(values, 'RGBA'))


def level(values):
    """The brim is one level line: what stands over the front lip goes, and its dips fill up."""
    solid = values[..., 3] > 0
    lip = 5
    values[:lip] = 0
    for column in np.nonzero(solid[lip:].any(axis=0))[0]:
        first = lip + int(np.argmax(solid[lip:, column]))
        if first < lip + 6:
            values[lip:first, column] = values[first, column]

    return values


def body(canvas, piece, x, top):
    """A basin with its brim at `top`; under its foot its flutes run straight on down into the water."""
    values = np.asarray(piece)
    high = values.shape[0]
    for row in range(top, TALL + TOP):
        source = row - top
        line = values[min(source, high - 2)]
        shown = line[:, 3] > 0
        target = canvas[row - TOP, x - FROM:x - FROM + values.shape[1]]
        target[shown[:len(target)]] = line[:len(target)][shown[:len(target)]]


def wall(canvas):
    """The dark of the recess between and under the basins."""
    hollow(canvas, (4, 26, 262, 140), seed=3, texture=150, hang=0,
           profile=[(0, 0.46), (0.12, 0.5), (0.13, 0.8), (0.3, 0.78), (0.31, 0.66), (0.48, 0.64), (0.49, 0.5), (0.66, 0.46), (0.67, 0.36), (1, 0.28)])
    shown = canvas[..., 3] > 0
    canvas[shown, :3] = mix(canvas[shown, :3].astype(float), rgb('#24494d'), 0.45).round().astype(np.uint8)


def terraces():
    canvas = np.zeros((TALL, TO - FROM, 4), np.uint8)
    wall(canvas)
    cut = basins()
    for name, x, top in BASINS:
        piece = cut[name]
        if name in SHADOWED:
            shadow(canvas, piece, x + 4, top + 2)

        body(canvas, piece, x, top)

    small_pool(canvas)
    tops = np.where(canvas[..., 3].any(axis=0), 0, 999)
    pool(canvas, (0, tops, SUMP - TOP), TALL, 9)

    return folded(Image.fromarray(canvas, 'RGBA'), 40)


def small_pool(canvas):
    """The step's own basin is under no water of the game's: its pool is painted, far edge first."""
    for row, ink in ((146, '#d9f4e4'), (147, '#5fb3a8'), (148, '#6cc4b4'), (149, '#8fdccb'), (150, '#6cc4b4'), (151, '#f0fbe6')):
        for i in range(229 + (row - 146) // 2 * -1, 252):
            glint = (i * 7 + row * 3) % 11 < 3 and row in (148, 149)
            canvas[row - TOP, i - FROM] = (*(int(channel) for channel in rgb('#c8f0e0' if glint else ink)), 255)


def shadow(canvas, piece, x, top):
    # each basin throws its shade on the one it stands before
    shown = np.asarray(piece)[..., 3] > 0
    high, wide = shown.shape
    part = canvas[top - TOP:top - TOP + high, x - FROM:x - FROM + wide]
    mask = shown[:part.shape[0], :part.shape[1]] & (part[..., 3] > 0)
    part[mask, :3] = mix(part[mask, :3].astype(float), rgb('#2a5458'), 0.4).round().astype(np.uint8)


if __name__ == '__main__':
    save(terraces(), 'dress/zs-terraces.png')
