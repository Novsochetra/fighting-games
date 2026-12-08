"""The 16 px tile cells bk_kit_rows.py lays in rows, drawn pixel by pixel: the Heath's dry stone
(its fill and the deeper rows under it), the Terrace's plaster, the Cellar's paved top and its
brick (lit and darker), and the Road's ashlar retaining wall. Each is drawn from its own seed, so a
cell always comes out the same.
"""
import random

from PIL import Image

DUSK = (22, 39, 46)


def colour(code):
    code = code.lstrip('#')

    return tuple(int(code[i:i + 2], 16) for i in (0, 2, 4))


def mixed(first, second, share):
    return tuple(round(first[i] + (second[i] - first[i]) * share) for i in range(3))


NIGHT = colour('#16272e')
MOSS = [colour('#356052'), colour('#5a7c5c')]
LICHEN = [colour('#94482c'), colour('#b8603a')]

HEATH_STONE = [colour('#56686e'), colour('#62757a'), colour('#6e8185')]
HEATH_LIT = colour('#8a9b9c')
HEATH_DARK = colour('#44565c')
HEATH_JOINT = colour('#2f4c55')
HEATH_DEEP_JOINT = colour('#20373f')

PLASTER = [colour('#aebbaa'), colour('#a5b2a1'), colour('#b6c2b0')]
PLASTER_LIT = colour('#cdd6c4')
PLASTER_SHADE = colour('#8fa094')
PLASTER_DARK = colour('#6d7f78')
RUST = colour('#b8603a')

CELLAR_BRICKS = [(98, 62, 56), (86, 56, 54), (108, 70, 60), (92, 58, 52)]
CELLAR_SLATE = (63, 84, 88)
CELLAR_MORTAR = (40, 52, 56)
FLAGS = [colour('#97a8a8'), colour('#8c9e9e')]
FLAG_LIT = colour('#bccac6')
FLAG_DARK = colour('#56686e')

ROAD_STONE = [colour('#4f6268'), colour('#5a6e74'), colour('#66797e')]
ROAD_JOINT = colour('#20373f')
ROAD_LIT = colour('#8a9b9c')
ROAD_DARK = colour('#3b4b52')


def blank_cell():
    return Image.new('RGB', (16, 16))


def fill(pixels, shade):
    for y in range(16):
        for x in range(16):
            pixels[x, y] = shade


def heath_stone(pixels, box, shade, lit_left=True):
    left, right, top, bottom = box
    for y in range(top, bottom + 1):
        for x in range(left, right + 1):
            pixels[x, y] = (mixed(shade, HEATH_LIT, 0.55) if y == top
                            else mixed(shade, HEATH_DARK, 0.5) if y == bottom and bottom - top >= 3 else shade)

    if lit_left and right - left >= 3:
        for y in range(top + 1, bottom):
            pixels[left, y] = mixed(shade, HEATH_LIT, 0.3)


