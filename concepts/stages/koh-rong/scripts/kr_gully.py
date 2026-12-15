"""The beach's tidepool gully in side view (round-3 review row 4): a rock pool in a basin of wet
granite with a ragged rim, its water the dusk sea's colour with the sky's line on it; a slope of
boulders down the gully's left side; and the gully's own back, a shaded sand bank, so it is never
a square pit with a pale back. The sun is low on the right: tops and right sides are lit warm.
"""
import numpy as np
from PIL import Image

ROCK = {'dark': (66, 56, 62), 'mid': (104, 86, 82), 'light': (148, 120, 104), 'rim': (240, 180, 120)}
# the slab support stands in the open low sun: warm granite, a hot rim
WARM_ROCK = {'dark': (112, 80, 70), 'mid': (170, 124, 96), 'light': (214, 164, 118), 'rim': (255, 206, 140)}
POOL = {'water': (40, 104, 122), 'deep': (26, 70, 92), 'sky': (252, 210, 150), 'glint': (255, 236, 196)}
SAND = {'lip': (214, 160, 104), 'bank': [(150, 104, 72), (132, 90, 64), (118, 78, 58)], 'wet': (86, 62, 52)}


def boulder(values, rng, centre, radius, rock=ROCK):
    # a round granite boulder, lit from the upper right, its foot in shade
    height, width = values.shape[:2]
    cx, cy = centre
    rx, ry = radius
    for y in range(max(0, int(cy - ry)), min(height, int(cy + ry) + 1)):
        for x in range(max(0, int(cx - rx)), min(width, int(cx + rx) + 1)):
            dx, dy = (x - cx) / rx, (y - cy) / ry
            if dx * dx + dy * dy > 1 - 0.18 * rng.random():
                continue

            light = 0.55 + 0.45 * np.clip(dx * 0.6 - dy * 0.8, -1, 1)
            tone = rock['light'] if light > 0.68 else rock['mid'] if light > 0.38 else rock['dark']
            values[y, x, :3] = tone
            values[y, x, 3] = 255
            if dx * dx + dy * dy > 0.55 and dx > -0.1 and dy < 0:
                values[y, x, :3] = rock['rim']


def pool(width=64, height=22, water=9, crab=False, seed=4):
    rng = np.random.default_rng(seed)
    values = np.zeros((height, width, 4))
    # the basin: wet rock round a hollow that dips deepest in its middle
    for centre, radius in (((6, 14), (7, 9)), ((width - 7, 13), (8, 10)), ((18, 20), (8, 4)), ((44, 20), (9, 4)), ((31, 21), (12, 3))):
        boulder(values, rng, centre, radius)
    middle, half = width / 2, width / 2 - 9
    for x in range(9, width - 9):
        bottom = water + int(round(8 * np.sqrt(max(0.0, 1 - ((x - middle) / half) ** 2))))
        for y in range(water, min(height, bottom + 1)):
            deep = (y - water) / 8
            values[y, x, :3] = np.array(POOL['water']) * (1 - deep * 0.5) + np.array(POOL['deep']) * deep * 0.5
            values[y, x, 3] = 240
        values[water, x, :3] = POOL['sky'] if rng.random() < 0.7 else POOL['glint']
        values[water, x, 3] = 255

    life(values, rng, water, crab)

    return Image.fromarray(np.clip(values, 0, 255).astype(np.uint8))


def life(values, rng, water, crab):
    # a starfish and an urchin seen through the water, weed off the right rock, shells on the rim
    values[water + 4, 22:25, :3] = (232, 120, 64)
    values[water + 3, 23, :3] = (232, 120, 64)
    values[water + 5, 23, :3] = (196, 96, 52)
    for x, y in ((38, water + 5), (39, water + 4), (40, water + 5), (39, water + 6)):
        values[y, x, :3] = (48, 30, 58)
    for y in range(water - 2, water + 5):
        values[y, 50 - (y % 2), :3] = (70, 118, 64)
        values[y, 50 - (y % 2), 3] = 255
    for x in (3, 9, 58):
        values[6, x, :3] = (246, 226, 200)
        values[6, x, 3] = 255
    if crab:
        values[water - 3:water - 1, 55:59, :3] = (150, 70, 52)
        values[water - 3:water - 1, 55:59, 3] = 255
        values[water - 4, 54, :3] = values[water - 4, 59, :3] = (180, 90, 60)
        values[water - 4, 54, 3] = values[water - 4, 59, 3] = 255


