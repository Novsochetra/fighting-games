"""A string course of the Lion Terrace's face that has half fallen (sp_zone_terrace_face.py lays it over the wall): what
is left of it still stands out, sunlit on top, its under side broken off in points; a root out of the gap in the band
over it comes down across it, moss and dry grass on what it holds.
"""
from sp_zone_terrace_band import broken, carve
from sp_zone_terrace_growth import tapering, tuft
from sp_zone_terrace_stone import STONE, block, moss

# what still stands of it: (from, to, its top row, how thick), its broken ends lower and thinner
STONES = [(251, 256, 196, 3), (256, 270, 194, 5), (270, 282, 194, 6), (282, 289, 195, 4), (289, 292, 197, 2)]
# the points its under side has broken into: (middle, how far down, half its width at the top)
TEETH = [(258, 2, 2), (263, 4, 3), (268, 2, 2), (273, 5, 3), (279, 3, 3), (285, 2, 2)]
# out of a gap in the band well to the right of the shore's foot, whole petals under the foot itself
PETALS, GAP = (256, 18), (274, 8)
BAND_AT = 181
ROOTS = [
    ([(277, 184), (278, 189), (276, 193), (280, 194), (284, 196), (285, 201), (283, 206), (285, 212)], 3),
    ([(284, 198), (289, 202), (290, 208)], 2),
]


def under(x):
    """the first row under the ledge at a column"""

    return next((top + thick for start, end, top, thick in STONES if start <= x < end), None)


def broken_ledge(paint, rng):
    carve(paint, PETALS[0], BAND_AT, PETALS[1], 'petals', [(9, 2)])
    broken(paint, GAP[0], BAND_AT, GAP[1], rng)
    for x in range(STONES[0][0], STONES[-1][1] + 3):
        # its own shade on the wall, thrown down and to the right
        foot = under(x - 2) or under(x)
        for row in range(foot, foot + 3) if foot else ():
            paint.over(x, row, STONE[8], 0.62)

    for start, end, top, thick in STONES:
        block(paint, start, top, end - start, thick, STONE, rng, base=3)
        for x in range(start, end - 1):
            paint.put(x, top, STONE[0 if (x - start) % 9 else 1])
            paint.put(x, top + 1, STONE[2])

    for middle, down, half in TEETH:
        foot = under(middle)
        for row in range(down):
            wide = round(half * (1 - row / down))
            for x in range(middle - wide, middle + wide + 1):
                side = STONE[3] if x == middle - wide else STONE[7] if x >= middle + wide - 1 else STONE[5]
                paint.put(x, foot - 1 + row, side)

        paint.put(middle, foot - 1 + down, STONE[8])

    for points, wide in ROOTS:
        tapering(paint, points, wide, rng)

    moss(paint, 274, 193, 7, rng, hang=3)
    tuft(paint, 285, 194, rng, tall=4)
