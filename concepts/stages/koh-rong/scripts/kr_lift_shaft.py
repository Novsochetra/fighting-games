"""The lamp lift's shaft, rebuilt on Bokor's goods lift (round-7 review, rows 2-6): a masonry wall
broken in two or three places a screen, darker natural rock behind it on a slower layer, rock
pilasters for its sides, and six to eight painted things a screen (lit niches, roots, drips, a
bracket and chain, a plank ledge with shells and roosting bats, a carved stele, a ring stone,
hanging moss, a candle shrine), every one from the stage's own paintings at the game's pixel.
"""
import numpy as np
from PIL import Image

import kr_shaft
from kr_cut import array, fold, keyed, leaned, painting, picture, resized, sheet_pieces, trimmed
from kr_props import finished

WIDTH, HEIGHT = 384, 832
DEEP = (10, 18, 24)
# (left, top, width, height) of each break where the courses have fallen; none crosses a rail
BREAKS = [(70, 30, 48, 40), (250, 120, 60, 54), (88, 212, 50, 40), (248, 300, 54, 42), (170, 338, 44, 32), (64, 384, 56, 46)]
# (piece, left, top): what hangs on or stands in the wall, never two alike in one screen
THINGS = [
    ('niche-lit', 252, 34), ('roots', 82, 24), ('bracket', 120, 92), ('dark-niche', 72, 148),
    ('drips', 264, 172), ('shelf', 176, 150), ('stele', 292, 214), ('moss', 92, 248),
    ('shrine', 176, 258), ('chain', 128, 282), ('niche-lit', 76, 330), ('ring', 298, 372),
    ('long-drip', 130, 378), ('roots', 262, 342), ('dark-niche', 204, 404), ('bracket', 270, 452),
    ('drips', 74, 430),
]


def piece(sheet, index, size, axis='width', box=None):
    image = trimmed(sheet_pieces(sheet)[index][1])
    if box:
        image = trimmed(image.crop(box))
    scale = size / (image.width if axis == 'width' else image.height)

    return trimmed(resized(image, scale))


def shaded(image, gain, lean=0.18):
    values = array(leaned(image, DEEP, lean))
    values[..., :3] *= gain

    return picture(values)


def things():
    dressing = 'kr-shaft-dressing'
    plain = {
        'roots': piece(dressing, 4, 46, 'height'),
        'bracket': piece(dressing, 7, 44, 'height'),
        'dark-niche': piece(dressing, 0, 26),
        'drips': piece(dressing, 1, 24),
        'long-drip': piece(dressing, 2, 34, 'height'),
        'shelf': piece(dressing, 8, 40, box=(0, 0, 262, 266)),
        'ring': piece(dressing, 8, 26, box=(272, 0, 480, 266)),
        'chain': piece(dressing, 11, 66, 'height'),
        'stele': piece('kr-tile-hill-dress-b', 2, 24),
        'moss': piece('kr-tile-hill-dress-a', 6, 32),
    }
    out = {name: shaded(finished(image, 'hill', 0.1, 24), 0.92, 0.12) for name, image in plain.items()}
    out['niche-lit'] = finished(piece(dressing, 3, 28), 'hill', 0.04, 32)
    out['shrine'] = finished(piece('kr-tile-hill-dress-b', 3, 28), 'hill', 0.04, 32)
    out['bat-a'] = shaded(finished(piece(dressing, 5, 15, 'height'), 'hill', 0.05, 16), 1.1, 0.05)
    out['bat-b'] = shaded(finished(piece(dressing, 6, 13, 'height'), 'hill', 0.05, 16), 1.1, 0.05)

    return out


