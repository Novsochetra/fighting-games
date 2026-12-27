"""What is left of a pot of this road once it is struck: its own foot with a broken edge, and pieces of its own side
against it, no wider than the pot stood, as many stand on ledges. Used by `pk_breakables.py`.
"""
from PIL import Image, ImageDraw

from pk_breakables_ware import LINE
from pk_props_lib import CLEAR, ink, lightness, outlined, trimmed

# how far down each column of the broken edge is, and how high the foot stands at its highest
TEETH = (3, 1, 0, 0, 2, 4, 5, 3, 2, 2, 0, 1, 4, 5, 5, 3, 1, 0, 2, 3, 5, 4, 2, 1)
FOOT, INSIDE, EDGE = 10, ink('2f1b17'), ink('d59a64')
# two pieces of the side: their outline, and how they lie against the foot
PIECES = (((0, 5), (2, 0), (6, 1), (9, 5)), ((0, 1), (5, 0), (8, 3), (7, 5), (1, 5)))


def broken_edge(pot):
    """Its foot: the inside shows dark over the front's teeth, and the fresh clay is light along them."""
    top = pot.height - FOOT
    foot = pot.copy()
    foot.paste(CLEAR, (0, 0, pot.width, top))
    for x in range(pot.width):
        rim = top + TEETH[x % len(TEETH)]
        column = [y for y in range(top, pot.height) if foot.getpixel((x, y))[3]]
        for y in column:
            if y < rim:
                foot.putpixel((x, y), INSIDE if y > top + TEETH[(x + 9) % len(TEETH)] else CLEAR)
        if column and column[0] <= rim < column[-1] and lightness(foot.getpixel((x, rim))) > 32:
            foot.putpixel((x, rim), EDGE)

    return foot


def piece_of(pot, outline, corner):
    mask = Image.new('L', pot.size, 0)
    ImageDraw.Draw(mask).polygon([(x + corner[0], y + corner[1]) for x, y in outline], fill=255)
    piece = Image.new('RGBA', pot.size, CLEAR)
    piece.paste(pot, (0, 0), mask)
    pixels = piece.load()
    for y in range(piece.height):
        for x in range(piece.width):
            if pixels[x, y][3] and lightness(pixels[x, y]) < 28:
                pixels[x, y] = CLEAR

    return outlined(trimmed(piece), LINE)


def shattered(pot):
    foot = outlined(trimmed(broken_edge(pot)), LINE)
    out = Image.new('RGBA', (max(foot.width, pot.width) + 6, foot.height + 1), CLEAR)
    out.alpha_composite(foot, ((out.width - foot.width) // 2, out.height - foot.height))
    belly = pot.height // 2 - 1
    left, right = piece_of(pot, PIECES[0], (pot.width // 4, belly)), piece_of(pot, PIECES[1], (pot.width // 2, belly))
    out.alpha_composite(left, (0, out.height - left.height))
    out.alpha_composite(right.transpose(Image.Transpose.FLIP_LEFT_RIGHT), (out.width - right.width, out.height - right.height))

    return trimmed(out)
