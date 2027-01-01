"""The rest of the Sugar-Palm Road: the ox cart on the dike, the water wheel in the sluice, the sugar camp, the raiders'
stone yard, and the old things that lie in the earth under them. One sheet of few colours for each place.

    dress/road-*.png, fx/road-{wheel,hoist}-*.png, decks/sdStack*.png

    PYTHONDONTWRITEBYTECODE=1 ~/flux3-env/bin/python road_works.py
"""
import numpy as np
from PIL import Image

from sd_art import CACHE, MISSION, cleared, graded, labelled, save, sheet
from sd_one_sheet import pixelized
from road_yard import FRONT_TONE

ROAD = MISSION / 'chatgpt/road'
GROUND = MISSION / 'chatgpt/ground'
WOOD_TONE = {'multiply': (0.84, 0.82, 0.82), 'saturation': 0.88}
STONE_TONE = {'multiply': (0.84, 0.92, 0.76), 'saturation': 0.8}
# as deep in the shade as the earth they lie in
EARTH_TONE = {'multiply': (0.7, 0.74, 0.64), 'saturation': 0.74}
# its glass is painted sooty and pale, and here it burns
LAMP_TONE = {'multiply': (1.35, 0.98, 0.5), 'saturation': 1.0}
LEAF_TONE = {'multiply': (0.72, 0.88, 0.82), 'saturation': 0.85}

SHEETS = {}


def cut(path, box, scale, tone):
    if path not in SHEETS:
        SHEETS[path] = cleared(Image.open(path))
    picture = graded(SHEETS[path].crop(box), **tone)

    return picture, (round(picture.width * scale), round(picture.height * scale))


# the wheel is painted a little out of round and its baskets hang where they like; one of its twelve spokes, with the
# rim and the basket beside it, is turned round the hub twelve times, so a twelfth of a turn brings it back to itself
WHEEL_MIDDLE = (483, 496)
WHEEL_REACH = 460
SPOKES = 12
WHEEL_FRAMES = 10
WHEEL_SIZE = 128


def turned(picture, angle):
    return picture.rotate(angle, Image.BICUBIC, center=(WHEEL_REACH, WHEEL_REACH))


def solid(picture):
    pixels = np.asarray(picture).copy()
    pixels[..., 3] = np.where(pixels[..., 3] > 110, 255, 0)

    return Image.fromarray(pixels)


def wheel():
    x, y = WHEEL_MIDDLE
    box = (x - WHEEL_REACH, y - WHEEL_REACH, x + WHEEL_REACH, y + WHEEL_REACH)
    whole, _ = cut(ROAD / 'wheel.png', box, 1, WOOD_TONE)
    rows, columns = np.mgrid[: WHEEL_REACH * 2, : WHEEL_REACH * 2] - WHEEL_REACH
    away = np.hypot(rows, columns)
    # measured from straight up, the way the clock goes
    angle = np.degrees(np.arctan2(columns, -rows))

    pixels = np.asarray(whole).copy()
    # a hair over half a step to each side, or a thin slit stays between two of them
    pixels[(np.abs(angle - WHEEL_LEAN) > 180 / SPOKES + 0.4) & (away > HUB)] = 0
    pixels[away <= HUB] = 0
    spoke = Image.fromarray(pixels)
    made = Image.new('RGBA', whole.size)
    for i in range(SPOKES):
        made.alpha_composite(turned(spoke, -360 / SPOKES * i))

    hub = np.asarray(whole).copy()
    hub[away > HUB] = 0
    made.alpha_composite(Image.fromarray(hub))
    step = 360 / SPOKES / WHEEL_FRAMES

    return [(solid(turned(made, -step * i)), (WHEEL_SIZE, WHEEL_SIZE)) for i in range(WHEEL_FRAMES)]


# the spoke that is turned stands straight up, its basket to the left of it
WHEEL_LEAN = -7
HUB = 76

# the hoist's rope and block hang from the wheel under its three legs and swing a little; the legs stay
HOIST = (20, 8, 696, 988)
HANGS = (250, 330, 520, 690)
PULLEY = (328, 330)
SWING = [-1.6, -0.8, 0, 0.8, 1.6]
HOIST_SCALE = 0.132


def hoist():
    whole, size = cut(ROAD / 'quarry.png', HOIST, HOIST_SCALE, WOOD_TONE)
    pixels = np.asarray(whole).copy()
    rows, columns = np.mgrid[: whole.height, : whole.width]
    left, top, right, bottom = HANGS
    hangs = (rows >= top) & (rows < bottom) & (columns > legs_inner(rows, -1)) & (columns < legs_inner(rows, 1))

    rope = pixels.copy()
    rope[~hangs] = 0
    legs = pixels
    legs[hangs] = 0

    frames = []
    for angle in SWING:
        frame = Image.fromarray(legs)
        frame.alpha_composite(solid(Image.fromarray(rope).rotate(angle, Image.BICUBIC, center=PULLEY)))
        frames.append((frame, size))

    return frames


def legs_inner(rows, side):
    # the inner edges of the back leg and of the right one, down the painting
    return np.interp(rows, [330, 690], [255, 215]) if side < 0 else np.interp(rows, [330, 690], [400, 520])


OVEN = {'left': [12, 396, 784, 1168], 'rows': (808, 970), 'wide': 364, 'scale': 0.135}


