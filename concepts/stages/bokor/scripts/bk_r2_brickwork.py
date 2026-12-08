"""Round 2's built pieces, drawn pixel by pixel for bk_r2_pieces.py, which writes them: the fall
hole's ragged rim, the roof's brick well, a chimney's plinth, and the goods lift's opening in the
roof (its shaft and its stone curb).
"""
import math
import random

from PIL import Image



def colour(code):
    code = code.lstrip('#')

    return tuple(int(code[i:i + 2], 16) for i in (0, 2, 4))


def mixed(first, second, share):
    return tuple(round(first[i] + (second[i] - first[i]) * share) for i in range(3))


NIGHT = colour('#16272e')
MOON_RIM = colour('#bccac6')
PAVING = [colour('#cdd6c4'), colour('#2f4c55'), colour('#aebbaa')]
TIMBER = [colour('#2e2622'), colour('#4a3a30'), colour('#6b5442'), colour('#8d7458')]
BRICK = [colour('#6e3526'), colour('#94482c'), colour('#4a2620')]
MORTAR = colour('#2b4146')
CURB = [colour('#97a8a8'), colour('#56686e')]


def clear(width, height):
    return Image.new('RGBA', (width, height), (0, 0, 0, 0))


def draw_paving(paint, width, side, rng):
    # broken paving reaching in from the side, thinning toward its broken end
    reach = rng.randint(10, 14)
    for k in range(reach + 6):
        x = k if side == 0 else width - 1 - k
        thick = 6 if k < reach - 4 else max(1, 6 - (k - (reach - 4)) * 2 + rng.randint(-1, 1))
        if k > reach and rng.random() < 0.4:
            continue

        for y in range(thick):
            shade = PAVING[0] if y == 0 else (PAVING[1] if ((k // 4) + (y // 3)) % 2 == 0 and y < 5 else PAVING[2])
            if y == thick - 1:
                shade = colour('#6d7f78')

            paint(x, y, shade)


def draw_joists(paint, width, side, rng):
    for top, length in ((7, rng.randint(14, 20)), (16, rng.randint(8, 13))):
        for k in range(length):
            x = k if side == 0 else width - 1 - k
            for y in range(5):
                # the splintered end
                if k > length - 3 and (y + k) % 2 == 0:
                    continue

                shade = TIMBER[3] if y == 0 else (TIMBER[0] if y == 4 else (TIMBER[1] if (k + y) % 5 else TIMBER[2]))
                paint(x, top + y, shade)


def draw_laths(paint, width, side, rng):
    for k in range(5):
        x = (6 + k * 3) if side == 0 else width - 1 - (6 + k * 3)
        for y in range(rng.randint(3, 9)):
            paint(x, 12 + y, colour('#aebbaa') if y % 2 else colour('#8fa094'))


def draw_torn_masonry(paint, width, height, side, rng):
    for k in range(8):
        x = k if side == 0 else width - 1 - k
        for y in range(22, height):
            if k < 3 + int(2 * math.sin(y * 0.9 + side)) + rng.randint(0, 1):
                paint(x, y, colour('#6e3526') if (y // 3 + k // 4) % 2 else colour('#4a2620'))


def fall_hole_rim(width=96, height=40, seed=4):
    rng = random.Random(seed)
    image = clear(width, height)
    pixels = image.load()

    def paint(x, y, shade):
        if 0 <= x < width and 0 <= y < height:
            pixels[x, y] = shade + (255,)

    for side in (0, 1):
        draw_paving(paint, width, side, rng)
        draw_joists(paint, width, side, rng)
        draw_laths(paint, width, side, rng)
        draw_torn_masonry(paint, width, height, side, rng)

    return image


def well_pixel(x, y, width, height):
    inside = 4 <= x < width - 4
    course = (y - 3) // 3
    mortar = ((y - 3) % 3 == 2) or ((x + (3 if course % 2 else 0)) % 7 == 6)
    shade = MORTAR if mortar else BRICK[(x // 7 + course) % 2]
    if not inside:
        return mixed(shade, NIGHT, 0.15 if x < 4 else 0.4)

    # the back wall, darker, lit from the attic below
    shade = mixed(shade, NIGHT, 0.55)
    glow = max(0, (y - 8) / (height - 9))

    return mixed(shade, colour('#f4b24a'), 0.42 * glow * (1 - abs((x - width / 2) / (width / 2)) ** 2))


def well(width=56, height=22):
    image = clear(width, height)
    pixels = image.load()
    for y in range(height):
        for x in range(width):
            if y >= 3:
                pixels[x, y] = well_pixel(x, y, width, height) + (255,)
            elif not 4 <= x < width - 4:
                pixels[x, y] = (CURB[0] if y == 0 else CURB[1]) + (255,)

    # slates and the broken skylight's frame on its floor
    for x in range(8, width - 8, 9):
        pixels[x, height - 2] = colour('#3f5b5f') + (255,)
        pixels[x + 1, height - 2] = colour('#5f7f7f') + (255,)
        pixels[x + 1, height - 3] = colour('#2b4146') + (255,)

    return image


def plinth_pixel(x, y, width, height):
    if y < 3:
        return colour('#b8603a') if y == 0 else (colour('#94482c') if (x // 5) % 2 else colour('#6e3526'))

    if y < 5:
        return colour('#aebbaa') if y == 3 else colour('#6d7f78')

    course = (y - 5) // 3
    mortar = ((y - 5) % 3 == 2) or ((x + (3 if course % 2 else 0)) % 7 == 6)
    shade = MORTAR if mortar else BRICK[(x // 7 + course) % 2]
    if x < 2:
        shade = mixed(shade, MOON_RIM, 0.45)

    if x > width - 4:
        shade = mixed(shade, NIGHT, 0.45)

    # lead flashing at its foot
    if y > height - 4:
        shade = mixed(shade, colour('#56686e'), 0.6)

    return shade


def plinth(width=28, height=34):
    # a tile cap, a plaster band, then brick with the moon's rim on its left edge
    image = clear(width, height)
    pixels = image.load()
    for y in range(height):
        for x in range(width):
            pixels[x, y] = plinth_pixel(x, y, width, height) + (255,)

    for x in (6, 7, 15, 21):
        pixels[x, height - 5] = colour('#356052') + (255,)

    return image


def lift_shaft(width=104, height=64):
    image = clear(width, height)
    pixels = image.load()
    for y in range(height):
        for x in range(width):
            course = y // 4
            mortar = (y % 4 == 3) or ((x + (4 if course % 2 else 0)) % 8 == 7)
            shade = (34, 28, 38) if mortar else [(89, 55, 54), (72, 46, 49), (96, 62, 58)][(x // 8 + course) % 3]
            if 8 <= x < width - 8:
                shade = mixed(shade, (14, 24, 28), 0.62 + 0.2 * y / height)
            elif x < 8:
                shade = mixed(shade, MOON_RIM, 0.12)
            else:
                shade = mixed(shade, (14, 24, 28), 0.35)

            pixels[x, y] = shade + (255,)

    # the two guide rails
    for y in range(height):
        for x in (10, 11, width - 12, width - 11):
            pixels[x, y] = (colour('#3f5b5f') if x in (10, width - 12) else colour('#1c2c30')) + (255,)

    return image


def lift_curb(width=112, height=8):
    image = clear(width, height)
    pixels = image.load()
    for side in (0, 1):
        for k in range(8):
            x = k if side == 0 else width - 1 - k
            for y in range(height):
                shade = MOON_RIM if y == 0 else (CURB[0] if y < 3 else CURB[1])
                if k in (0, 7) or y == height - 1:
                    shade = colour('#3b4b52')

                pixels[x, y] = shade + (255,)

    return image
