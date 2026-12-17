"""Ta Prohm's Root Tunnels, cut from ../chatgpt/chatgpt-tunnels.png: grey-green sandstone under worn
floor slabs, the plants and roots on them, and the hall's back wall, built from the same stones
round a carved bay of back-niches.png. `python3 chatgpt_tunnels.py`.
"""
from PIL import Image

from chatgpt_tiles import COURSE, OUT, Sheet, block, ground, open_picture, save, without_magenta

STONES = {
    'tan': (10, 17, 32, 31),
    'grey': (33, 17, 55, 31),
    'worn': (56, 17, 79, 31),
    'moss': (80, 17, 102, 31),
    'chip': (103, 17, 126, 31),
    'light': (23, 32, 45, 46),
    'drip': (46, 32, 69, 46),
    'split': (70, 32, 93, 46),
    'damp': (94, 32, 116, 46),
    'long': (117, 32, 142, 46),
    'flat': (10, 47, 32, 61),
    'green': (33, 47, 56, 61),
    'edge': (57, 47, 80, 61),
    'slate': (81, 47, 103, 61),
    'pale': (104, 47, 126, 61),
    'dark': (45, 62, 68, 76),
    'sand': (69, 62, 91, 76),
    'smoke': (92, 62, 116, 76),
}
COURSES = [
    (0, ['tan', 'slate', 'worn', 'green', 'light', 'smoke']),
    (8, ['moss', 'pale', 'drip', 'flat', 'dark', 'long']),
    (16, ['edge', 'grey', 'sand', 'damp', 'chip', 'green']),
    (8, ['smoke', 'light', 'moss', 'split', 'slate', 'tan']),
]
SLABS = [(164, 199), (200, 230), (232, 262), (263, 294)]
SLAB_ROWS = (17, 19, 21, 22, 23, 25, 26, 27)
PIECES = {
    'tun-moss': (147, 85, 176, 92),
    'tun-mushrooms': (193, 77, 223, 92),
    'tun-fern': (239, 73, 295, 92),
    'tun-roots-m': (94, 105, 132, 140),
    'tun-roots-l': (170, 105, 282, 145),
}

# the hall's back wall: as wide as the hall, and from its floor to past the ceiling's underside
HALL = (224, 184)
HALL_SHADE = (30, 42, 60)
# two pillars and the apsara between them, in back-niches.png
BAY = (21, 40, 84, 122)
BAY_AT = (88, 70)
HALL_ROOTS = [('tun-roots-m', 34, 10), ('tun-roots-l', 130, 6)]


def graded(red, green, blue):
    colour = without_magenta(red, green, blue)

    # underground the stones are cooler than the yard's
    cool = (58, 84, 78)
    share = 0.24

    return tuple(round((1 - share) * one + share * other) for one, other in zip(colour, cool))


def slab_colours(red, green, blue):
    # the walk line keeps its light, or the floor sinks into the wall behind it
    return tuple(min(255, round(channel * 1.1)) for channel in without_magenta(red, green, blue))


def shaded(piece, share):
    over = Image.new('RGBA', piece.size, (*HALL_SHADE, 255))
    dark = Image.blend(piece, over, share)
    dark.putalpha(piece.getchannel('A'))

    return dark


def hall(sheet, picture):
    wall = block(sheet)
    out = Image.new('RGBA', HALL)
    for x in range(0, HALL[0], wall.width):
        for y in range(HALL[1] % COURSE - COURSE, HALL[1], wall.height):
            out.paste(wall, (x, y))

    out = shaded(out, 0.66)
    out.paste(Image.open(OUT / 'back-niches.png').convert('RGBA').crop(BAY), BAY_AT)

    for name, x, y in HALL_ROOTS:
        roots = shaded(picture.crop(PIECES[name]), 0.5)
        out.paste(roots, (x, y), roots)

    return out


def main():
    picture = open_picture('chatgpt-tunnels', graded)
    sheet = Sheet(
        picture=picture,
        outline=(24, 26, 34),
        mortar=(34, 40, 46),
        shade=HALL_SHADE,
        stone_width=24,
        stones=STONES,
        courses=COURSES,
        slab_width=32,
        slabs=SLABS,
        slab_rows=SLAB_ROWS,
        ends_from=SLABS[1],
        slab_picture=open_picture('chatgpt-tunnels', slab_colours),
    )

    save({
        **ground('tpTunnel', sheet, picture.crop(PIECES['tun-roots-l']).crop((0, 0, 114, 40))),
        **{f'dress/{name}': picture.crop(box) for name, box in PIECES.items()},
        'back-hall': hall(sheet, picture),
    })


if __name__ == '__main__':
    main()
