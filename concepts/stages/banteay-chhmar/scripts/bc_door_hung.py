"""What is hung on the west gate and burns beside it: a marigold swag over the door, and the three
frames of the flame in the bowl on its plinth.
"""
from PIL import Image

OUTLINE, DEEP, ORANGE, GOLD, PALE = (86, 46, 32), (182, 82, 24), (234, 128, 28), (250, 184, 48), (255, 224, 112)
LEAF, LEAF_DARK = (96, 122, 62), (52, 78, 52)
# the swag's two loops, from the pilasters' heads to the knot over the door, and how deep each hangs
SWAGS = [((24, 73), (58, 72), 9), ((58, 72), (92, 73), 9)]
TASSELS = [(23, 75, 17), (93, 75, 17), (57, 74, 7)]
# the middle of the bowl's rim
BOWL = (90, 158)
FLAMES = [
    ['..p..', '..g..', '.gpg.', '.opo.', '.ogo.', '..d..'],
    ['.....', '.p...', '.gg..', '.opg.', '.ogo.', '..d..'],
    ['...p.', '..gg.', '..pg.', '.gpo.', '.ogo.', '..d..'],
]
FLAME_COLOURS = {'p': (255, 244, 190), 'g': (255, 196, 66), 'o': (240, 120, 30), 'd': (170, 66, 30)}


def blossom(picture, x, y, colour):
    for dx, dy, shade in ((0, -1, PALE if colour == GOLD else GOLD), (-1, 0, colour), (0, 0, colour),
                          (1, 0, DEEP), (0, 1, DEEP), (-1, 1, OUTLINE), (1, 1, OUTLINE), (0, 2, OUTLINE)):
        picture.putpixel((x + dx, y + dy), (*shade, 255))


def swag(picture, start, end, sag):
    (x0, y0), (x1, y1) = start, end
    steps = (x1 - x0) // 3
    for i in range(steps + 1):
        share = i / steps
        x = round(x0 + (x1 - x0) * share)
        y = round(y0 + (y1 - y0) * share + sag * 4 * share * (1 - share))
        if i % 3 == 1:
            picture.putpixel((x, y + 3), (*LEAF, 255))
            picture.putpixel((x + 1, y + 4), (*LEAF_DARK, 255))

        blossom(picture, x, y, GOLD if i % 2 else ORANGE)


def garland(door):
    for start, end, sag in SWAGS:
        swag(door, start, end, sag)

    for x, top, length in TASSELS:
        for i, y in enumerate(range(top, top + length, 3)):
            blossom(door, x, y, GOLD if i % 2 else ORANGE)

        door.putpixel((x, top + length + 1), (*LEAF, 255))
        door.putpixel((x, top + length + 2), (*LEAF_DARK, 255))

    return door


def flame(size):
    frames = []
    for rows in FLAMES:
        frame = Image.new('RGBA', size)
        for dy, row in enumerate(rows):
            for dx, mark in enumerate(row):
                if mark in FLAME_COLOURS:
                    frame.putpixel((BOWL[0] - 2 + dx, BOWL[1] - len(rows) + dy), (*FLAME_COLOURS[mark], 255))

        frames.append(frame)

    return frames
