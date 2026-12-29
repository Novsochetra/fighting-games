"""What lies beyond the Sangker bridge: the far shore with its palms and a hamlet of stilt houses at the
water, an islet with a rain tree, bars of sand with egrets, a row of old stakes. All of it hazy, small
and low, and standing on its own broken image in the river."""
import numpy as np
from PIL import Image

from pb_art import BACKDROPS, save
from pb_dress_day_tools import calm, specks
from pb_fit import shrunk
from pb_layers_day_hill import BLUE, low_woods
from pb_layers_day_kit import aired, blank, folded, laid_on, mirrored, ramp, tapered
from pb_layers_day_river import dark, fronts
from pb_layers_day_shore import hamlets, hedge, palms
from pb_layers_day_stands import bar, clean, sandy, stand
from pb_layers_day_water import Afloat
from pb_zone_bridge_sky import WATER as DEPTHS

WATER = ramp(DEPTHS)
HAZE = '#d3d3ac'
SHORE = 117


def air(piece, share=0.16, colours=20):
    return aired(piece, HAZE, share, colours)


def house(width):
    whole = Image.open(BACKDROPS / 'dress/stilt-house.png').convert('RGBA')

    return shrunk(folded(calm(whole), 12), width=width)


def rooted(palm):
    """The palm with its trunk whole down to its foot, where the pale sky had eaten into it."""
    values = np.asarray(palm).copy()
    foot = int(np.flatnonzero((values[..., 3] > 0).any(axis=1))[-1])
    columns = np.flatnonzero(values[foot, :, 3] > 0)
    for x in (int(columns[0]), int(columns[0]) + 1):
        solid = np.flatnonzero(values[: foot + 1, min(x, values.shape[1] - 1), 3] > 0)
        gaps = [row for row in range(foot, max(0, foot - 22), -1) if row not in solid]
        for row in gaps if x == columns[0] else ():
            values[row, x] = values[foot, x]

    return Image.fromarray(values)


def crowned(trees, seed):
    """Their tops grown out of the straight edge the painting was cut at."""
    values, chance = np.asarray(trees).copy(), np.random.default_rng(seed)
    solid = values[..., 3] > 0
    top = np.where(solid.any(axis=0), np.argmax(solid, axis=0), 99)
    cut, x, down = int(np.bincount(top[top < 99]).argmax()), 0, 3
    while x < len(top):
        run = int(chance.integers(2, 6))
        down = int(np.clip(down + chance.integers(-2, 3), 0, 5))
        for column in range(x, min(len(top), x + run)):
            if abs(top[column] - cut) <= 1:
                values[: top[column] + down, column] = 0
        x += run

    return Image.fromarray(values)


def grove():
    """The seven palms of the mock screen on their hedge."""
    out = blank(150, 80)
    for i, x, foot in ((0, 4, 66), (1, 17, 64), (2, 30, 66), (3, 47, 66), (4, 58, 62), (5, 68, 66)):
        laid_on(out, rooted(clean(palms()[i])), x, foot)
    laid_on(out, tapered(sandy(hedge()), 0, 26, 5), 0, 80)

    return out


def hamlet():
    """Four small houses on stilts at the water, trees of the painted plain behind them."""
    out = blank(150, 40)
    for trees, x in zip(hamlets(), (22, 82)):
        laid_on(out, crowned(trees, x), x, 34)
    laid_on(out, tapered(sandy(hedge()).crop((0, 12, 100, 23)).resize((130, 11), Image.NEAREST), 30, 34, 4), 8, 40)
    for width, x, foot in ((20, 26, 39), (15, 52, 37), (22, 72, 40), (14, 101, 37)):
        laid_on(out, house(width), x, foot)

    return out


def far():
    river = Afloat(500, WATER, seed=11, line='#f6ecc4')
    woods = specks(aired(low_woods(9, 230), BLUE, 0.42, 12), 12)
    for x in (118, 300):
        river.add(woods, x, SHORE - 3, 0.35, foamy=False, deep=9)
    river.add(air(hamlet(), 0.3), 150, SHORE + 1, 0.3, deep=30)
    river.add(air(grove(), 0.2), 0, SHORE + 2, 0.3, deep=56)

    return river.painted(36)


# egrets far off, a letter a pixel: standing, looking about, bent to the water
EGRETS = (
    ('..WWy', '..W..', '..W..', '.WWW.', 'WWWs.', 'WWs..', '.s...', '.k...', '.k...'),
    ('.yWW.', '...W.', '..W..', '.WWW.', '.WWWs', '..WWs', '...s.', '...k.', '..k..'),
    ('.....', '.....', '.....', '.WW..', 'WWWWW', 'WWs.W', '.s..W', '.k.y.', '.k...'),
)
INKS = {'W': (252, 248, 226, 255), 's': (190, 196, 172, 255), 'y': (222, 158, 74, 255), 'k': (92, 88, 66, 255)}


