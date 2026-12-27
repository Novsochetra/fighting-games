"""The works' own crates, out of the stack in the looters' painting: slats with their grain in a mitred frame and a
brace across, an iron on each corner with its rivet, lit at the right and shaded at the left, a few straws under the
foot; one whole and one broken for the road's rations, and one roped all round for what the camps pack. Used by
`pk_breakables.py`.
"""
from PIL import Image

from pk_props_lib import CLEAR, cut, ink, lightness, ramped, ringed

LOOTERS = 'pk-dress-looters-r2b'
SMALL, TALL = (21, 71, 41, 89), (18, 50, 39, 70)
LINE = ink('2c1a12')
WOOD = ('2c1a12', '45291a', '603a22', '7c4e2c', '986538', 'b37f49', 'cd9c5e', 'e4bd7c')
CORD = (ink('e6cc94'), ink('b8924e'), ink('6e4a2a'))
# an iron's light edge, its face, its shade and its rivet, rusty: a grey one looked green in this light
IRON = {'l': ink('b98f5c'), 'm': ink('7c5a3c'), 'd': ink('4e3729'), 'o': ink('efd6a0')}
CORNER = ('lllll', 'lomm.', 'lmd..', 'lm...', 'l....')
STRAW = [ink(code) for code in ('e6c67e', 'c49c52', '94713a')]
# each straw under the foot: where it begins from the crate's left side, its row from the ground, its length, the
# pixels after which it bends up, and its tone
STRAWS = ((-3, 0, 9, 9, 1), (3, 1, 5, 3, 2), (8, 0, 11, 7, 0), (16, 1, 8, 5, 1), (20, 0, 7, 4, 2), (-2, 1, 3, 1, 0))
# how many steps down the wood is by its place from the left, and up at the right
SHADE = ((0.16, 2), (0.42, 1))


def shaded(piece):
    """The painted crate is lit all over: here its left is in shade and its last board has the sun."""
    ramp = [ink(code) for code in WOOD]
    out = piece.copy()
    for y in range(piece.height):
        for x in range(piece.width):
            pixel = piece.getpixel((x, y))
            if pixel[3]:
                step = ramp.index(pixel)
                down = next((less for end, less in SHADE if x < piece.width * end), 0)
                up = 1 if x > piece.width - 4 and step > 3 else 0
                out.putpixel((x, y), ramp[max(0, min(len(ramp) - 1, step - down + up))])

    return out


def ironed(crate):
    """An iron over each corner, its light from the upper right as the wood's is."""
    out = crate.copy()
    for right in (False, True):
        for low in (False, True):
            for y, row in enumerate(CORNER):
                for x, letter in enumerate(row):
                    if letter != '.':
                        spot = (out.width - 1 - x if right else x, out.height - 1 - y if low else y)
                        dull = {'l': 'm', 'm': 'd'} if low or not right else {}
                        out.putpixel(spot, IRON[dull.get(letter, letter)])

    return out


def in_straw(piece):
    """A few straws it was packed in stick out under its foot."""
    out = Image.new('RGBA', (piece.width + 6, piece.height), CLEAR)
    out.alpha_composite(piece, (3, 0))
    for start, row, long, bend, tone in STRAWS:
        for step in range(long):
            spot = (start + 3 + step, out.height - 1 - row - (step >= bend))
            if 0 <= spot[0] < out.width:
                out.putpixel(spot, STRAW[tone])

    return out


def wood_of(box):
    return shaded(ramped(cut(LOOTERS, box), WOOD))


def framed_in(piece):
    """The outer line all round, under its foot too."""
    out = Image.new('RGBA', (piece.width, piece.height + 1), CLEAR)
    out.alpha_composite(piece, (0, 0))
    for x in range(piece.width):
        out.putpixel((x, piece.height), LINE)

    return ringed(out, LINE)


def crate():
    return in_straw(framed_in(ironed(wood_of(SMALL))))


def roped_crate():
    """Two cords down and two across, each with its shadow under it."""
    piece = wood_of(TALL)
    out = piece.copy()
    for x, y in ((x, y) for y in range(piece.height) for x in range(piece.width)):
        if x in (4, 15) or y in (4, 14):
            out.putpixel((x, y), CORD[(x + y) % 2])
        elif (x in (5, 16) or y in (5, 15)) and lightness(piece.getpixel((x, y))) > 60:
            out.putpixel((x, y), CORD[2])

    return framed_in(out)


def of_wood(piece):
    """The painter's orange and teal to the wood of these crates."""
    return ramped(piece, WOOD)


def broken_crate(slats):
    return in_straw(slats.transpose(Image.Transpose.FLIP_LEFT_RIGHT))
