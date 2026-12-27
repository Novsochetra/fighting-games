"""Round clay ware turned row by row, as a potter turns it, so every belly is whole: lit by the low sun at the right,
its left side in two steps of warm shade, the darker at the very edge. Used by
`pk_breakables_pots.py`.
"""
from PIL import Image

from pk_props_lib import CLEAR, ink, outlined

LINE = ink('241612')
BOUNCE, RIM = ink('4a2c22'), ink('e6b46a')
# from shade to light
CLAY = [ink(code) for code in ('3e241d', '5a3024', '7a402c', '95543a', 'b06f49')]
ASH = [ink(code) for code in ('2f221d', '4a352a', '665041', '836b53', 'a28968')]
GLAZE = [ink(code) for code in ('1f1512', '35201a', '4e2c20', '6b3f2a', '8c5a38')]
# where each step of light begins, from the left edge (-1) to the right (1)
STEPS = (-0.62, -0.18, 0.32, 0.72)


def tone(across, down):
    """The light falls from the right and a little from above."""
    lit = across - (down - 0.4) * 0.5

    return sum(lit > step for step in STEPS)


def is_speck(x, y):
    return (x * 7 + y * 11 + x * y) % 23 == 0


def turned(halves, ramp, glaze=()):
    """`halves`: half the breadth of every row, rim first; `glaze`: how far down the dark glaze has run at each column
    from the left, over and over."""
    wide = int(max(halves)) * 2 + 2
    out = Image.new('RGBA', (wide, len(halves)), CLEAR)
    middle = (wide - 1) / 2
    for y, half in enumerate(halves):
        row = [x for x in range(wide) if abs(x - middle) <= half]
        for x in row:
            step = tone((x - middle) / half, y / len(halves))
            run = glaze and y < glaze[x % len(glaze)]
            if is_speck(x, y) and 0 < step < 4 and not run:
                step -= 1
            out.putpixel((x, y), (GLAZE if run else ramp)[step])
        if 0.2 < y / len(halves) < 0.85 and len(row) > 8:
            out.putpixel((row[1], y), BOUNCE)
            out.putpixel((row[-2], y), RIM)

    return outlined(out, LINE)


def lipped(pot, rows, ramp):
    """A lip laid on its mouth: the dark of the mouth, a pale edge, and its light at the right."""
    out = pot.copy()
    for y in rows:
        row = [x for x in range(out.width) if out.getpixel((x, y))[3]][1:-1]
        for place, x in enumerate(row):
            out.putpixel((x, y), ramp[4] if place > len(row) * 0.6 else ramp[3] if place > 1 else ramp[1])

    return out


def tall_jar():
    halves = [5, 5.5, 5.5, 4.5, 4.5, 6, 7.5, 8.5, 9.2, 9.6, 9.9, 9.9, 9.9, 9.6, 9.4, 9, 8.6, 8.2, 7.6, 7, 6.6, 6, 5.6, 5.4]

    return lipped(turned(halves, ASH, (12, 13, 15, 14, 11, 12, 17, 13, 11, 12)), (1,), ASH)


def round_pot():
    halves = [6.5, 7, 7, 5.6, 6, 8, 9.4, 10.4, 11, 11.4, 11.4, 11.4, 11, 10.4, 9.4, 8, 6.6, 6]

    return lipped(turned(halves, CLAY), (1,), CLAY)


def small_pot():
    halves = [4.5, 5, 4, 4.4, 6, 7, 7.6, 7.9, 7.9, 7.6, 7, 6, 4.8, 4.4]

    return lipped(turned(halves, ASH, (6, 7, 9, 7, 5, 6, 8)), (1,), ASH)


def long_ewer():
    halves = [4, 4.6, 3.6, 2.6, 2.6, 2.6, 2.8, 3.2, 4, 5, 6, 6.8, 7.4, 7.8, 7.8, 7.8, 7.4, 7, 6.4, 5.8, 5, 4.4, 4, 4]

    return lipped(turned(halves, CLAY, (13, 14, 16, 14, 12, 13, 18, 15, 12)), (1,), CLAY)
