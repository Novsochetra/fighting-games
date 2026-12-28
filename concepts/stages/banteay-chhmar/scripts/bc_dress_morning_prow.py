"""The Dry Baray's focal piece: the prow of a racing boat, stranded in the cracked clay since the
water went. Its hull is the painting's, carried on to a broken stern so that no edge is cut; the
gilt bud, the painted eye, the garland and the two silks are drawn.
"""
import numpy as np
from PIL import Image, ImageDraw

from bc_dress_morning_tools import COLOURS, blank, cut, despeckled, hexed, tamed
from bc_fit import onto, palette_of

# the boat stands here in its own picture: the stem needs room over it for its bud
LEFT, TOP = 4, 9
EXTRA = 56
# the gunwale drops this much a pixel going aft
SLOPE = 0.245
INK = '#181620'
# the baray's clay: sun, shade, its lit edge, its cracks
CLAY = ('#b98a62', '#96684a', '#e2c096', '#5a3428')
ACCENTS = ('#e8a83c', '#c23c28', '#f4e6c8', INK)


def without_red_earth(boat):
    values = np.asarray(boat).copy()
    red, green, blue = (values[..., i].astype(int) for i in range(3))
    rows, columns = np.arange(boat.height)[:, None], np.arange(boat.width)[None, :]
    earth = ((red > 150) & (green < 120) & (rows > 96)) | ((columns < 45) & (rows > 92) & (red > 110) & (green < 110))
    earth |= (columns < 30) & (rows > 92)
    values[earth] = 0

    return Image.fromarray(values, 'RGBA')


def carried_aft(boat):
    """The hull goes on past the painting's edge, its strakes running down with the gunwale."""
    out = blank(boat.width + EXTRA, boat.height)
    out.alpha_composite(boat)
    for x in range(boat.width, out.width):
        # the painted strakes go back and forth, so no seam shows where they begin again
        turn = (x - boat.width) % 76
        source = boat.width - 1 - min(turn, 75 - turn)
        drop = round((x - source) * SLOPE)
        out.paste(boat.crop((source, 0, source + 1, boat.height - drop)), (x, drop))

    return out


# how far aft each plank under the gunwale still reaches: every one broke where it would
ENDS = (137, 158, 145, 171, 160, 185, 173, 191, 183)
PLANK = 7


