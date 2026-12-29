"""The Riverbank behind the road. A layer's column is on the screen at
`column - (camera + 300) * parallax`, the camera counted from the zone's left wall."""
from pb_layers_day_kit import (
    Image, aired, art, blank, cut, folded, laid_on, mirrored, np, ramp, rgb, toward,
)
from pb_layers_day_hillside import sugar_palm
from pb_layers_day_shore import hamlets, palms, plain, squashed, woods
from pb_layers_day_stands import AIR, bar, clean, moored, stand
from pb_layers_day_water import HORIZON, RIVER, Afloat, shown_columns

WATER = ramp(RIVER)


def shore_line(width, points):
    """How deep the field is at each column, smooth between the given ones, with a small wander."""
    columns, depths = zip(*points)
    line = np.interp(np.arange(width), columns, depths)
    smooth = np.convolve(np.pad(line, 12, mode='edge'), np.ones(25) / 25, mode='valid')

    return np.maximum(0, np.round(smooth + 0.8 * np.sin(np.arange(width) * 0.11) * (smooth > 4))).astype(int)


def land(columns, points, share):
    """A stretch of the far bank: paddies down to the water, hazier than what is near."""
    left, right = columns
    field = plain()[:, left:right]

    return aired(squashed(field, shore_line(right - left, points)), AIR, share, 24)


def far():
    out = Afloat(497, WATER, seed=1, line='#e9edcf')
    bank = land((70, 370), [(0, 27), (150, 24), (200, 17), (240, 8), (285, 2), (299, 0)], 0.2)
    scene = blank(497, 80)
    groves = aired(woods(), AIR, 0.3, 16)
    for piece, x in ((mirrored(groves), -176), (groves, 8)):
        laid_on(scene, piece, x, 45)

    stands = [aired(clean(palm), AIR, 0.22, 12) for palm in palms()]
    for i, x, foot in ((2, 20, 58), (0, 40, 54), (5, 196, 52), (3, 238, 49), (1, 252, 47)):
        laid_on(scene, stands[i], x, foot)

    scene.alpha_composite(bank, (0, 44))
    for i, x, foot in ((2, 104, 60), (4, 122, 57)):
        laid_on(scene, stands[i], x, foot)

    for hamlet, x, foot in zip(hamlets(), (52, 158), (53, 51)):
        laid_on(scene, aired(hamlet, AIR, 0.22, 16), x, foot)

    return folded(sunk(scene, out), 32)


def sunk(scene, river, top=HORIZON - 44):
    """The bank laid at its height with a dark broken edge of its own image in the water below it."""
    values = np.asarray(scene)
    canvas = river.canvas
    canvas.alpha_composite(scene, (0, top))
    out = np.asarray(canvas).copy()
    chance = np.random.default_rng(4)
    painted = values[..., 3].any(axis=0)
    foot = values.shape[0] - np.argmax(values[::-1, :, 3] > 0, axis=0)
    deep = np.where(painted, np.minimum(foot - 40, 13), 0)

    for step in range(14):
        shown = shown_columns(chance, out.shape[1], step / 14)
        for x in np.flatnonzero(shown & (step < deep)):
            row = top + foot[x] + step
            out[row, x] = (*(WATER(row) * (0.76 + 0.2 * step / deep[x])).astype(int), 255)

    return Image.fromarray(out, 'RGBA')


def mid():
    river = Afloat(737, WATER, seed=2)
    air = lambda piece, share=0.14: aired(piece, AIR, share, 20)

    river.add(air(stand('palms', 300)), 6, 148, 0.4)
    river.add(air(bar(120)), -14, 152, 0.5)
    river.add(air(stand('bamboo', 210), 0.2), 74, 140, 0.4)
    river.add(air(bar(84, 5), 0.2), 62, 143, 0.5)

    river.add(air(stand('rain', 210), 0.2), 446, 140, 0.4)
    river.add(air(stand('stack', 160), 0.2), 510, 142, 0.4)
    river.add(air(bar(128, 7), 0.16), 424, 145, 0.5)
    river.add(air(bar(70, 9), 0.18), 640, 141, 0.5)
    for boat, x, line in ((1, 256, 142), (0, 334, 152), (1, 590, 139)):
        river.add(air(moored(boat), 0.12), x, line, 0.5)

    return river.painted(36)


def near():
    """1160 columns: the bamboo at the gate, two sugar palms on a bar, a bamboo grove by the camp."""
    river = Afloat(1160, WATER, seed=3)
    light = lambda piece: aired(piece, AIR, 0.06, 32)

    river.add(light(stand('bamboo', 300)), -26, 172, 0.4)
    river.add(bar(120, 4, 9), -48, 177, 0.5)

    river.add(light(sugar_palm(0, 620)), 486, 176, 0.4)
    river.add(light(mirrored(sugar_palm(1, 480))), 546, 178, 0.4)
    river.add(bar(170, 6, 9), 466, 181, 0.5)

    river.add(light(stand('bamboo', 300)), 790, 170, 0.4)
    river.add(light(sugar_palm(4, 480)), 866, 172, 0.4)
    river.add(bar(150, 8, 9), 760, 176, 0.5)

    return river.painted(40)


# the foreground's things on the painting's own 235 columns
FRONTS = {'cattail': (0, 30, 42, 101), 'silver': (36, 45, 74, 101), 'lotus': (146, 40, 204, 101)}


def dark(piece, share=0.34):
    """The front stands in its own shade: dark, soft, a little of the light left on its edges."""
    return folded(toward(piece, rgb('#22403c'), share), 14)


def fronts():
    return [cut(art('river-front', None, colours=32), box, gap=0) for box in FRONTS.values()]


def front():
    out = blank(2147)
    cattail, silver, lotus = fronts()
    for piece, x, sunk_by in [
        (cattail, -6, 18), (silver, 22, 22), (silver, 520, 26), (lotus, 806, 26), (cattail, 842, 30),
        (mirrored(silver), 1230, 24), (cattail, 1258, 20), (lotus, 1660, 28), (mirrored(cattail), 1960, 22), (silver, 1990, 26),
    ]:
        laid_on(out, dark(piece), x, 216 + sunk_by)

    return folded(out, 24)