def broken(values, rng, box):
    # courses fallen out of the wall: a ragged hole whose sides step course by course, its top in
    # shadow, its sill catching the lantern light, a few loose stones on the sill
    left, top, width, height = box
    hole = np.zeros(values.shape[:2], bool)
    centre_x, centre_y = left + width / 2, top + height / 2
    band_left, band_right = 0, 0
    for y in range(top, top + height):
        if (y - top) % 8 == 0:
            band_left, band_right = rng.integers(-6, 7, 2)
        bulge = np.sqrt(max(0.0, 1 - ((y - centre_y) / (height / 2)) ** 2)) ** 0.6
        half = width / 2 * bulge
        x0 = int(centre_x - half + band_left + rng.integers(-1, 2))
        x1 = int(centre_x + half + band_right + rng.integers(-1, 2))
        if x1 - x0 > 3:
            hole[y, x0:x1] = True
    values[hole, 3] = 0
    above = np.pad(hole, 1)[2:, 1:-1] & ~hole
    values[above, :3] *= 0.35
    values[np.roll(above, -1, axis=0) & ~hole, :3] *= 0.6
    sides = (np.pad(hole, 1)[1:-1, 2:] | np.pad(hole, 1)[1:-1, :-2]) & ~hole
    values[sides, :3] *= 0.55
    edge = hole & ~np.pad(hole, 1)[2:, 1:-1]
    sill = np.roll(edge, 1, axis=0) & ~hole
    values[sill, :3] = values[sill, :3] * 0.5 + np.array((128, 140, 136)) * 0.5
    ys, xs = np.nonzero(edge)
    for x, y in list(zip(xs, ys))[::6]:
        values[y - 1:y + 1, x:x + 3, :3] = (74, 86, 92)
        values[y - 1, x:x + 3, :3] = (104, 116, 118)
        values[y - 1:y + 1, x:x + 3, 3] = 255


