"""What lies behind the Dry Baray's road, changed screen by screen: the wall with its five towers slides from the right
to the left over the walk and the blue cliffs of the north come in behind the village; the red tower shows through
the bridge; behind the ford is the last wide water of the lake.

A picture's column is on the screen at `column - (camera - (zone.left - 300)) * parallax`; the camera goes 1410 along.
"""
import numpy as np
from PIL import Image

from bc_layers_baray import CAST, GREY, HAZE, PALM, WARM, herd
from bc_layers_cuts import houses, mound, parts, rick, temple
from bc_layers_kit import aired, blank, few, mirror, mirrored, relit, rgb, shade, shoreline, stand, strokes
from bc_layers_woods import woods

WALK = 1410
CLIFF = ('#8fb4c4', '#a5c2ca', '#bcd0ce', '#d3dbce')
LAKE = ('#4f9a98', '#86c0b2', '#b8dcc6', '#eef4d8')
BUSH = ('#3f5a44', '#647a48', '#93a05a', '#c4bf74')


def wide(parallax):
    return 384 + round(WALK * parallax)


def cliffs(width, left, right, foot):
    """The edge of the high land in the north, as this whole plain sees it: flat-topped, stepped, very pale."""
    out = np.zeros((216, width, 4), np.uint8)
    chance = np.random.default_rng(12)
    columns = np.arange(width)
    ends = np.clip(np.minimum((columns - left) / 46, (right - columns) / 60), 0, 1)
    steps = np.repeat(chance.integers(0, 5, width // 23 + 2), 23)[:width]
    tops = np.round((13 + steps + 2 * np.sin(columns * 0.03)) * np.round(ends * 5) / 5).astype(int)
    grain = strokes((216, width), 5, 2, 9)
    for x in range(max(0, left), min(width, right)):
        top = foot - tops[x]
        for y in range(top, foot + 1):
            down = (y - top) / max(1, tops[x])
            # a bright brow, the sheer face in shade, the wooded slope under it
            tone = 3 if y == top else 1 if down < 0.42 else 2 if grain[y, x] > 0.45 else 1
            tone -= down < 0.42 and grain[y // 2, (x // 5) * 5 % width] > 0.62
            out[y, x] = (*rgb(CLIFF[tone]).astype(int), 255)

    return Image.fromarray(out)


def far():
    width = wide(0.16)
    out = cliffs(width, 392, width + 60, 97)
    out.alpha_composite(woods(width, [(-6, 178, 97, 12, 11), (356, width + 10, 97, 8, 10)],
                              ('#a3bab6', '#b8c8bc', '#d0d6c1'), 9))
    stand(out, relit(temple(188), GREY, 11), 176, 98)

    return few(out, 28)


def palm_line():
    """Herds of palms and belts of trees with gaps between; the old red tower stands where the bridge leaves a gap."""
    width = wide(0.28)
    belt = [(-6, 120, 103, 11, 10), (296, 372, 103, 9, 10), (446, 640, 103, 17, 14), (690, width + 10, 103, 10, 11)]
    out = woods(width, belt, ('#7fa39a', '#97b3a0', '#b9c6a4'), 14)
    herd(out, [(262, 360, 1), (280, 450, 0), (306, 330, 0), (470, 330, 0), (492, 450, 1), (520, 360, 0), (560, 330, 0),
               (706, 450, 1), (728, 330, 0), (752, 420, 0)], PALM, 104)
    stand(out, aired(mound(420), HAZE, 0.3, 14), 330, 107)

    return few(out, 30)


def water(out, box, seed):
    """Still water lying across the plain, in level strokes that shrink towards its ends."""
    left, right, top, foot = box
    pixels = np.asarray(out).copy()
    grain = strokes((216, pixels.shape[1]), seed, 4, 22)
    middle, half = (left + right) / 2, (right - left) / 2
    chance = np.random.default_rng(seed)
    for y in range(top, foot + 1):
        away = abs((y - top) / (foot - top) - 0.45) / 0.55
        reach = half * np.sqrt(max(0, 1 - away ** 2.4)) + chance.integers(-9, 10)
        for x in range(max(0, int(middle - reach)), min(pixels.shape[1], int(middle + reach))):
            share = grain[y, x]
            tone = 3 if share > 0.93 else 2 if share > 0.72 else 1 if share > 0.2 else 0
            edge = x < middle - reach + 2 or x > middle + reach - 3
            pixels[y, x] = (*(rgb('#a98a68') if edge else rgb(LAKE[tone])).astype(int), 255)

    return Image.fromarray(pixels)


def middle():
    """Ricks at the bank, the ribs of a boat on the open bed, a fisher's shelter, stilt houses far over the water."""
    width = wide(0.42)
    out = blank(width)
    out = water(out, (600, 1010, 116, 127), 8)
    for x, row, long in [(236, 114, 60), (322, 118, 60), (520, 117, 40), (590, 115, 40), (806, 116, 60)]:
        out = shade(out, x, row, (long, 3), CAST)

    boat, cluster = parts('baray-mid', 210)[:2]
    tall = parts('cause-mid', 400)[2]
    for piece, x, foot in [(rick(230), 232, 114), (mirrored(rick(190)), 262, 115), (boat, 320, 119),
                           (parts('bed-near', 210)[1], 500, 118), (tall, 572, 116), (mirrored(cluster), 790, 116)]:
        stand(out, aired(piece, WARM, 0.32, 16), x, foot)

    for piece, x in zip(houses(280)[:3], (664, 708, 752)):
        house = aired(piece, WARM, 0.36, 14)
        stand(out, house, x, 117)
        out = mirror(out, house, x, 118, {'deep': 9, 'water': LAKE[1], 'seed': x, 'share': 0.5})
        out = shoreline(out, x + 2, x + house.width - 2, 118, LAKE[3], x)

    return few(out, 32)


def bamboo(width, tall, seed):
    """A clump of bamboo: many thin stems that lean out from one foot, feathered with leaves."""
    out = np.zeros((tall, width, 4), np.uint8)
    chance = np.random.default_rng(seed)
    inks = [(*rgb(tone).astype(int), 255) for tone in BUSH]
    for i in range(26):
        lean = chance.uniform(-1, 1)
        high = tall * chance.uniform(0.62, 1) * (1 - 0.18 * abs(lean))
        reach = width * 0.44 * lean
        for step in range(int(high)):
            share = step / high
            x = int(width / 2 + lean * width * 0.1 + reach * share ** 2.2)
            y = int(tall - 1 - step + 7 * abs(lean) * share ** 3)
            if 0 <= x < width and 0 <= y < tall:
                out[y, x] = inks[1 if i % 3 else 2] if step % 9 else inks[3]

            if share > 0.3 and chance.random() < 0.6 * share + 0.12:
                leaf(out, (x, y), chance, inks)

    return Image.fromarray(out)


def leaf(out, spot, chance, inks):
    x, y = spot
    side = int(chance.choice([-1, 1]))
    ink = inks[int(chance.choice([0, 0, 1, 1, 2, 3], p=[0.2, 0.2, 0.2, 0.15, 0.15, 0.1]))]
    for i in range(int(chance.integers(3, 7))):
        at_x, at_y = x + side * i, y + i // 2
        if 0 <= at_x < out.shape[1] and 0 <= at_y < out.shape[0]:
            out[at_y, at_x] = ink


def near():
    """A dugout, a nest in a dead tree, bamboo behind the barn, the village's last house, and
    dead lotus in the lake's last wide water."""
    width = wide(0.66)
    out = water(blank(width), (930, 1420, 139, 155), 21)
    out = shade(out, 530, 149, (44, 5), CAST)

    nest, shelter, stalks, dugout = parts('bed-near')[:4]
    tall, house = houses(480)[5], parts('village-near', 270)[0]
    for piece, x, foot, share in [(dugout, 262, 152, 0.08), (nest, 512, 150, 0.08), (bamboo(84, 100, 4), 584, 150, 0.3),
                                  (bamboo(56, 66, 9), 560, 151, 0.3), (house, 846, 136, 0.26), (tall, 1068, 150, 0.12), (shelter, 1140, 150, 0.1), (stalks, 1202, 154, 0.05)]:
        painted = aired(piece, WARM, share, 20)
        stand(out, painted, x, foot)
        if x > 940 and piece is not tall:
            out = mirror(out, painted, x, foot + 1, {'deep': 8, 'water': LAKE[1], 'seed': x, 'share': 0.4})

    return few(out, 32)


LAYERS = {'far': far, 'palms': palm_line, 'mid': middle, 'near': near}
