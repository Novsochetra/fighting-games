"""What Bokor's two rides and its fall scroll past and stand on, at world pixels (prompts.md, "The
two rides"): the cable car and the cliff it rises beside, its open left third the sea's air; the
hotel's goods lift, the shaft of rooms behind it and its two guide rails; and the brick shaft the
heroes fall down from the ballroom into the cellars.
"""
from pathlib import Path

import numpy as np
from PIL import Image

from bk_cut import array, despeckled, fold, keyed, no_pink, painting, picture, resized, sheet_pieces, trimmed
from bk_kits import damp_greens

SHAFT = (384, 684)
# the tall pictures at the play plane's own pixel size: a 768-wide painting at 0.3
TALL = 0.3
# the cliff keeps to the right two thirds: its left edge a ragged line about this far in
CLIFF_EDGE = 120
NEAR_RAIL = (22, 34, 40)


def carrier(name, width):
    biggest = max(sheet_pieces(name, join=9), key=lambda found: found[1].width * found[1].height)[1]
    piece = despeckled(trimmed(resized(biggest, width / biggest.width)), 6)

    return fold(no_pink(piece), 40)


def deck_row(image, share=0.75):
    alpha = np.asarray(image.getchannel('A')) > 0
    wide = [alpha[y].mean() >= share for y in range(image.height)]
    y = max(y for y in range(image.height) if wide[y])
    while y > 0 and wide[y - 1]:
        y -= 1

    return y


def plate(name):
    return painting(name).convert('RGBA').resize(SHAFT, Image.Resampling.LANCZOS)


def ragged_left(image, edge=CLIFF_EDGE, seed=18):
    rng = np.random.default_rng(seed)
    values = array(image)
    steps = np.cumsum(rng.integers(-3, 4, values.shape[0]))
    line = edge + np.clip(steps - steps.mean(), -30, 30)
    columns = np.arange(values.shape[1])[None, :]
    values[columns < line[:, None]] = 0

    return picture(values)


def at_scale(name, box=None):
    image = painting(name).convert('RGBA')
    image = image.crop(box) if box else image

    return image.resize((round(image.width * TALL), round(image.height * TALL)), Image.Resampling.LANCZOS)


def cliffs():
    low = at_scale('bk-shaft-cliff')
    high = at_scale('bk-shaft-cliff', (0, 0, 768, 820))

    return {name: fold(damp_greens(ragged_left(image, edge=16, seed=seed)), 48)
            for name, image, seed in (('shaft-cliff', low, 18), ('shaft-cliff-high', high, 29))}


def rock_wall():
    rock = painting('bk-tile-rock-fill').convert('RGBA').resize((128, 128), Image.Resampling.LANCZOS)
    out = Image.new('RGBA', (240, 256))
    for y in range(0, 256, 128):
        for x in range(0, 240, 128):
            out.paste(rock, (x, y))

    values = array(out)
    values[..., :3] *= 0.7

    return fold(picture(values), 32)


IRON = {'body': (43, 65, 70), 'lit': (95, 127, 127), 'shade': (28, 44, 48), 'rivet': (63, 91, 95)}


def iron_rail(width=8, height=64, dark=0.0):
    # nothing across the upright, so it can never read as a ladder
    values = np.zeros((height, width, 4))
    values[..., :3], values[..., 3] = IRON['body'], 255
    values[:, 0, :3], values[:, -1, :3] = IRON['lit'], IRON['shade']
    for y in range(4, height, 16):
        values[y, width // 2 - 1:width // 2 + 1, :3] = IRON['rivet']

    values[..., :3] *= 1 - dark

    return picture(values)


def rails():
    return iron_rail(), iron_rail(10, dark=0.3)


def fall_hole(width=104, height=64, seed=5):
    rng = np.random.default_rng(seed)
    shaft = array(drawn('fall-shaft').crop((140, 40, 140 + width, 40 + height)))
    shaft[..., :3] *= 0.45
    values = np.zeros((height, width, 4))
    columns = np.arange(width)
    lip = np.convolve(rng.integers(0, 4, width + 6), np.ones(4) / 4, 'same')[:width]
    for x in columns:
        inset = abs(x - width / 2) / (width / 2)
        top = int(lip[x] + inset ** 4 * 10)
        values[top:, x] = shaft[top:, x]

    timber = (58, 46, 38)
    for y0, x0, x1 in ((2, 4, 22), (6, 8, 18), (3, width - 24, width - 4), (8, width - 16, width - 8)):
        values[y0:y0 + 3, x0:x1, :3], values[y0:y0 + 3, x0:x1, 3] = timber, 255
        values[y0, x0:x1, :3] = (92, 74, 58)

    tile = (150, 158, 146)
    values[5:13, width - 30:width - 22, :3], values[5:13, width - 30:width - 22, 3] = tile, 255

    return picture(np.clip(values, 0, 255))


def drawn(name):
    return Image.open(Path(__file__).resolve().parents[1] / f'art/{name}.png').convert('RGBA')


def with_cable(car, height=10, colour=(32, 55, 63), width=1536, right=True):
    # twice as wide as the screen, so wherever the car waits its cable runs off both edges; at the
    # head station (`right` False) it ends at the car's far wheel
    out = Image.new('RGBA', (width, car.height))
    left = (width - car.width) // 2
    end = width if right else left + car.width - 6
    for x in range(end):
        out.putpixel((x, height), (*colour, 255))

    out.alpha_composite(car, (left, 0))

    return out


def cloud(height=300, edge=70):
    values = np.zeros((height, 384, 4))
    values[..., :3] = (230, 238, 236)
    xs = np.arange(384)
    lobes = 18 * np.abs(np.sin(xs * 0.031 + 0.4)) + 8 * np.sin(xs * 0.083 + 1.1)
    rows = np.arange(height)[:, None]
    top = np.clip((rows - lobes[None, :]) / edge, 0, 1)
    foot = np.clip((height - rows - lobes[None, ::-1]) / edge, 0, 1)
    values[..., 3] = 235 * np.minimum(top, foot)

    return picture(values)


def bat_swarm():
    # darkened to silhouettes, so they read on the lit brick and the attic's window
    found = [piece for _, piece in sheet_pieces('bk-life-bats', join=3)][9:17]
    rng = np.random.default_rng(11)
    out = Image.new('RGBA', (170, 120))
    for i in range(9):
        piece = found[i % len(found)]
        bat = trimmed(resized(piece, (11 + i % 4 * 2) / piece.height))
        pixels = np.array(bat).astype(np.float32)
        pixels[..., :3] *= 0.42
        bat = Image.fromarray(pixels.astype(np.uint8))
        out.alpha_composite(bat, (int(rng.integers(0, 150)), int(rng.integers(0, 104))))

    return fold(out, 24)


def strips():
    rail, near_rail = rails()
    car = carrier('bk-cablecar-b', 104)
    cable_car = with_cable(car)
    goods_lift = carrier('bk-goods-lift-b', 106)
    print('cable-car deck row', deck_row(cable_car), 'goods-lift deck row', deck_row(goods_lift))

    return {
        'cable-car': cable_car,
        'cable-car-arrived': with_cable(car, right=False),
        'goods-lift': goods_lift,
        **cliffs(),
        **{name: drawn(name) for name in ('shaft-cliff-tall', 'shaft-hotel-long', 'fall-debris')},
        # the cloud's fog band is the designer's (art/r2/ride-fog-band.png, bk_r2_fog.py)
        'ride-bats': bat_swarm(),
        'lift-rail': rail,
        'lift-rail-near': near_rail,
        'fall-shaft': drawn('fall-shaft'),
        'fall-hole': fall_hole(),
    }
