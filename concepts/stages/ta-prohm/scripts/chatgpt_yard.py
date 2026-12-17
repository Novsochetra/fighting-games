"""Ta Prohm's Temple Yard ground, cut from ../chatgpt/chatgpt-yard.png: red bricks under sandstone
slabs, and the grass and roots that dress them. `python3 chatgpt_yard.py`.
"""
from colorsys import hsv_to_rgb, rgb_to_hsv

from PIL import Image

from chatgpt_tiles import CLEAR, Sheet, ground, open_picture, save

# Pixelize kept a purple between the outline and the magenta
PURPLE = (50, 18, 44)
OUTLINE = (30, 23, 27)
MORTAR = (64, 32, 35)

STONES = {
    'plain': (38, 27, 54, 42),
    'wide': (26, 43, 46, 57),
    'cracked': (47, 43, 69, 57),
    'low': (38, 58, 54, 71),
    'bar': (212, 30, 233, 43),
    'moss': (188, 30, 211, 43),
}
COURSES = [
    (0, ['wide', 'bar', 'plain', 'cracked']),
    (8, ['low', 'wide', 'moss', 'bar']),
    (16, ['bar', 'plain', 'cracked', 'wide']),
    (8, ['cracked', 'bar', 'low', 'plain']),
]
# the sandstone slabs over the bar: the first once with its crack and once without
SLABS = [(188, 211), (189, 201), (235, 254), (212, 232)]
SLAB_ROWS = (21, 22, 23, 24, 26, 27, 28, 29)
# roots between the gaps the painter left in the strip
ROOT_TOP, ROOT_FOOT = 105, 130
ROOTS = {'roots-m': (138, 182), 'roots-l': (183, 257)}
# the grass strip's rows, and how many of them its mat fills
GRASS_TOP, GRASS_FOOT, GRASS_MAT = 97, 126, 16


def graded(red, green, blue):
    """The picture's colours, calmed to the yard's late light: its red and its lime outshone the fighters."""
    if (red, green, blue) in (OUTLINE, MORTAR):
        return red, green, blue

    if (red, green, blue) == PURPLE:
        return OUTLINE

    hue, saturation, value = rgb_to_hsv(red / 255, green / 255, blue / 255)
    if 0.14 < hue < 0.45 and saturation > 0.4:
        hue, saturation, value = hue * 0.97, saturation * 0.72, value * 0.8
    elif (hue < 0.075 or hue > 0.95) and saturation > 0.4:
        saturation, value = saturation * 0.85, value * 0.8
    else:
        saturation, value = saturation * 0.85, value * 0.96

    return tuple(round(channel * 255) for channel in hsv_to_rgb(hue, saturation, value))


def without_moss(face):
    # a blade of moss in a brick that repeats along the wall reads as a pattern
    face.putdata([
        (*MORTAR, 255) if green > red else (red, green, blue, alpha)
        for red, green, blue, alpha in face.get_flattened_data()
    ])

    return face


def joined(picture, spans):
    out = Image.new('RGBA', (sum(right - left for left, right in spans), GRASS_FOOT - GRASS_TOP))

    x = 0
    for left, right in spans:
        out.paste(picture.crop((left, GRASS_TOP, right, GRASS_FOOT)), (x, 0))
        x += right - left

    return out


def greenery(picture, spans):
    grass = joined(picture, spans)

    # the painter laid the strip on stones: past its mat only the blades that hang on it stay
    for y in range(GRASS_MAT, grass.height):
        for x in range(grass.width):
            red, green, _, _ = grass.getpixel((x, y))
            if green <= red + 8 or grass.getpixel((x, y - 1))[3] == 0:
                grass.putpixel((x, y), CLEAR)

    return without_specks(grass)


def touching_groups(piece):
    solid = {(x, y) for x in range(piece.width) for y in range(piece.height) if piece.getpixel((x, y))[3]}
    groups = []
    while solid:
        group, edge = set(), [solid.pop()]
        while edge:
            x, y = edge.pop()
            group.add((x, y))

            near = {(x + i, y + j) for i in (-1, 0, 1) for j in (-1, 0, 1)} & solid
            solid -= near
            edge.extend(near)

        groups.append(group)

    return groups


def without_specks(piece):
    # a cut through a strip can leave a pixel or two of the next tuft in the air
    *specks, _ = sorted(touching_groups(piece), key=len)
    for speck in specks:
        for place in speck:
            piece.putpixel(place, CLEAR)

    return piece.crop(piece.getbbox())


def root(picture, left, right):
    return without_specks(picture.crop((left, ROOT_TOP, right, ROOT_FOOT)))


def main():
    picture = open_picture('chatgpt-yard', graded)
    sheet = Sheet(
        picture=picture,
        outline=OUTLINE,
        mortar=MORTAR,
        shade=(58, 72, 92),
        stone_width=24,
        stones=STONES,
        courses=COURSES,
        slab_width=24,
        slabs=SLABS,
        slab_rows=SLAB_ROWS,
        ends_from=SLABS[0],
        finish=without_moss,
    )

    save({
        **ground('tpYard', sheet, picture.crop((138, ROOT_TOP, 257, ROOT_FOOT))),
        'dress/grass-long': greenery(picture, [(6, 70), (100, 129)]),
        'dress/grass-short': greenery(picture, [(6, 34), (118, 129)]),
        'dress/grass-plain': greenery(picture, [(6, 11), (36, 66), (121, 129)]),
        **{f'dress/{name}': root(picture, *span) for name, span in ROOTS.items()},
    })


if __name__ == '__main__':
    main()
