"""The mission's breakables (water jar, crate, rice basket, sack: whole and broken), its bamboo
fence in three states and the lashed boards that give way, as sheets in the lake's own frames.
"""
from bc_dress_morning_tools import (ROPE, WOOD, blank, canvas, cut, finished, hexed, pole, sized,
                                    squeezed, stack)

CANE = ('#3a2418', '#7a4c24', '#b47c34', '#e4b45c')


def framed(picture, width, height, foot):
    """A thing standing in the middle of its frame, its last row on the frame's row `foot`."""
    return stack(width, height, [(picture, (width - picture.width) // 2, foot + 1 - picture.height)])


def jar():
    whole = sized(cut('breakables-crates', 0), height=23)
    broken = squeezed(cut('breakables-crates', 1), 30, 9)

    return [finished(whole), finished(broken)]


def crate():
    whole = squeezed(cut('dress-raiders', 2), 28, 23)
    picture, pen = canvas(36, 12)
    for points in (((0, 11), (9, 4)), ((6, 9), (20, 11)), ((16, 11), (25, 3)), ((22, 10), (35, 8)),
                   ((11, 11), (13, 5))):
        pole(pen, list(points), WOOD, 2)

    pen.ellipse((24, 7, 29, 11), fill=hexed('#e8c060'), outline=hexed('#4a2c1c'))

    return [finished(whole), finished(picture)]


def weave(pen, box, lean):
    """Cane plaited over and under, inside `box`."""
    left, top, right, foot = box
    for y in range(top, foot + 1):
        share = (y - top) / max(1, foot - top)
        inset = round(lean * share)
        for x in range(left + inset, right - inset + 1):
            tone = 2 if ((x // 3) + (y // 2)) % 2 else 1
            tone = 3 if tone == 2 and x < (left + right) // 2 - 3 else tone
            pen.point((x, y), fill=hexed(CANE[tone]))


def basket():
    whole, pen = canvas(28, 22)
    pen.ellipse((1, 0, 26, 8), fill=hexed('#e8c060'), outline=hexed(CANE[0]))
    for x, y in ((6, 3), (11, 2), (17, 4), (21, 3), (14, 5)):
        pen.line([(x, y), (x + 2, y)], fill=hexed('#fbe498'))

    weave(pen, (1, 6, 26, 21), 4)
    pen.line([(1, 6), (5, 21), (22, 21), (26, 6)], fill=hexed(CANE[0]))
    pen.line([(1, 6), (26, 6)], fill=hexed(CANE[3]), width=2)
    pen.line([(3, 14), (24, 14)], fill=hexed(CANE[0]))
    broken, brush = canvas(34, 12)
    brush.polygon([(0, 11), (4, 10), (10, 6), (19, 9), (27, 8), (33, 11)], fill=hexed('#e8c060'), outline=hexed('#8a5a2c'))
    brush.pieslice((15, 2, 31, 20), 180, 300, fill=hexed(CANE[2]), outline=hexed(CANE[0]))
    for x in (4, 9, 13):
        brush.line([(x, 11), (x + 2, 4 + x % 4)], fill=hexed(CANE[2]))

    for x, y in ((6, 9), (13, 10), (22, 10), (28, 10)):
        brush.point((x, y), fill=hexed('#fbe498'))

    return [finished(whole), finished(broken)]


def sack():
    whole = sized(cut('dress-raiders', 7), height=19)
    picture, pen = canvas(32, 10)
    pen.polygon([(0, 9), (7, 4), (16, 3), (23, 9)], fill=hexed('#e8c060'), outline=hexed('#8a5a2c'))
    pen.polygon([(16, 9), (20, 5), (30, 6), (31, 9)], fill=hexed('#d8c4a0'), outline=hexed('#3a2a24'))
    for x, y in ((6, 7), (11, 6), (15, 8), (26, 8)):
        pen.line([(x, y), (x + 1, y)], fill=hexed('#fbe498'))

    return [finished(whole), finished(picture)]


def breakables():
    frames = [*jar(), *crate(), *basket(), *sack()]

    return [framed(frame, 48, 30, 29) for frame in frames]


def fence():
    """The painted bamboo barricade, standing, leaning and down, its cart wheel left out of frame."""
    frames = [finished(sized(cut('barricade-break', i), height=36 if i < 2 else 13)) for i in range(3)]

    return [framed(frame, 44, 40, 39) for frame in frames]


def plank(sag, loose):
    """Boards lashed to two poles: the middle one drops at one end when it is about to go."""
    picture, pen = canvas(66, 24)
    for i, x in enumerate(range(1, 63, 9)):
        drop = sag if i in loose else 0
        pen.polygon([(x, 8), (x + 7, 8 + drop), (x + 7, 13 + drop), (x, 13)], fill=hexed(WOOD[2]),
                    outline=hexed(WOOD[0]))
        pen.line([(x + 1, 9), (x + 6, 9 + drop)], fill=hexed(WOOD[3]))
        pen.line([(x + 1, 12), (x + 6, 12 + drop)], fill=hexed(WOOD[1]))

    pole(pen, [(0, 15), (33, 15 + sag // 2), (65, 15)], ('#1c1418', '#3c2824', '#64402c', '#8a5c3c'), 2)
    for x in (4, 31, 58):
        for offset in (0, 3):
            pen.line([(x + offset, 12), (x + offset - 2, 17 + sag // 2 * (x == 31))], fill=hexed(ROPE[2]))

    return finished(picture)


def falling():
    """Come apart: the boards turning as they go."""
    picture, pen = canvas(66, 24)
    for x, y, tilt in ((2, 10, 5), (13, 13, -4), (23, 9, 3), (34, 15, -5), (44, 11, 4), (54, 14, -3)):
        pole(pen, [(x, y), (x + 8, y + tilt)], WOOD, 3)

    for x, y in ((11, 20), (30, 5), (50, 6), (60, 21)):
        pen.line([(x, y), (x + 3, y - 2)], fill=hexed(ROPE[2]))

    return finished(picture)


def planks():
    return [plank(0, ()), plank(4, (3, 5)), falling()]


def strip(frames):
    width, height = frames[0].size
    out = blank(width * len(frames), height)
    for i, frame in enumerate(frames):
        out.alpha_composite(frame, (i * width, 0))

    return out


def sheets():
    """Each sheet by the name of its file."""
    return {'bc-breakables': strip(breakables()), 'bc-fence': strip(fence()), 'bc-planks': strip(planks())}
