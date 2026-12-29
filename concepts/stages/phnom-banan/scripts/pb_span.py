"""The Sangker bridge's sagging span, in the lake's plank frames (66 x 87, its walk on row 8): a length
of the bridge's own bamboo hung between two trestles on ropes. Whole, giving way, and torn in two."""
import math

from PIL import Image

from pb_art import BACKDROPS

SHEET = BACKDROPS.parents[1] / 'sprites/lake/pb-span.png'
WIDTH, HEIGHT, WALK, LENGTH = 66, 87, 8, 64
# the kit's own thin deck
DECK = (0, 144, 64, 152)
LIGHT, ROPE, DARK, INK = ((214, 168, 98), (158, 108, 64), (104, 70, 50), (52, 38, 40))
KNOT = (236, 208, 140)
# where a plank has gone, [column, width]
GONE = ((18, 3), (43, 2))


def blank():
    return Image.new('RGBA', (WIDTH, HEIGHT), (0, 0, 0, 0))


def deck():
    """The boards over their poles, two of them gone, so it looks as weak as it is."""
    kit = Image.open(BACKDROPS / 'kit-pb-bridge.png').convert('RGBA')
    out = Image.new('RGBA', (LENGTH, 13), (0, 0, 0, 0))
    out.alpha_composite(kit.crop(DECK), (0, 0))
    for x in range(LENGTH):
        joint = x % 21 in (0, 1)
        for y, colour in enumerate((LIGHT, ROPE, INK)):
            out.putpixel((x, 8 + y), (*(DARK if joint and y < 2 else colour), 255))
    for left, width in GONE:
        for x in range(left, left + width):
            for y in range(1, 7):
                out.putpixel((x, y), (*(DARK if y < 5 else INK), 255))

    return out


def rope(picture, depth, top=12):
    """The rope the span hangs on, slack under it, with a tie up to the poles every few steps."""
    for x in range(LENGTH):
        dip = round(depth * math.sin(math.pi * (x + 0.5) / LENGTH))
        y = WALK + top + dip
        if x % 13 == 6:
            for row in range(WALK + top - 1, y):
                picture.putpixel((x + 1, row), (*(ROPE if row % 3 else LIGHT), 255))
        for row, colour in enumerate((LIGHT if x % 4 < 2 else ROPE, ROPE, INK)):
            picture.putpixel((x + 1, y + row), (*colour, 255))
    for x in (1, 2, LENGTH - 1, LENGTH):
        for row in range(WALK + 1, WALK + top + 3):
            picture.putpixel((x, row), (*(KNOT if row % 3 == 0 else ROPE), 255))


def straws(picture, places):
    for x, y, long in places:
        for row in range(long):
            picture.putpixel((x + row // 3, y + row), (*(KNOT if row < 2 else ROPE), 255))


def whole():
    out = blank()
    rope(out, 8)
    out.alpha_composite(deck(), (1, WALK))
    straws(out, ((20, WALK + 12, 6), (45, WALK + 12, 9)))

    return out


def shaking():
    out = blank()
    rope(out, 11)
    boards = deck()
    for x in range(LENGTH):
        sag = round(3 * math.sin(math.pi * (x + 0.5) / LENGTH))
        out.alpha_composite(boards.crop((x, 0, x + 1, 13)), (x + 1, WALK + sag))
    straws(out, ((20, WALK + 15, 8), (32, WALK + 16, 5), (45, WALK + 15, 10)))
    for x, y in ((12, 34), (25, 40), (37, 36), (52, 43)):
        out.putpixel((x, y), (*KNOT, 255))
        out.putpixel((x, y + 1), (*DARK, 255))

    return out


def torn():
    """Its two halves let go of each other and hang from their own ends, a board loose between."""
    out = blank()
    boards = deck()
    turn = Image.Resampling.NEAREST
    left = boards.crop((0, 0, 28, 13)).rotate(-52, resample=turn, expand=True)
    right = boards.crop((36, 0, 64, 13)).rotate(52, resample=turn, expand=True)
    out.alpha_composite(left, (0, WALK))
    out.alpha_composite(right, (WIDTH - right.width, WALK))
    out.alpha_composite(boards.crop((28, 0, 36, 7)).rotate(24, resample=turn, expand=True), (29, 46))
    straws(out, ((23, 31, 16), (41, 31, 13)))

    return out


def build():
    sheet = Image.new('RGBA', (WIDTH * 3, HEIGHT), (0, 0, 0, 0))
    for i, frame in enumerate((whole(), shaking(), torn())):
        sheet.alpha_composite(frame, (i * WIDTH, 0))
    sheet.save(SHEET, optimize=True)
    print(SHEET.name, sheet.size, len(sheet.getcolors(4096)))


if __name__ == '__main__':
    build()
