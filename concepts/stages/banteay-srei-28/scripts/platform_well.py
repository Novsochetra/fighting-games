"""The ride up an old well, from the drowned hall to the Central Platform, set together from four paintings
(`chatgpt/platform/well-*.png`): the cut ground on both sides of it, the old wall far back in it, the raiders' rope lift and
the gantry that stands over it. Two parts of a painting meet along the joints of their stones.

    ride/plat-way.png       the ground the lift goes up through, from the hall's ceiling to the platform's walk line
    dress/plat-well.png     its last rows, as the platform's first screen shows them under the lift
    dress/plat-gantry.png, plat-curb.png, plat-curb-low.png, plat-heap.png
    ride/plat-lift.png      the deck on its ropes
    ride/plat-day.png       the morning that comes down the well

    PYTHONDONTWRITEBYTECODE=1 ~/flux3-env/bin/python platform_well.py
"""
import numpy as np
from PIL import Image

from court_hoist import seam
from court_pieces import WOOD, dull_rims, sized
from hall_fall import ragged
from hall_scene import WELL, over_the_hall
from sd_art import BACKDROPS, MISSION, cleared, graded, pieces, save, trimmed
from sd_one_sheet import pixelized
from way_pieces import no_plum

PLATFORM = MISSION / 'chatgpt/platform'
SPOTS = 4
# what the picture shows left and right of the middle of the well, and its rows
LEFT, RIGHT, ROWS = 296, 316, 246
GROUND_COLOURS, WOOD_COLOURS, STONE_COLOURS = 60, 30, 26
# the painted row its top lies on, and where each painting's own left edge lies from the middle
PAINTED_FROM, LEFT_AT, RIGHT_AT = 40, -396, 38
HIGH = {'multiply': (0.77, 0.84, 0.78), 'saturation': 0.52}
LOW = {'multiply': (0.68, 0.73, 0.71), 'saturation': 0.66}
TURNS_FROM, TURNS_OVER = 360, 420
# the far wall: its mean at the foot and under the day, and how much of its own light and dark stays
DEEP, UNDER_DAY, CONTRAST = (58, 74, 70), (128, 126, 104), 0.72
# rows of the platform's own ground the picture's first rows lie under, but for the well and its lining
GROUND_ROWS, MEETS = 40, 20
LINING = (60, 92)
FOOT = 14
STONE = {'multiply': (0.84, 0.88, 0.84), 'saturation': 0.66}
SCALE = 0.125
CURB = 0.19
PARTS = {'curb': (1120, 110, 1536, 262), 'curb-low': (1120, 300, 1536, 456), 'heap': (1120, 690, 1536, 900)}


def painted(name):
    return cleared(Image.open(PLATFORM / f'well-{name}.png'))


def toned(picture):
    """the sunny platform's red at the top, the wet ceiling's grey at the foot"""
    high, low = (np.asarray(graded(picture, **tone)).astype(float) for tone in (HIGH, LOW))
    share = np.clip((np.arange(picture.height) - TURNS_FROM) / TURNS_OVER, 0, 1)[:, None, None]

    return Image.fromarray((high * (1 - share) + low * share).round().astype(np.uint8))


def beside_the_well(pixels):
    """the platform's own ground stands over all but the well and its lining: they part along upright joints"""
    middle, inner, outer = LEFT * SPOTS, *(side * SPOTS for side in LINING)
    rows = GROUND_ROWS * SPOTS
    light = pixels[:rows, :, :3].astype(float).sum(-1)
    left = seam(light[:, middle - outer:middle - inner])
    right = seam(light[:, middle + inner:middle + outer])

    return [(middle - outer + a, middle + inner + b) for a, b in zip(left, right)]


def ground():
    size = (LEFT + RIGHT) * SPOTS, ROWS * SPOTS
    whole = Image.new('RGBA', size)
    for name, at in (('left', LEFT_AT), ('right', RIGHT_AT)):
        picture = toned(painted(name)).crop((0, PAINTED_FROM, 1536, PAINTED_FROM + size[1]))
        x = (LEFT + at) * SPOTS
        whole.alpha_composite(ragged(picture, FOOT * SPOTS, False), (max(x, 0), 0), (max(-x, 0), 0))

    pixels = np.asarray(whole).copy()
    edges = beside_the_well(pixels)

    under = np.asarray(ragged(whole.crop((0, MEETS * SPOTS, size[0], size[1])), MEETS * SPOTS, True))
    upper = pixels[: GROUND_ROWS * SPOTS].copy()
    pixels[:] = 0
    pixels[MEETS * SPOTS:] = under

    only = np.zeros_like(upper)
    for y, (a, b) in enumerate(edges):
        only[y, a:b] = pixels[y, a:b] = upper[y, a:b]

    return Image.fromarray(pixels), Image.fromarray(only)