def heath_fill(seed):
    # three courses: rows 0-3, 5-9 and 11-14, with joints on rows 4, 10 and 15
    rng = random.Random(seed)
    image = blank_cell()
    pixels = image.load()
    fill(pixels, HEATH_JOINT)

    split = rng.randint(6, 10)
    heath_stone(pixels, (1, split - 1, 0, 3), rng.choice(HEATH_STONE))
    heath_stone(pixels, (split + 1, 15, 0, 3), rng.choice(HEATH_STONE))
    # the middle course's end stones are one colour, so they meet across the cell's edge
    first, second = rng.randint(3, 5), rng.randint(10, 13)
    heath_stone(pixels, (0, first - 1, 5, 9), HEATH_STONE[1], lit_left=False)
    heath_stone(pixels, (first + 1, second - 1, 5, 9), rng.choice(HEATH_STONE))
    heath_stone(pixels, (second + 1, 15, 5, 9), HEATH_STONE[1])
    split = rng.randint(5, 11)
    heath_stone(pixels, (1, split - 1, 11, 14), rng.choice(HEATH_STONE))
    heath_stone(pixels, (split + 1, 15, 11, 14), rng.choice(HEATH_STONE))

    for _ in range(rng.randint(1, 3)):
        y = rng.choice([4, 10])
        x = rng.randint(1, 12)
        for k in range(rng.randint(2, 4)):
            pixels[min(15, x + k), y] = rng.choice(MOSS)

        if rng.random() < 0.6:
            pixels[x + 1, y + 1] = MOSS[0]

    if seed == 5:
        x = rng.randint(6, 9)
        for k in range(4):
            pixels[x + k // 2, 5 + k] = HEATH_DARK

    if seed % 4 == 3:
        x = rng.randint(2, 11)
        y = rng.choice([1, 6, 12])
        pixels[x, y] = LICHEN[1]
        pixels[x + 1, y] = LICHEN[0]
        pixels[x, y + 1] = LICHEN[0]

    return image


def deep_stone(pixels, box, shade):
    left, right, top, bottom = box
    for y in range(top, bottom + 1):
        for x in range(left, right + 1):
            pixels[x, y] = (mixed(shade, HEATH_LIT, 0.25) if y == top
                            else mixed(shade, HEATH_DEEP_JOINT, 0.4) if y == bottom else shade)


def heath_deep(seed):
    rng = random.Random(100 + seed)
    image = blank_cell()
    pixels = image.load()
    stones = [mixed(shade, NIGHT, 0.3) for shade in HEATH_STONE]
    fill(pixels, HEATH_DEEP_JOINT)

    if rng.random() < 0.5:
        split = rng.randint(7, 10)
        deep_stone(pixels, (1, split - 1, 0, 6), rng.choice(stones))
        deep_stone(pixels, (split + 1, 15, 0, 6), rng.choice(stones))
    else:
        deep_stone(pixels, (1, 15, 0, 6), rng.choice(stones))

    split = rng.randint(5, 10)
    deep_stone(pixels, (0, split - 1, 8, 14), stones[1])
    deep_stone(pixels, (split + 1, 15, 8, 14), stones[1])

    if seed == 3:
        x = rng.randint(3, 11)
        for k in range(5):
            pixels[x + (k // 2), 1 + k] = HEATH_DEEP_JOINT

    if seed % 4 == 2:
        x = rng.randint(2, 11)
        pixels[x, 7] = MOSS[0]
        pixels[x + 1, 7] = MOSS[0]

    return image


def plaster(pixels, rng):
    for y in range(16):
        for x in range(16):
            share = rng.random()
            pixels[x, y] = PLASTER[0] if share < 0.8 else (PLASTER[1] if share < 0.92 else PLASTER[2])


def terrace_fill(seed):
    rng = random.Random(200 + seed)
    image = blank_cell()
    pixels = image.load()
    plaster(pixels, rng)

    if seed in (1, 4, 6):
        for _ in range(2):
            x = rng.randint(1, 14)
            length = rng.randint(4, 8)
            for y in range(length):
                pixels[x, y] = mixed(PLASTER[0], PLASTER_SHADE, 0.8 if y < length - 2 else 0.4)

    if seed in (2, 7):
        x = rng.randint(3, 10)
        for y in range(2, 9):
            pixels[x + (y % 3 == 0), y] = PLASTER_SHADE

    for x in range(16):
        for y, shade in zip(range(11, 16), (PLASTER_LIT, PLASTER[2], PLASTER[0], PLASTER_SHADE, PLASTER_DARK)):
            pixels[x, y] = shade

    return image


def terrace_deep(seed):
    rng = random.Random(300 + seed)
    image = blank_cell()
    pixels = image.load()
    plaster(pixels, rng)

    if seed == 3:
        for y in range(9, 14):
            pixels[8, y] = mixed(PLASTER[0], RUST, 0.35 if y < 12 else 0.18)

    if seed == 6:
        for y in range(1, 6):
            pixels[11, y] = mixed(PLASTER[0], MOSS[1], 0.5)

        pixels[10, 1] = MOSS[1]
        pixels[12, 2] = mixed(PLASTER[0], MOSS[1], 0.5)

    if seed == 4:
        x = rng.randint(3, 11)
        for y in range(9, 14):
            pixels[x + (y % 2), y] = mixed(PLASTER[0], PLASTER_SHADE, 0.6)

    for x in range(16):
        if pixels[x, 7] in PLASTER:
            pixels[x, 7] = PLASTER_SHADE

        if pixels[x, 8] in PLASTER:
            pixels[x, 8] = PLASTER_LIT

        pixels[x, 15] = PLASTER_SHADE
        if pixels[x, 0] in PLASTER:
            pixels[x, 0] = PLASTER_LIT

    return image


def brick_colour(colours, key, x, offset, rng):
    if key not in colours:
        # bricks that cross the cell's edge (odd courses) keep one fixed colour, so cells tile
        if offset == 4 and (x < 4 or x >= 12):
            colours[key] = CELLAR_BRICKS[1]
        else:
            colours[key] = CELLAR_SLATE if rng.random() < 0.14 else rng.choice(CELLAR_BRICKS)

    return colours[key]


def bricks(pixels, first_row, last_row, phase, rng, dark=0.0):
    # phase is the row of the 4-row course `first_row` is on: 0-2 brick, 3 mortar
    mortar = mixed(CELLAR_MORTAR, DUSK, dark)
    course = 0
    colours = {}
    for y in range(first_row, last_row + 1):
        if phase == 3:
            for x in range(16):
                pixels[x, y] = mortar

            phase = 0
            course += 1
            colours = {}
            continue

        offset = 0 if course % 2 == 0 else 4
        for x in range(16):
            if (x - offset) % 8 == 7:
                pixels[x, y] = mortar
                continue

            shade = brick_colour(colours, (x - offset) // 8, x, offset, rng)
            if phase == 0:
                shade = mixed(shade, (150, 120, 104), 0.18)

            pixels[x, y] = mixed(shade, DUSK, dark)

        phase += 1


def cellar_top(seed):
    # a paved floor's edge over the brick
    rng = random.Random(400 + seed)
    image = blank_cell()
    pixels = image.load()

    joint = rng.choice([None, 7, 8, 9])
    for x in range(16):
        pixels[x, 0] = FLAG_LIT
        for y in range(1, 5):
            pixels[x, y] = FLAGS[0] if rng.random() < 0.85 else FLAGS[1]

        pixels[x, 5] = FLAG_DARK

    for y in range(1, 5):
        pixels[0, y] = FLAG_DARK
        if joint:
            pixels[joint, y] = FLAG_DARK

    if seed % 3 == 0:
        pixels[rng.randint(2, 13), 1] = FLAGS[1]

    if seed in (2, 5):
        x = rng.randint(3, 12)
        pixels[x, 0] = MOSS[1]
        pixels[x + 1, 0] = MOSS[0]

    bricks(pixels, 6, 15, 0, rng)

    return image


def cellar_body(seed, dark):
    rng = random.Random(500 + seed + int(dark * 100))
    image = blank_cell()
    pixels = image.load()
    bricks(pixels, 0, 15, 2, rng, dark)

    if seed == 4:
        for _ in range(3):
            pixels[rng.randint(1, 14), rng.choice([2, 3, 6, 7, 10, 11])] = MOSS[0]

    return image


def road_stone(pixels, box, shade, dark=0.0):
    left, right, top, bottom = box
    for y in range(top, bottom + 1):
        for x in range(left, right + 1):
            lit = (mixed(shade, ROAD_LIT, 0.45) if y == top
                   else mixed(shade, ROAD_DARK, 0.6) if y == bottom
                   else mixed(shade, ROAD_LIT, 0.2) if x == left and right - left > 3 else shade)
            pixels[x, y] = mixed(lit, NIGHT, dark)


def road_patched_course(pixels, rng, dark):
    starts = [1, 5, 9, 13]
    for i, left in enumerate(starts):
        road_stone(pixels, (left, starts[i + 1] - 2 if i < 3 else 15, 0, 2), rng.choice(ROAD_STONE), dark)

    for x in range(1, 16):
        pixels[x, 3] = mixed(ROAD_JOINT, NIGHT, dark)

    starts = [1, 7, 12]
    for i, left in enumerate(starts):
        road_stone(pixels, (left, starts[i + 1] - 2 if i < 2 else 15, 4, 6), rng.choice(ROAD_STONE), dark)


def road_upper_course(pixels, kind, rng, dark):
    if kind == 2:
        road_patched_course(pixels, rng, dark)
        return

    split = rng.randint(7, 10) if kind in (1, 4) else 6 if kind == 5 else None
    if split is None:
        road_stone(pixels, (1, 15, 0, 6), rng.choice(ROAD_STONE), dark)
        return

    road_stone(pixels, (1, split - 1, 0, 6), rng.choice(ROAD_STONE), dark)
    road_stone(pixels, (split + 1, 15, 0, 6), rng.choice(ROAD_STONE), dark)


def road_cell(seed, dark):
    # two courses a cell: rows 0-6 (joint on row 7), its joint at x 0 and its stones varying with
    # the cell's kind, and rows 8-14 (joint on row 15), whose stones cross the cell's edge
    rng = random.Random(700 + seed + int(dark * 100))
    image = blank_cell()
    pixels = image.load()
    fill(pixels, mixed(ROAD_JOINT, NIGHT, dark))

    kind = seed % 8
    road_upper_course(pixels, kind, rng, dark)
    split = rng.randint(6, 10)
    road_stone(pixels, (0, split - 1, 8, 14), ROAD_STONE[1], dark)
    road_stone(pixels, (split + 1, 15, 8, 14), ROAD_STONE[1], dark)

    if kind == 7:
        # a weep hole with its wet streak
        for y in range(3, 6):
            pixels[7, y] = (10, 20, 24)
            pixels[8, y] = (10, 20, 24)

        for y in range(6, 15):
            pixels[8, y] = mixed(pixels[8, y], (30, 60, 62), 0.55)

    if kind == 4:
        x = rng.randint(3, 11)
        pixels[x, 9] = LICHEN[1]
        pixels[x + 1, 9] = LICHEN[0]
        pixels[x + 1, 10] = LICHEN[0]

    if kind == 1:
        x = rng.randint(2, 12)
        pixels[x, 7] = MOSS[0]
        pixels[x + 1, 7] = MOSS[1]
        pixels[x + 1, 8] = MOSS[0]

    return image