def plank_end(x, y):
    band = int((y - 18 - (x - 20) * SLOPE) // PLANK)

    return ENDS[min(max(band, 0), len(ENDS) - 1)] + (y * 5 + band) % 4


def broken_stern(hull):
    values = np.asarray(hull).copy()
    for y in range(hull.height):
        for x in range(132, hull.width):
            if x >= plank_end(x, y):
                values[y, x:] = 0
                # the torn end of the plank shows its pale wood
                if values[y, x - 1, 3]:
                    values[y, x - 2 : x] = (hexed('#8a6450'), hexed('#c49a74'))

                break

    return Image.fromarray(values, 'RGBA')


def cracks(pen, foot):
    for crack in (((52, -15), (55, -10), (53, -6), (57, -2)), ((79, -23), (82, -17), (78, -12)),
                  ((115, -18), (113, -13), (119, -9), (117, -3), (121, 0)), ((152, -26), (149, -20), (154, -16)),
                  ((174, -13), (179, -8), (177, -2))):
        pen.line([(x, foot + y) for x, y in crack], fill=hexed(CLAY[3]))


def clods(pen, foot):
    for x, y, long in ((62, -23, 6), (71, -20, 3), (108, -17, 4), (139, -22, 6), (172, -21, 4), (93, -4, 4),
                       (160, -5, 5), (34, -5, 3)):
        pen.line([(x + 1, foot + y - 1), (x + long - 1, foot + y - 1)], fill=hexed(CLAY[2]))
        pen.line([(x, foot + y), (x + long, foot + y)], fill=hexed(CLAY[0]))
        pen.line([(x + 1, foot + y + 1), (x + long + 1, foot + y + 1)], fill=hexed(CLAY[3]))


def clay_heap(pen, width, foot):
    """The bed's own clay, banked up round the hull where it went in."""
    heap = [(22, foot), (33, foot - 6), (40, foot - 7), (52, foot - 18), (66, foot - 26), (73, foot - 23),
            (84, foot - 25), (96, foot - 18), (104, foot - 20), (124, foot - 17), (138, foot - 22),
            (150, foot - 29), (161, foot - 24), (168, foot - 22), (182, foot - 25), (189, foot - 15),
            (width - 8, foot - 10), (width - 1, foot)]
    pen.polygon(heap, fill=hexed(CLAY[0]), outline=hexed(CLAY[3]))
    pen.polygon([(26, foot), (44, foot - 7), (60, foot - 6), (74, foot - 12), (100, foot - 5), (131, foot - 9),
                 (146, foot - 13), (170, foot - 6), (185, foot - 10), (width - 4, foot)], fill=hexed(CLAY[1]))
    pen.line([(point[0], point[1] + 1) for point in heap[1:-1]], fill=hexed(CLAY[2]))
    cracks(pen, foot)
    clods(pen, foot)


def straw(pen, foot):
    for x, lift, tall in ((31, 3, 9), (38, 9, 14), (47, 13, 11), (55, 19, 16), (63, 24, 10), (71, 24, 13), (99, 19, 8),
                          (129, 20, 11), (176, 23, 9), (192, 8, 8)):
        base = foot - lift
        for lean, short, ink in ((-5, 3, '#c8934e'), (-2, 0, '#f0cf8a'), (1, 1, '#dca85c'), (4, 4, '#a46c3c')):
            pen.line([(x, base), (x + lean, base - tall + short)], fill=hexed(ink))


def gilt_bud(pen):
    """A lotus bud of gilt wood on the stem's head."""
    x, y = LEFT + 8, TOP - 9
    pen.polygon([(x + 3, y), (x + 6, y + 4), (x + 5, y + 8), (x + 1, y + 8), (x, y + 4)],
                fill=hexed('#e8a83c'), outline=hexed(INK))
    pen.line([(x + 2, y + 2), (x + 2, y + 6)], fill=hexed('#fff0a8'))
    pen.line([(x + 1, y + 9), (x + 6, y + 9)], fill=hexed('#f6c850'))
    pen.line([(x + 1, y + 10), (x + 6, y + 10)], fill=hexed('#9a5a28'))


def eye(pen):
    x, y = LEFT + 35, TOP + 45
    pen.polygon([(x - 2, y + 3), (x + 2, y - 1), (x + 8, y - 1), (x + 13, y + 3), (x + 7, y + 6), (x + 2, y + 6)],
                fill=hexed('#f4e6c8'), outline=hexed(INK))
    pen.line([(x + 1, y - 3), (x + 9, y - 3), (x + 14, y + 1)], fill=hexed('#d8482c'), width=2)
    pen.rectangle([x + 4, y, x + 7, y + 4], fill=hexed(INK))
    pen.point((x + 5, y + 1), fill=hexed('#f4e6c8'))


def bands(pen):
    """The crew's colours along the upper strake."""
    for offset, ink, thick in ((5, '#e8a83c', 1), (7, '#c23c28', 3), (11, '#f4e6c8', 1)):
        points = [(LEFT + x, TOP + round(18 + (x - 20) * SLOPE) + offset) for x in (50, 90, 130)]
        pen.line(points, fill=hexed(ink), width=thick)


def bead(pen, x, y):
    pen.rectangle([x, y, x + 2, y + 2], fill=hexed('#f08c18'))
    pen.point((x, y), fill=hexed('#ffd040'))
    pen.point((x + 2, y + 2), fill=hexed('#a83c18'))


def garland(pen, frame):
    """Marigolds looped from the stem head to the gunwale, swinging a little."""
    swing = (0, 1, 2, 1)[frame]
    for from_x, from_y, to_x, to_y, sag in ((11, 3, 30, 24, 11), (30, 24, 66, 33, 9)):
        for step in range(0, 13):
            share = step / 12
            x = from_x + (to_x - from_x) * share + swing * 4 * share * (1 - share)
            y = from_y + (to_y - from_y) * share + sag * 4 * share * (1 - share)
            bead(pen, round(LEFT + x), round(TOP + y))


def silks(pen, frame):
    x, y = LEFT + 10, TOP + 6
    for ink, light, reach, lag in (('#c23c28', '#f07048', 40, 0), ('#e8a83c', '#ffd878', 30, 1)):
        lean = ((0, 1, 3, 1)[(frame + lag) % 4])
        points = [(x, y), (x - 4 + lean // 2 + lag * 3, y + reach // 2), (x - 3 + lean + lag * 6, y + reach)]
        pen.line(points, fill=hexed(INK), width=5)
        pen.line(points, fill=hexed(ink), width=3)
        pen.line([(point[0] - 1, point[1]) for point in points], fill=hexed(light))
        x += 2


def prow():
    """Four frames of the whole boat, its last row on the clay."""
    boat = tamed(broken_stern(carried_aft(without_red_earth(cut('stranded-boats-r2b', 1)))))
    width, foot = boat.width + LEFT + 2, TOP + 130
    still = blank(width, foot + 1)
    still.alpha_composite(boat.crop((0, 0, boat.width, 122)), (LEFT, TOP))
    pen = ImageDraw.Draw(still)
    bands(pen)
    eye(pen)
    clay_heap(pen, width, foot)
    straw(pen, foot)
    gilt_bud(pen)
    palette = np.vstack([palette_of([boat], COLOURS - len(CLAY) - len(ACCENTS)),
                         [hexed(ink)[:3] for ink in (*CLAY, *ACCENTS)]])
    still = onto(still, palette)

    frames = []
    for frame in range(4):
        dressed = blank(width, foot + 1)
        dressed.alpha_composite(still)
        pen = ImageDraw.Draw(dressed)
        silks(pen, frame)
        garland(pen, frame)
        frames.append(despeckled(onto(dressed, palette), 12))

    return frames