def far_wall():
    parts = Image.open(PLATFORM / 'well-lift.png').crop((0, 0, 700, 1024))
    wall = trimmed(cleared(parts))
    pixels = np.asarray(wall).astype(float)
    up = np.linspace(1, 0, wall.height)[:, None, None] ** 1.5
    aim = np.array(DEEP) * (1 - up) + np.array(UNDER_DAY) * up
    solid = pixels[..., 3] > 0
    pixels[..., :3] = aim + (pixels[..., :3] - pixels[solid][:, :3].mean(0)) * CONTRAST
    pixels[~solid] = 0
    wall = Image.fromarray(np.clip(pixels, 0, 255).round().astype(np.uint8))

    return wall, (round(wall.width * ROWS / wall.height), ROWS)


def largest(picture, tone):
    part = max(pieces(picture), key=lambda each: (np.asarray(each)[..., 3] > 0).sum())

    return graded(dull_rims(no_plum(trimmed(part))), **tone)


def day():
    """flat steps of pale light from the well's mouth, the middle strongest"""
    out = np.zeros((ROWS - 30, 96, 4), np.uint8)
    for inset, alpha in ((0, 24), (12, 40), (28, 56)):
        for y in range(len(out)):
            lean = y // 9
            fades = 1 - max(0, y - len(out) * 0.45) / (len(out) * 0.55)
            out[y, min(inset + lean // 2, 95):78 - inset + lean // 2] = (246, 232, 190, round(alpha * fades / 8) * 8)

    return Image.fromarray(out)


def way(ground_pixels, far):
    """the hall's own ceiling goes on up under it, so nothing ends on the line of the screen"""
    whole = Image.new('RGBA', ground_pixels.size)
    above = over_the_hall(WELL - LEFT, WELL + RIGHT)
    whole.alpha_composite(above, (0, ROWS - above.height))
    whole.alpha_composite(ragged(far, FOOT + 4, False, 1), (LEFT - far.width // 2, 0))
    whole.alpha_composite(ground_pixels)
    pixels = np.asarray(whole).copy()
    top = pixels[:GROUND_ROWS]
    solid = np.asarray(ground_pixels)[:GROUND_ROWS, :, 3] > 0
    for y in range(GROUND_ROWS):
        xs = np.flatnonzero(solid[y, LEFT - LINING[1]:LEFT + LINING[1]]) + LEFT - LINING[1]
        top[y, :][~solid[y] & ((np.arange(whole.width) < xs.min()) | (np.arange(whole.width) > xs.max()))] = 0

    return Image.fromarray(pixels)


def well_head(far, mouth):
    head = far.crop((0, 0, far.width, GROUND_ROWS))
    well = Image.new('RGBA', mouth.size)
    well.alpha_composite(head, (LEFT - far.width // 2, 0))

    pixels = np.asarray(well).copy()
    for y, row in enumerate(np.asarray(mouth)[..., 3] > 0):
        xs = np.flatnonzero(row)
        pixels[y, :xs.min()] = pixels[y, xs.max() + 1:] = 0

    well = Image.fromarray(pixels)
    well.alpha_composite(mouth)

    return well.crop((LEFT - LINING[1], 0, LEFT + LINING[1], GROUND_ROWS))


if __name__ == '__main__':
    earth, mouth = ground()
    earth, mouth, far = pixelized('plat-way', [(earth, (LEFT + RIGHT, ROWS)), (mouth, (LEFT + RIGHT, GROUND_ROWS)), far_wall()], GROUND_COLOURS)
    whole = way(earth, far)
    save(whole, 'ride/plat-way.png')
    save(well_head(far, mouth), 'dress/plat-well.png')
    save(day(), 'ride/plat-day.png')

    lift = largest(painted('lift').crop((720, 0, 1480, 620)), WOOD)
    gantry = largest(painted('head').crop((0, 0, 1118, 1024)), WOOD)
    wood = pixelized('plat-wood', [sized(lift, SCALE), sized(gantry, SCALE)], WOOD_COLOURS)
    save(trimmed(wood[0]), 'ride/plat-lift.png')
    save(trimmed(wood[1]), 'dress/plat-gantry.png')

    stones = [sized(largest(painted('head').crop(box), STONE), CURB) for box in PARTS.values()]
    for name, picture in zip(PARTS, pixelized('plat-head', stones, STONE_COLOURS)):
        save(trimmed(picture), f'dress/plat-{name}.png')
        print(name, trimmed(picture).size)

    print(whole.size, far.size, trimmed(wood[0]).size, trimmed(wood[1]).size)
