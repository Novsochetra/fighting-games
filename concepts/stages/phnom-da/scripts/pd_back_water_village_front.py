"""The Stilt Village's front things drawn here, not cut from a painting, so that no two screens get
the same clump: a leaning mooring post with its coil and a net's float, a basket boat, a broken fish
trap, lotus leaves on their stalks seen from the side, and a rope round a bollard's head."""
import numpy as np

from pd_back_water_kit import picture_of, pixels_of

WOOD = [(40, 36, 34), (62, 54, 46), (88, 76, 62), (112, 98, 78)]
ROPE = [(70, 60, 44), (112, 96, 68), (146, 128, 92)]
WEAVE = [(84, 72, 52), (104, 90, 64), (124, 108, 76), (176, 172, 156)]
LEAF = [(30, 50, 40), (46, 74, 52), (70, 100, 62), (98, 126, 78)]
BUD = [(120, 70, 74), (168, 108, 112)]


def dot(out, x, y, colour):
    if 0 <= y < out.shape[0] and 0 <= x < out.shape[1]:
        out[y, x] = (*colour, 255)


def stake(height=60, lean=8):
    """A mooring post knocked aslant by the flood: its head worn round, a fat coil of rope dropped over
    it, a net's float hung on it by its line, weed where the water stands."""
    out = np.zeros((height, 34, 4), np.uint8)
    for y in range(height):
        x = 9 + round(lean * (1 - y / height))
        for i, level in enumerate((3, 3, 2, 2, 1, 1, 0, 0)):
            if y >= (3, 1, 0, 0, 0, 1, 2, 4)[i]:
                dot(out, x + i, y, WOOD[max(0, level - (y % 13 == 0) - (y < 2))])
    for turn, (top, wide) in enumerate(((13, 2), (17, 3), (21, 2))):
        x = 9 + round(lean * (1 - top / height))
        for step in range(x - wide, x + 8 + wide):
            sag = 1 if x - wide + 1 < step < x + 6 + wide else 0
            for down in range(3):
                dot(out, step, top + down + sag, ROPE[2 - down if (step + turn) % 4 else 0])
    for x in range(8, 13):
        dot(out, x, 23, ROPE[1])
    for y in range(24, 40):
        dot(out, 7 + (y < 30), y, ROPE[1 if y % 3 else 0])
    for y, wide in enumerate((2, 4, 5, 5, 5, 4, 2)):
        for i in range(wide):
            dot(out, 7 - wide // 2 + i, 39 + y, WEAVE[3 if i == 0 and y < 5 else 2 if i < 3 else 0])
    for x in range(8, 22):
        for y in range(height - 9 + (x * 5) % 6, height):
            if out[y, x, 3]:
                dot(out, x, y, LEAF[(x + y) % 3])

    return picture_of(out)


def basket(width=40):
    """A round basket boat afloat, seen from its side: a shallow woven bowl under a thick lit rim, a
    paddle leant in it with its blade up, ripples at its foot."""
    tall = 12
    out = np.zeros((tall + 26, width, 4), np.uint8)
    top = 26
    for x in range(2, width - 2):
        along = 2 * (x - 2) / (width - 5) - 1
        depth = round((tall - 3) * np.sqrt(max(0.0, 1 - along ** 2)))
        for y in range(top + 2, top + 3 + depth):
            twill = (x + y) % 4 < 2 if y % 4 < 2 else (x - y) % 4 < 2
            dot(out, x, y, WEAVE[max(0, 1 - (along > 0.3) - (not twill) + (along < -0.4))])
    for x in range(0, width):
        dot(out, x, top, WEAVE[3] if x < width * 0.6 else WEAVE[2])
        dot(out, x, top + 1, WOOD[1])
    for step in range(26):
        x, y = 8 + round(step * 0.5), top - step
        dot(out, x, y, WOOD[2])
        dot(out, x + 1, y, WOOD[0])
    for y, wide in ((0, 2), (1, 3), (2, 4), (3, 4), (4, 4), (5, 3), (6, 3), (7, 2)):
        for i in range(wide):
            dot(out, 20 - wide // 2 + i, y, WOOD[2] if i < wide - 1 else WOOD[0])
    for y in range(top + tall - 1, top + tall + 2):
        for x in range(1, width - 1):
            if (x * 3 + y * 5) % 7 == 0:
                dot(out, x, y, WEAVE[1])

    return picture_of(out)


def trap(height=52, width=38):
    """A plunge basket for fish, left standing aslant in the shallows: split canes spread from a small
    bound mouth down to a wide foot, the water seen between them, two canes sprung out of its hoops."""
    out = np.zeros((height, width, 4), np.uint8)
    middle, slats = 15, 9
    for i in range(slats):
        side = 2 * i / (slats - 1) - 1
        sprung = 5 if i == 0 else 3 if i == 6 else 0
        for y in range(4 + (i * 5) % 3, height):
            share = (y - 4) / (height - 5)
            spread = 4 + 11.5 * share ** 0.55
            x = middle + 7 * share + side * spread + (sprung * max(0, share - 0.45) ** 1.2 * 2 * (1 if side > 0 else -1))
            level = 3 - round(1.4 * (side + 1))
            dot(out, round(x), y, WEAVE[max(0, level)])
            if abs(side) < 0.8:
                dot(out, round(x) + 1, y, WOOD[1])
    for share, thick in ((0.02, 3), (0.27, 2), (0.7, 2)):
        spread = 4 + 11.5 * share ** 0.55
        for x in range(round(middle + 7 * share - spread), round(middle + 7 * share + spread) + 1):
            along = (x - middle - 7 * share) / spread
            row = 4 + round(share * (height - 5) + 1.6 * np.sqrt(max(0, 1 - along ** 2)) + along * 1.5)
            for down in range(thick):
                dot(out, x, row + down, ROPE[2 - down if along < 0.3 else 0])

    return picture_of(out)


def lotus(width=50, height=52):
    """Three lotus leaves held up on their stalks, seen from the side: one cupped and tipped, one
    domed with its edges hanging, one half turned, and a bud."""
    out = np.zeros((height, width, 4), np.uint8)
    for left, wide, top, bend, tilt in ((1, 19, 17, 2.5, 3), (16, 24, 6, -3.5, -2), (33, 16, 25, 2, -4)):
        stalk = left + wide // 2
        for y in range(top + 3, height):
            sway = round(1.5 * np.sin(y / 9 + left))
            dot(out, stalk + sway, y, LEAF[1])
            dot(out, stalk + sway + 1, y, LEAF[0])
        for x in range(left, left + wide):
            along = 2 * (x - left) / (wide - 1) - 1
            rim = top + 3 + round(-bend * along ** 2 + tilt * along / 2)
            for y in range(rim, rim + 2 + round(2 * (1 - along ** 2))):
                lit = 3 if y == rim and along < 0.3 else 2 if y == rim else 1 if y < rim + 2 else 0
                dot(out, x, y, LEAF[lit])
    for y in range(10, height):
        dot(out, 12 + round(np.sin(y / 7)), y, LEAF[0])
    for y, wide in ((1, 1), (2, 3), (3, 3), (4, 5), (5, 5), (6, 5), (7, 3), (8, 3)):
        for x in range(12 - wide // 2, 13 + wide // 2):
            dot(out, x, y, BUD[1 if x <= 12 else 0])

    return picture_of(out)


def roped(post):
    """A bollard with a rope wound round its head and a loop of it hanging down one side."""
    pixels = pixels_of(post)
    solid = np.nonzero(pixels[..., 3].any(0))[0]
    left, right = solid.min(), solid.max()
    for i, row in enumerate((5, 7)):
        for x in range(left, right + 1):
            if pixels[row, x, 3]:
                pixels[row, x, :3] = ROPE[2 - i]
                pixels[row + 1, x, :3] = ROPE[0]
    for step in range(12):
        y = 8 + step
        x = right + 1 + round(2.4 * np.sin(np.pi * step / 11))
        if x < pixels.shape[1] and y < pixels.shape[0]:
            pixels[y, x] = (*ROPE[1], 255)

    return picture_of(pixels)


DRAWN = {'stake': stake, 'basket': basket, 'lotus': lotus, 'trap': trap}
