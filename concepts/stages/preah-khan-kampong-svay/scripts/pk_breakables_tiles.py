"""Curved roof tiles from the kiln, lying one over the other, bowed a little, in two stacks whose ends
never quite meet, the top one of the lower stack slipped off it; and what is left of them. Used by `pk_breakables.py`.
"""
from PIL import Image

from pk_breakables_ware import LINE
from pk_props_lib import CLEAR, ink, outlined, trimmed

# from the joint under a tile to its edge in the sun
FIRED = [ink(code) for code in ('3a211b', '6b3a28', '8c4e33', 'a9693f', 'c98c56', 'e3b377')]
JOINT = 0
WIDE, STEP = 15, 3
# how far each tile of a stack lies off the one under it, px, and how many shades it was fired apart from its neighbours
FEW = ((0, 0), (1, 0), (0, -1), (-1, 0))
MANY = ((0, 0), (-1, -1), (0, 0), (1, 0), (0, -1), (-1, 0), (1, 0))


def bow(out, at, shift=0, lean=0.0, part=(0, WIDE)):
    """One tile lying on its side edges, three pixels deep: its rim in the sun, its body and the joint under it, a pixel lower
    toward both ends. `at` is where its left end stands; one that leans lies on something at its other end."""
    for i in range(*part):
        off = (i - (WIDE - 1) / 2) / (WIDE / 2)
        top = at[1] - STEP + round(1.7 * off ** 2) - round(lean * i)
        light = 3 + (off > -0.45) + (off > 0.35) + shift
        for row, tone in enumerate((light, light - 1, JOINT, JOINT)):
            spot = at[0] + i, top + row
            # its last row only closes the gap over a tile that bows more
            if spot[1] <= out.height - 2 and (row < 3 or not out.getpixel(spot)[3]):
                out.putpixel(spot, FIRED[max(0, min(5, tone))])


def stack(out, left, floor, tiles):
    for i, (off, shift) in enumerate(tiles):
        bow(out, (left + off, floor - i * STEP), shift)


def tiles():
    out = Image.new('RGBA', (42, 34), CLEAR)
    stack(out, 18, 32, FEW)
    bow(out, (22, 32 - len(FEW) * STEP), lean=-0.2)
    stack(out, 2, 32, MANY)

    return trimmed(outlined(trimmed(out), LINE))


def broken_tiles():
    """One slid down over another, a half against each side of them, and splinters of the rest."""
    out = Image.new('RGBA', (42, 16), CLEAR)
    bow(out, (10, 14))
    bow(out, (14, 11), shift=-1, lean=-0.2)
    bow(out, (1, 14), shift=-1, lean=0.3, part=(0, 9))
    bow(out, (23, 14), part=(6, WIDE))
    out = outlined(out, LINE)
    for x, tones in ((0, (3, 2)), (7, (2, 4)), (27, (3, 4)), (39, (4, 3))):
        for i, tone in enumerate(tones):
            out.putpixel((x + i, 14), FIRED[tone])

    return trimmed(out)