def egret(pose, flip=False):
    bird = Image.new('RGBA', (5, 9))
    for y, line in enumerate(EGRETS[pose]):
        for x, ink in enumerate(line):
            if ink in INKS:
                bird.putpixel((x, y), INKS[ink])

    return mirrored(bird) if flip else bird


GRASS = ((178, 164, 82), (142, 138, 58), (108, 116, 54), (84, 98, 56))


def grassy(width, seed):
    """A bar of sand, a dome a few rows high, with grass standing in tufts on its back and none at its ends."""
    chance = np.random.default_rng(seed)
    sand = np.asarray(bar(width, seed)).copy()
    values = sand[..., :3].astype(int)
    sand[(values[..., 0] < values[..., 1] + 10) | (values.sum(axis=-1) < 300)] = 0

    out = np.zeros((sand.shape[0] + 5, width, 4), np.uint8)
    out[5:] = sand

    grows = np.convolve(chance.uniform(0, 1, width + 6), np.ones(7) / 7, 'valid')
    for x in range(width):
        solid = np.flatnonzero(out[:, x, 3] > 0)
        middle = 1 - abs(x - width / 2) / (width / 2)
        tall = round((grows[x] - 0.34) * 13 * min(1, middle * 2.2) + chance.uniform(-0.6, 0.6))
        if not len(solid):
            continue

        foot = solid[0] + 1
        out[foot + np.flatnonzero(out[foot:, x, 3] == 0), x] = out[solid[0], x]
        if middle < 0.2:
            continue

        for step in range(min(max(0, tall), foot)):
            tone = min(3, tall - 1 - step + (x % 3 == 0))
            out[foot - step, x] = (*GRASS[max(0, tone)], 255)

    return Image.fromarray(out)


def perched(land, birds):
    """Birds on a bar of sand: (pose, x, how far their feet lie under its top, turned round)."""
    tall = 12
    out = blank(land.width, land.height + tall)
    laid_on(out, land, 0, out.height)
    for pose, x, down, flip in birds:
        laid_on(out, egret(pose, flip), x, tall + down)

    return out


def stakes(long, seed):
    """What is left of an older bridge: grey stakes in a row, no two as tall."""
    chance = np.random.default_rng(seed)
    out = np.zeros((26, long, 4), np.uint8)
    x = 2
    while x < long - 3:
        tall = int(chance.integers(9, 25))
        out[26 - tall:, x] = (150, 128, 88, 255)
        out[26 - tall:, x + 1] = (92, 82, 62, 255)
        out[26 - tall, x + 1] = 0
        x += int(chance.integers(8, 17))

    return Image.fromarray(out, 'RGBA')


def mid():
    river = Afloat(820, WATER, seed=12, line='#f4edc6')
    river.add(air(perched(grassy(94, 3), [(0, 34, 8, False), (2, 44, 9, False), (1, 68, 9, False)]), 0.08), 60, 147, 0.4)
    river.add(air(stand('rain', 190), 0.22, 28), 252, 143, 0.35)
    river.add(air(grassy(98, 6), 0.14), 236, 146, 0.4)
    river.add(air(stakes(62, 4), 0.08), 352, 157, 0.4)
    river.add(air(perched(grassy(96, 7), [(1, 22, 12, False), (0, 46, 10, False), (2, 57, 8, True)]), 0.08), 436, 150, 0.4)
    river.add(air(stakes(40, 8), 0.08), 690, 154, 0.4)

    return river.painted(40)


def front():
    """Dark growth in the lower corners, the river's edge nearest to us, never two the same on a screen."""
    out = blank(2199)
    cattail, silver, lotus = fronts()
    for piece, x, sunk in [
        (cattail, 6, 22), (silver, 34, 28), (mirrored(silver), 520, 30), (lotus, 884, 30), (cattail, 1210, 26),
        (mirrored(lotus), 1520, 34), (mirrored(cattail), 1960, 20), (silver, 1996, 22), (cattail, 2120, 18),
    ]:
        laid_on(out, dark(piece), x, 216 + sunk)

    return folded(out, 24)


if __name__ == '__main__':
    for name, picture in (('far', far), ('mid', mid), ('front', front)):
        save(picture(), f'br-{name}.png')