def weathered(values, seed=31):
    # the wall is not one flat plane: wet dark runs, lighter dry patches, moss where water seeps
    rng = np.random.default_rng(seed)
    coarse = rng.random((HEIGHT // 32 + 2, WIDTH // 32 + 2))
    big = np.asarray(Image.fromarray((coarse * 255).astype(np.uint8)).resize((WIDTH + 64, HEIGHT + 64), Image.Resampling.BICUBIC)).astype(float)[:HEIGHT, :WIDTH] / 255
    values[..., :3] *= (0.74 + 0.36 * big)[..., None]


def wet_streak(values, rng, left, top, length=30):
    # a wet run down the stones under a drip, darker, with a glint or two
    for y in range(top, min(HEIGHT, top + length)):
        width = 3 if y < top + length * 0.7 else 2
        values[y, left:left + width, :3] *= 0.7
        if rng.random() < 0.06:
            values[y, left + 1, :3] = (150, 190, 196)


def placed(values, image, left, top):
    canvas = Image.fromarray(np.clip(values, 0, 255).astype(np.uint8), 'RGBA')
    canvas.alpha_composite(image, (left, top))

    return array(canvas)


def shaft_wall():
    rng = np.random.default_rng(23)
    values = kr_shaft.wall(seed=29)
    values[..., 3] = 255
    weathered(values)
    for box in BREAKS:
        broken(values, rng, box)
    pictures = things()
    for name, left, top in THINGS:
        values = placed(values, pictures[name], left, top)
        if name in ('drips', 'long-drip'):
            wet_streak(values, rng, left + pictures[name].width // 2 - 1, top + pictures[name].height, 34)
    values = shelf_life(values, pictures)
    kr_shaft.rails(values)
    rng_vines = np.random.default_rng(9)
    kr_shaft.vine(values, rng_vines, [232, 470, 18, 3])

    return fold(picture(values), 64), flames(pictures)


SHELL = ((226, 214, 190), (172, 150, 128), (92, 78, 70))


def shelf_life(values, pictures):
    # on the plank ledge three shells a keeper left, under it two bats asleep upside down
    left, shelf_top = next((x, y) for name, x, y in THINGS if name == 'shelf')
    top = shelf_top + 5
    for x, size in ((left + 6, 3), (left + 15, 2), (left + 27, 3)):
        values[top - size:top, x:x + size + 1, :3] = SHELL[1]
        values[top - size, x:x + size, :3] = SHELL[0]
        values[top - 1, x + size, :3] = SHELL[2]
        values[top - size:top, x:x + size + 1, 3] = 255
    values = placed(values, pictures['bat-a'], left + 13, shelf_top + 10)
    values = placed(values, pictures['bat-b'], left + 31, shelf_top + 10)

    return values


def flames(pictures):
    # where the lit niches' and the shrine's flames burn, for the layer's `lights`
    out = []
    for name, left, top in THINGS:
        if name in ('niche-lit', 'shrine'):
            image = pictures[name]
            out.append([left + image.width // 2, top + int(image.height * 0.55)])

    return out


def back_rock():
    # natural rock behind the masonry, colder and darker, seen only through its breaks
    rock = painting('kr-shaft-grotto-b').convert('RGBA')
    strips = [rock.crop((0, 180, 330, 900)), rock.crop((430, 120, 768, 840))]
    out = Image.new('RGBA', (WIDTH, HEIGHT))
    y = 0
    for i in range(6):
        strip = resized(strips[i % 2], 0.6)
        out.alpha_composite(strip.crop((0, 0, min(strip.width, WIDTH), strip.height)), (0, y))
        out.alpha_composite(strip.crop((0, 0, WIDTH - min(strip.width, WIDTH), strip.height)), (strip.width, y))
        y += strip.height - 20
        if y >= HEIGHT:
            break
    values = array(leaned(out, DEEP, 0.4))
    values[..., :3] *= 0.62
    values[..., 3] = 255

    return fold(picture(values), 32)


def pilaster(side):
    # a column of the shaft's own boulders in deeper shade, its inner edge ragged and catching the
    # lantern, a soft shadow thrown on the wall beside it
    rock = painting('kr-shaft-rock').convert('RGBA')
    box = (176, 0, 290, 1368) if side == 'left' else (330, 0, 444, 1368)
    column = resized(rock.crop(box), 0.5).crop((0, 0, 56, 560))
    values = array(column)
    pale = values[..., :3].mean(axis=2) > 120
    values[pale, :3] *= 0.6
    values = array(leaned(picture(values), DEEP, 0.3))
    values[..., :3] *= 0.62
    rng = np.random.default_rng(3 if side == 'left' else 4)
    reach = np.convolve(rng.integers(40, 52, 560), np.ones(9) / 9, mode='same').astype(int)
    for y in range(560):
        inner = range(reach[y], 56) if side == 'left' else range(0, 56 - reach[y])
        for x in inner:
            values[y, x, 3] = 0
        rim = reach[y] - 1 if side == 'left' else 56 - reach[y]
        values[y, rim, :3] = values[y, rim, :3] * 0.4 + np.array((130, 150, 146)) * 0.6
    foot = np.convolve(rng.integers(0, 16, 56), np.ones(5) / 5, mode='same').astype(int)
    for x in range(56):
        values[560 - foot[x]:, x, 3] = 0

    return fold(picture(values), 32)


def bats():
    # a flight of five night bats crossing the shaft, each its own wingbeat and size
    wings = sheet_pieces('kr-life-wings')
    out = Image.new('RGBA', (120, 60))
    for index, width, left, top in ((4, 16, 6, 30), (5, 13, 34, 12), (6, 18, 58, 34), (7, 14, 88, 8), (5, 11, 100, 40)):
        bat = trimmed(resized(trimmed(wings[index][1]), width / trimmed(wings[index][1]).width))
        out.alpha_composite(shaded(bat, 0.55, 0.3), (left, top))

    return fold(out, 16)


def lift_shaft():
    wall, lit = shaft_wall()
    print('shaft-rock lights', lit)

    return {
        'shaft-rock': wall,
        'shaft-back': back_rock(),
        'shaft-side-l': pilaster('left'),
        'shaft-side-r': pilaster('right'),
        'shaft-bats': bats(),
    }