def slope(width=34, height=28, seed=8):
    # boulders piled down the gully's left side, from over its rim to its floor, hiding the face
    rng = np.random.default_rng(seed)
    values = np.zeros((height, width, 4))
    for centre, radius in (((6, 7), (7, 7)), ((5, 18), (6, 9)), ((14, 14), (8, 7)), ((20, 22), (9, 6)), ((29, 25), (6, 3))):
        boulder(values, rng, centre, radius)
    values[height - 1, :, 3] = np.where(values[height - 1, :, 3] > 0, 255, 0)

    return Image.fromarray(np.clip(values, 0, 255).astype(np.uint8))


def slab_prop(width=24, height=42, seed=15):
    # the left granite slab's support: boulders stacked from the shelf up under it
    rng = np.random.default_rng(seed)
    values = np.zeros((height, width, 4))
    for centre, radius in (((12, 35), (11, 7)), ((10, 24), (8, 7)), ((13, 13), (7, 7)), ((11, 4), (6, 5))):
        boulder(values, rng, centre, radius, WARM_ROCK)

    return Image.fromarray(np.clip(values, 0, 255).astype(np.uint8))


def sand_spray(width=26, height=16, seed=21):
    # what the boulder's raider kicks up as he leaps: a fan of sand grains, two shells and a pebble,
    # lit by the low sun on their right
    rng = np.random.default_rng(seed)
    values = np.zeros((height, width, 4))
    grains = [(214, 168, 112), (240, 196, 140), (178, 130, 88)]
    for _ in range(90):
        angle = rng.uniform(0.15, np.pi - 0.15)
        reach = rng.uniform(0.2, 1) ** 0.6
        x = int(width / 2 + np.cos(angle) * reach * (width / 2 - 1))
        y = int(height - 1 - np.sin(angle) * reach * (height - 2))
        values[y, x, :3] = grains[int(rng.integers(0, 3))]
        values[y, x, 3] = 255
    for x, y, tone in ((6, 9, (246, 226, 200)), (19, 6, (236, 200, 176)), (14, 12, (110, 96, 92))):
        values[y:y + 2, x:x + 2, :3] = tone
        values[y:y + 2, x:x + 2, 3] = 255

    return Image.fromarray(np.clip(values, 0, 255).astype(np.uint8))


