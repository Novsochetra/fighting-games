"""What the Yard's floor shows as it gives way under the heroes, built from the Yard's own ground
(block-tpYard.png, cap-tpYard.png) and roots, as Bokor's and Banteay Srei's falls are drawn:
the hole it leaves (fall-hole.png), the broken sides of the shaft under it (fall-hole-shaft.png),
and its pieces tumbling past in the shaft (fall-debris.png). Run chatgpt_yard.py first:
`python3 yard_fall.py`.
"""
from random import Random

from PIL import Image

from chatgpt_tiles import CLEAR, OUT

HOLE = (96, 64)
SIDE_STRIP = (96, 16)
DEBRIS = (384, 300)
# the broken edge stands this far in from each side, a few pixels more or less a course
EDGE = 10
RAGGED = 5
COURSE = 4
DEEP = (16, 12, 14, 255)
MOUTH = (44, 30, 30, 255)
FACE = 0.55


def picture(name):
    return Image.open(OUT / f'{name}.png').convert('RGBA')


def wall(size, capped):
    block, cap = picture('block-tpYard'), picture('cap-tpYard')
    out = Image.new('RGBA', size)
    for y in range(0, size[1], block.height):
        for x in range(0, size[0], block.width):
            out.paste(block, (x, y))

    if capped:
        middle = cap.crop((0, 0, cap.width - 26, cap.height))
        for x in range(0, size[0], middle.width):
            out.paste(middle, (x, 0))

    return out


def broken_sides(height, seed):
    # they step a course at a time, as the bricks they broke between do
    random = Random(seed)
    sides = []
    for top in range(0, height, COURSE):
        left = EDGE + random.randrange(RAGGED) - (3 if top < 8 else 0)
        right = HOLE[0] - EDGE - random.randrange(RAGGED) + (3 if top < 8 else 0)
        sides += [(left, right)] * COURSE

    return sides[:height]


def darker(colour, share):
    red, green, blue, alpha = colour

    return round(red * share), round(green * share), round(blue * share), alpha


def dark(y, height):
    share = min(1, y / height * 1.6)

    return tuple(round(mouth + (deep - mouth) * share) for mouth, deep in zip(MOUTH, DEEP))


def carved(out, sides):
    for y, (left, right) in enumerate(sides):
        for x in range(left, right):
            out.putpixel((x, y), dark(y, len(sides)))

        for x in (left - 1, right):
            out.putpixel((x, y), darker(out.getpixel((x, y)), FACE))

    return out


def with_roots(out, sides):
    for name, x in (('roots-m', 4), ('roots-m', 62)):
        roots = picture(f'dress/{name}')
        shaded = Image.blend(roots, Image.new('RGBA', roots.size, DEEP), 0.45)
        shaded.putalpha(roots.getchannel('A'))
        out.alpha_composite(shaded, (x, 6))

    return out


def hole():
    sides = broken_sides(HOLE[1], seed=15)

    return with_roots(carved(wall(HOLE, capped=True), sides), sides)


def side_strip():
    # it repeats down the shaft, so its sides step the same at its top and its foot
    sides = broken_sides(SIDE_STRIP[1], seed=16)
    sides[-COURSE:] = [sides[0]] * COURSE
    strip = carved(wall(SIDE_STRIP, capped=False), sides)
    for y, (left, right) in enumerate(sides):
        for x in range(left, right):
            strip.putpixel((x, y), DEEP)

    return strip


# a piece is cut from inside one stone, so no joint crosses it: [left, top, right, bottom] in the
# Yard's wall with its cap, a slab over its brick, a brick alone and the slab alone
STONES = [(3, 0, 21, 15), (27, 0, 43, 8), (11, 18, 29, 31), (19, 34, 35, 46), (51, 3, 62, 14)]
# how deep each run of a side breaks in, a run at a time
BITES = (0, 0, 1, 1, 2)
RUN = 4
OUTLINE = (30, 23, 27, 255)


def bitten(stone, random):
    # a stone broken off a floor has no straight side and no square corner left
    width, height = stone.size
    sides = [
        (width, lambda along, depth: (along, depth)),
        (width, lambda along, depth: (along, height - 1 - depth)),
        (height, lambda along, depth: (depth, along)),
        (height, lambda along, depth: (width - 1 - depth, along)),
    ]
    for length, place in sides:
        for start in range(0, length, RUN):
            depth = random.choice(BITES)
            for along in range(start, min(start + RUN, length)):
                for into in range(depth):
                    stone.putpixel(place(along, into), CLEAR)

    for x, y in ((0, 0), (width - 1, 0), (0, height - 1), (width - 1, height - 1)):
        stone.putpixel((x, y), CLEAR)

    return stone


def outlined(stone):
    solid = lambda x, y: 0 <= x < stone.width and 0 <= y < stone.height and stone.getpixel((x, y))[3]
    out = stone.copy()
    for y in range(stone.height):
        for x in range(stone.width):
            beside = ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1))
            if solid(x, y) and not all(solid(*place) for place in beside):
                out.putpixel((x, y), OUTLINE)

    return out.crop(out.getbbox())


def floor_stones():
    random = Random(18)
    floor = wall((64, 48), capped=True)

    return [outlined(bitten(floor.crop(box), random)) for box in STONES]


def debris():
    random = Random(17)
    out = Image.new('RGBA', DEBRIS, CLEAR)
    bits = floor_stones()
    for index in range(14):
        bit = bits[index % len(bits)]
        x, y = random.randrange(DEBRIS[0] - bit.width), random.randrange(DEBRIS[1] - bit.height)
        out.alpha_composite(bit, (x, y))

    for _ in range(40):
        x, y = random.randrange(DEBRIS[0] - 2), random.randrange(DEBRIS[1] - 2)
        out.paste((150, 122, 92, 255), (x, y, x + 1 + random.randrange(2), y + 1))

    return out


def main():
    for name, art in (('fall-hole', hole()), ('fall-hole-shaft', side_strip()), ('fall-debris', debris())):
        art.save(OUT / f'{name}.png')
        print(name, art.size)


if __name__ == '__main__':
    main()
