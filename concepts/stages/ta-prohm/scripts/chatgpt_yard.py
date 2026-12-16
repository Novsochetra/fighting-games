"""Ta Prohm's Temple Yard ground, cut from one ChatGPT picture cleaned with Pixelize.

The picture (../chatgpt/chatgpt-yard.png) holds its own pixels 4 x 4. This writes the yard's block
tile (its red bricks in a running bond), the cap over it (its sandstone slabs), the old-layout kit
the rides still read, and the grass and roots that dress it. Needs only Pillow:
`python3 chatgpt_yard.py`.
"""
from colorsys import hsv_to_rgb, rgb_to_hsv
from pathlib import Path

from PIL import Image

HERE = Path(__file__).resolve().parent
PICTURE = HERE.parent / 'chatgpt' / 'chatgpt-yard.png'
OUT = HERE.parents[3] / 'apps/web/games/steel-and-dust/assets/backdrops/ta-prohm'
SCALE = 4
MAGENTA = (251, 3, 249)
# Pixelize kept a purple between the outline and the magenta
PURPLE = (50, 18, 44)
OUTLINE = (30, 23, 27)
MORTAR = (64, 32, 35)
SHADE = (58, 72, 92)
CLEAR = (0, 0, 0, 0)

BRICK_W, COURSE = 24, 16
WALL = (96, 64)
CAP_MIDDLE, CAP_H = 96, 8
CELL, TILE = 8, 16