def bank(width=63, height=40, seed=17):
    # the gully's back, opaque: a bank of shaded sand rising behind the pool to a ragged top of
    # sand and tufts over the rim, so nothing of the boulders behind shows through
    rng = np.random.default_rng(seed)
    values = np.zeros((height, width, 4))
    xs = np.arange(width)
    top = (6 + 3 * np.sin(xs / 9 + 1.2) + 2 * np.sin(xs / 4.1) + rng.integers(0, 2, width)).astype(int)
    for x in range(width):
        for y in range(top[x], height):
            depth = (y - top[x]) / (height - top[x])
            band = SAND['bank'][min(2, int((y + 1.5 * np.sin(x / 7)) // 7) % 3)]
            tone = np.array(band) * (0.95 + 0.1 * rng.random()) * (1 - 0.25 * depth)
            values[y, x, :3] = tone
            values[y, x, 3] = 255
        values[top[x], x, :3] = SAND['lip']
        if rng.random() < 0.18:
            values[max(0, top[x] - 2):top[x], x, :3] = (96, 116, 60)
            values[max(0, top[x] - 2):top[x], x, 3] = 255
    values[height - 10:, :, :3] = values[height - 10:, :, :3] * 0.6 + np.array(SAND['wet']) * 0.4

    return Image.fromarray(np.clip(values, 0, 255).astype(np.uint8))


def kit_sand():
    # the beach kit's own top and fill cells, so a slope matches the sand it runs into exactly
    from kr_cut import OUT

    kit = np.asarray(Image.open(OUT / 'kit-kr-beach.png').convert('RGBA')).astype(float)

    return kit[0:16, 16:32], kit[16:32, 0:16]


def kit_drift(width=34, height=17, flat=6, world_x=586, top_row=167):
    # the dune's drift laid from the kit's own pixels, each column and row from the cell the
    # plateau's tiles use there, so its sand and its right end meet the plateau without a line
    # (round 5, row 4)
    top, fill = kit_sand()
    values = np.zeros((height, width + flat, 4))
    for x in range(width + flat):
        share = min(1.0, (x + 1) / width)
        surface = height - 1 - int(round((height - 1) * (3 * share ** 2 - 2 * share ** 3)))
        column = (world_x + x) % 16
        for y in range(surface, height):
            depth = y - surface
            cell_row = (top_row + y - 168) % 16 if share >= 1 else depth
            values[y, x] = top[min(15, cell_row), column] if depth < 6 or share >= 1 else fill[(top_row + y) % 16, column]
            values[y, x, 3] = 255

    return Image.fromarray(np.clip(values, 0, 255).astype(np.uint8))


def drift(width=34, height=17, rise_right=True, seed=19, flat=6):
    # a drift of sand over walked steps: a smooth slope with the sand's own strata under a lit lip,
    # running on `flat` columns at full height past its top so the plateau's upright face behind it
    # is covered (round 4, coder's ask)
    rng = np.random.default_rng(seed)
    values = np.zeros((height, width + flat, 4))
    tones = [(232, 182, 120), (214, 160, 104), (196, 142, 92), (178, 128, 84)]
    for x in range(width + flat):
        share = min(1.0, (x + 1) / width) if rise_right else (width - x) / width
        surface = height - 1 - int(round((height - 2) * (3 * share ** 2 - 2 * share ** 3)))
        for y in range(surface, height):
            depth = y - surface
            values[y, x, :3] = (250, 214, 160) if depth == 0 else tones[min(3, (y + int(2 * np.sin(x / 5))) // 4 % 4)]
            values[y, x, :3] = np.array(values[y, x, :3]) * (0.94 + 0.08 * rng.random())
            values[y, x, 3] = 255

    return Image.fromarray(np.clip(values, 0, 255).astype(np.uint8))


def sand_end(width=30, height=48, seed=23):
    # the strand running down into the sea: dry sand, then darker wet sand sloping under the water,
    # its body running on 26 rows under the waterline (darkening into the sea's own teal) so no gap
    # shows under the slope where the sea starts along its face
    rng = np.random.default_rng(seed)
    top, fill = kit_sand()
    values = np.zeros((height, width, 4))
    for x in range(width):
        surface = int(round(18 * (x / (width - 1)) ** 1.4))
        column = (1500 + x) % 16
        for y in range(surface, height):
            wet = min(1.0, x / width * 0.8 + max(0, y - 18) / 30)
            # the strand's own banded sand from the kit, so it runs on into the slope unbroken
            dry = top[y, column, :3] if y < 16 else fill[y % 16, column, :3]
            dry = np.array((246, 210, 156)) if y == surface and x > 2 else dry
            under = np.array((120, 96, 84)) if y < 26 else np.array((40, 96, 110))
            tone = dry * (1 - wet) + under * wet
            values[y, x, :3] = tone * (0.97 + 0.04 * rng.random())
            values[y, x, 3] = 255
        if x > width // 3:
            values[surface, x, :3] = (186, 236, 240)

    return Image.fromarray(np.clip(values, 0, 255).astype(np.uint8))


def back(width=128, height=64, seed=12):
    # the gully's back: a bank of sand in the shade of its own rim, grass on the lip, wet and dark
    # where the tide stands in it
    rng = np.random.default_rng(seed)
    values = np.zeros((height, width, 4))
    values[..., 3] = 255
    for y in range(height):
        for x in range(width):
            level = y + 1.5 * np.sin(x / 9 + rng.random() * 0.3)
            band = SAND['bank'][min(2, int(level // 6) % 3)]
            values[y, x, :3] = np.array(band) * (0.92 + 0.12 * rng.random())
    values[:2, :, :3] = SAND['lip']
    values[2, :, :3] = np.array(SAND['lip']) * 0.7
    for x in range(0, width, 5):
        if rng.random() < 0.5:
            values[0:3, x, :3] = (96, 116, 60)
    values[12:, :, :3] = values[12:, :, :3] * 0.6 + np.array(SAND['wet']) * 0.4

    return Image.fromarray(np.clip(values, 0, 255).astype(np.uint8))


def gully():
    return {
        'dress/tidepool': pool(),
        'dress/tidepool-crab': pool(crab=True, seed=6).transpose(Image.Transpose.FLIP_LEFT_RIGHT),
        'dress/gully-slope': slope(),
        # its right side: other boulders, piled the other way, over the right wall's face
        'dress/gully-slope-r': slope(seed=29).transpose(Image.Transpose.FLIP_LEFT_RIGHT),
        'dress/gully-bank': bank(),
        'dress/dune-slope': kit_drift(),
        'dress/sand-end': sand_end(),
        'dress/slab-prop': slab_prop(),
        'dress/sprung-sand': sand_spray(),
        'back-sand': back(),
    }