def ovens():
    top, bottom = OVEN['rows']

    return [cut(ROAD / 'camp.png', (x, top, x + OVEN['wide'], bottom), OVEN['scale'], WOOD_TONE) for x in OVEN['left']]


SPECK = 14
SLICE = 0.25


def alone(picture):
    # what came along from the painting's next thing is cut by the picture's side; a speck belongs to nothing
    pixels = np.asarray(picture).copy()
    labels, count = labelled(pixels[..., 3] > 0)
    sizes = [(labels == label).sum() for label in range(1, count + 1)]
    for label, size in enumerate(sizes, 1):
        columns = np.nonzero(labels == label)[1]
        beside = columns.min() == 0 or columns.max() == picture.width - 1
        if size < SPECK or (beside and size < max(sizes) * SLICE):
            pixels[labels == label] = 0

    return Image.fromarray(pixels)


def named(prefix, parts):
    return {f'{prefix}-{i}': part for i, part in enumerate(parts)}


STACK = 0.15
SHEET_PARTS = {
    'sluice': (18, lambda: {
        **named('road-wheel', wheel()),
        'road-stand': cut(ROAD / 'wheel.png', (948, 184, 1496, 660), 0.125, WOOD_TONE),
        'road-boat': cut(ROAD / 'wheel.png', (872, 744, 1512, 936), 0.13, WOOD_TONE),
        'road-traps': cut(ROAD / 'dike.png', (796, 136, 1140, 436), 0.1, WOOD_TONE),
        'road-cart': cut(ROAD / 'climb.png', (594, 172, 1512, 556), 0.115, WOOD_TONE),
    }),
    'camp': (20, lambda: {
        'road-shelter': cut(ROAD / 'camp.png', (16, 40, 1116, 664), 0.138, WOOD_TONE),
        **named('road-oven', ovens()),
        'road-tubes': cut(ROAD / 'camp.png', (1136, 228, 1500, 484), 0.13, WOOD_TONE),
        'road-lamp': cut(ROAD / 'dike.png', (1078, 592, 1176, 836), 0.1, LAMP_TONE),
        'road-pots': cut(ROAD / 'camp.png', (1100, 528, 1508, 672), 0.1, WOOD_TONE),
    }),
    'quarry': (18, lambda: {
        **named('road-hoist', hoist()),
        'road-stack': cut(ROAD / 'quarry.png', (540, 68, 1096, 404), STACK, STONE_TONE),
        'road-stack-low': cut(ROAD / 'quarry.png', (1124, 188, 1516, 404), STACK, STONE_TONE),
    }),
    'finds': (20, lambda: {
        'road-find-lintel': cut(GROUND / 'road-earth-things.png', (12, 116, 668, 340), 0.1, EARTH_TONE),
        'road-find-jar': cut(GROUND / 'road-earth-things.png', (648, 92, 1060, 344), 0.105, EARTH_TONE),
        'road-find-lamp': cut(GROUND / 'road-earth-things.png', (392, 444, 728, 736), 0.115, EARTH_TONE),
        'road-find-millstone': cut(GROUND / 'road-earth-things.png', (748, 480, 1184, 756), 0.1, EARTH_TONE),
        'road-find-shells': cut(GROUND / 'road-earth-things.png', (60, 828, 684, 984), 0.1, EARTH_TONE),
        'road-find-pillars': cut(GROUND / 'road-earth-things.png', (736, 804, 1472, 988), 0.1, EARTH_TONE),
    }),
    'water': (12, lambda: {
        'road-lotus': cut(ROAD / 'dike.png', (1160, 116, 1524, 436), 0.11, LEAF_TONE),
    }),
    'front': (12, lambda: {
        'cane': cut(ROAD / 'middle-2.png', (392, 540, 736, 960), 0.24, FRONT_TONE),
        'fern': cut(ROAD / 'middle-2.png', (736, 624, 1144, 964), 0.24, FRONT_TONE),
        'young-banana': cut(ROAD / 'middle-2.png', (1152, 524, 1524, 960), 0.24, FRONT_TONE),
    }),
}
# these are laid on layers of their own, by road_front.py
ON_LAYERS = {'cane', 'fern', 'young-banana'}
# what moves behind the ground is a loop of the road's air, and what stands on it a piece of its dressing
LOOPS = ('road-wheel', 'road-hoist')

# each stack's top stone, laid again as a deck so the hero's feet stand on it: its left edge, its walk, and its size
TOP_STONES = {'road-stack': ('sdStack48', (17, 1), (48, 14)), 'road-stack-low': ('sdStack40', (9, 1), (40, 13))}


def place_of(part):
    if part in ON_LAYERS:
        return CACHE / f'done-{part}.png'

    return f"{'fx' if part.startswith(LOOPS) else 'dress'}/{part}.png"


def decks(pictures):
    for part, (deck, (x, y), (width, height)) in TOP_STONES.items():
        save(pictures[part].crop((x, y, x + width, y + height)), f'decks/{deck}.png')


if __name__ == '__main__':
    import sys

    for name in sys.argv[1:] or SHEET_PARTS:
        colours, parts = SHEET_PARTS[name]
        parts = parts()
        done = [alone(picture) for picture in pixelized(f'road-{name}', list(parts.values()), colours)]
        for part, picture in zip(parts, done):
            save(picture, place_of(part))

        if name == 'quarry':
            decks(dict(zip(parts, done)))

        print(sheet(done, CACHE / f'look-{name}.png', scale=4, across=4), [p.size for p in done])