# the faces of the picture's bricks: left, top, right and bottom, the last two past the face
BRICKS = {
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
    hue, saturation, value = rgb_to_hsv(red / 255, green / 255, blue / 255)
    if 0.14 < hue < 0.45 and saturation > 0.4:
        hue, saturation, value = hue * 0.97, saturation * 0.72, value * 0.8
    elif (hue < 0.075 or hue > 0.95) and saturation > 0.4:
        saturation, value = saturation * 0.85, value * 0.8
    else:
        saturation, value = saturation * 0.85, value * 0.96

    return tuple(round(channel * 255) for channel in hsv_to_rgb(hue, saturation, value))


def open_picture():
    picture = Image.open(PICTURE).convert('RGB')
    size = (picture.width // SCALE, picture.height // SCALE)
    small = picture.resize(size, Image.NEAREST).convert('RGBA')

    swaps = {MAGENTA: CLEAR, PURPLE: (*OUTLINE, 255)}
    kept = (OUTLINE, MORTAR)
    small.putdata([
        swaps.get(pixel[:3]) or (pixel if pixel[:3] in kept else (*graded(*pixel[:3]), 255))
        for pixel in small.get_flattened_data()
    ])

    return small


def kept_lines(size, wanted):
    # scaling would blur the pixels, so a face gives up or repeats lines of its middle instead
    head, tail = (wanted + 1) // 2, wanted // 2

    return [*range(head), *range(size - tail, size)]


def fitted(piece, width, height):
    columns, rows = kept_lines(piece.width, width), kept_lines(piece.height, height)
    out = Image.new('RGBA', (width, height))
    out.putdata([piece.getpixel((x, y)) for y in rows for x in columns])

    return out


def without_moss(face):
    # a blade of moss in a brick that repeats along the wall reads as a pattern
    face.putdata([
        (*MORTAR, 255) if green > red else (red, green, blue, alpha)
        for red, green, blue, alpha in face.get_flattened_data()
    ])

    return face


def brick(picture, name):
    face = without_moss(fitted(picture.crop(BRICKS[name]), BRICK_W - 1, COURSE - 1))

    right, foot = face.width - 1, face.height - 1
    for corner in [(0, 0), (right, 0), (0, foot), (right, foot)]:
        face.putpixel(corner, (*MORTAR, 255))

    return face


def wall(picture):
    tile = Image.new('RGBA', WALL, (*MORTAR, 255))
    for course, (shift, names) in enumerate(COURSES):
        for index, name in enumerate(names):
            left = shift + index * BRICK_W + 1
            for x in (left, left - WALL[0]):
                tile.paste(brick(picture, name), (x, course * COURSE + 1))

    return tile


def slab(picture, left, right, width):
    strip = Image.new('RGBA', (right - left, CAP_H))
    for y, row in enumerate(SLAB_ROWS):
        strip.paste(picture.crop((left, row, right, row + 1)), (0, y))

    return fitted(strip, width, CAP_H)


def outline(piece, box):
    piece.paste((*OUTLINE, 255), box)


def cap_middle(picture):
    middle = Image.new('RGBA', (CAP_MIDDLE, CAP_H))
    for index, (left, right) in enumerate(SLABS):
        x = index * BRICK_W
        outline(middle, (x, 0, x + 1, CAP_H))
        middle.paste(slab(picture, left, right, BRICK_W - 1), (x + 1, 0))

    outline(middle, (0, 0, CAP_MIDDLE, 1))
    outline(middle, (0, CAP_H - 1, CAP_MIDDLE, CAP_H))

    return middle


def cap_end(picture, width, *, left=False, right=False):
    end = slab(picture, *SLABS[0], width)
    outline(end, (0, 0, width, 1))
    outline(end, (0, CAP_H - 1, width, CAP_H))

    for is_open, x in [(left, 0), (right, width - 1)]:
        if is_open:
            outline(end, (x, 1, x + 1, CAP_H))
            end.putpixel((x, 0), CLEAR)

    return end


def cap(picture):
    # block-cap.js reads the ends in this order, the last two a column wider
    pieces = [
        cap_middle(picture),
        cap_end(picture, CELL, left=True),
        cap_end(picture, CELL + 1, right=True),
        cap_end(picture, CELL + 1, left=True, right=True),
    ]
    out = Image.new('RGBA', (sum(piece.width for piece in pieces), CAP_H))

    x = 0
    for piece in pieces:
        out.paste(piece, (x, 0))
        x += piece.width

    return out


def wrapped(tile, x, y, width=TILE, height=TILE):
    out = Image.new('RGBA', (width, height))
    out.putdata([
        tile.getpixel(((x + i) % tile.width, (y + j) % tile.height))
        for j in range(height)
        for i in range(width)
    ])

    return out


def capped(cell, top, x, *, left, right):
    cell.paste(wrapped(top.crop((0, 0, CAP_MIDDLE, CAP_H)), x, 0, TILE, CAP_H), (0, 0))

    if left:
        cell.paste(top.crop((CAP_MIDDLE, 0, CAP_MIDDLE + CELL, CAP_H)), (0, 0))

    if right:
        first = CAP_MIDDLE + CELL + 1
        cell.paste(top.crop((first, 0, first + CELL, CAP_H)), (CELL, 0))


def bordered(cell, first, *, left, right, under):
    sides = [
        (left, (0, first, 1, TILE)),
        (right, (TILE - 1, first, TILE, TILE)),
        (under, (0, TILE - 1, TILE, TILE)),
    ]
    for is_open, box in sides:
        if is_open:
            outline(cell, box)


def kit_cell(block, column, *, y=0, top=None, left=False, right=False, under=False):
    cell = wrapped(block, column * TILE, y)
    if top:
        capped(cell, top, column * TILE, left=left, right=right)

    bordered(cell, CAP_H if top else 0, left=left, right=right, under=under)

    return cell


def half_cell(block, column, top):
    cell = kit_cell(block, column, top=top)
    cell.paste(CLEAR, (0, CAP_H, TILE, TILE))

    return cell


def back_cell(block, column):
    cell = kit_cell(block, column, y=COURSE)

    return Image.blend(cell, Image.new('RGBA', cell.size, (*SHADE, 255)), 0.55)


def edge_row(block, top):
    return [
        kit_cell(block, 0, top=top, left=True),
        kit_cell(block, 1, top=top, right=True),
        *[kit_cell(block, column, left=True) for column in (2, 3)],
        *[kit_cell(block, column, right=True) for column in (4, 5)],
        *[kit_cell(block, column, top=top) for column in (6, 7)],
    ]


def ledge_row(block, top):
    halves = [half_cell(block, column, top) for column in range(4)]
    ledges = [
        kit_cell(block, column, top=top, under=True, left=column == 4, right=column == 7)
        for column in range(4, 8)
    ]

    return halves + ledges


def old_kit(block, top, roots):
    """The cells of tile-cells.js, row by row, for the rides and walls that still read them."""
    columns = range(8)
    rows = [
        [kit_cell(block, column, top=top) for column in columns],
        [kit_cell(block, column) for column in columns],
        [kit_cell(block, column, y=COURSE * 2) for column in columns],
        edge_row(block, top),
        [kit_cell(block, column, under=True, left=column == 6, right=column == 7) for column in columns],
        [roots.crop((column * 14, 1, column * 14 + TILE, TILE + 1)) for column in columns],
        ledge_row(block, top),
        [back_cell(block, column) for column in columns],
    ]

    kit = Image.new('RGBA', (TILE * 8, TILE * 8))
    for row, cells in enumerate(rows):
        for column, cell in enumerate(cells):
            kit.paste(cell, (column * TILE, row * TILE))

    return kit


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
    picture = open_picture()
    block, top = wall(picture), cap(picture)
    roots = picture.crop((138, ROOT_TOP, 257, ROOT_FOOT))
    pieces = {
        'block-tpYard': block,
        'cap-tpYard': top,
        'kit-tpYard': old_kit(block, top, roots),
        'dress/grass-long': greenery(picture, [(6, 70), (100, 129)]),
        'dress/grass-short': greenery(picture, [(6, 34), (118, 129)]),
        'dress/grass-plain': greenery(picture, [(6, 11), (36, 66), (121, 129)]),
        **{f'dress/{name}': root(picture, *span) for name, span in ROOTS.items()},
    }

    for name, piece in pieces.items():
        piece.save(OUT / f'{name}.png')
        print(name, piece.size)


if __name__ == '__main__':
    main()
