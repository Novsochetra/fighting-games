"""The decks of the three zones that are things of their own: the plank shelf on the prow, the upturned
keel, the barn's floor, the timber bridge, the bogged cart and the raiders' crane stage. Each is as
wide as its name and a little more where it must rest.
"""
import numpy as np

from bc_dress_morning_tools import (BAMBOO, ROPE, STONE, WOOD, canvas, finished, hexed, mirrored,
                                    pole)


def board(pen, left, top, right, deep=5, inks=WOOD):
    """One plank seen from the side: a lit upper edge, its body, the dark under it."""
    line, shade, body, light = (hexed(ink) for ink in inks)
    pen.rectangle((left, top, right, top + deep), fill=body, outline=line)
    pen.line([(left + 1, top + 1), (right - 1, top + 1)], fill=light)
    pen.line([(left + 1, top + deep - 1), (right - 1, top + deep - 1)], fill=shade)
    for x in range(left + 9, right - 4, 13):
        pen.line([(x, top + 1), (x, top + deep - 1)], fill=shade)
        pen.point((x - 3, top + 3), fill=line)


def lashing(pen, x, y):
    for offset in (-2, 0, 2):
        pen.line([(x + offset - 1, y - 2), (x + offset + 1, y + 2)], fill=hexed(ROPE[2]))
        pen.point((x + offset, y + 2), fill=hexed(ROPE[1]))


def prow_shelf():
    """Boards lashed on two bamboo props, a dipper hung under them."""
    picture, pen = canvas(68, 48)
    pole(pen, [(9, 47), (12, 6)], BAMBOO, 4)
    pole(pen, [(58, 47), (55, 6)], BAMBOO, 4)
    pole(pen, [(12, 32), (55, 9)], BAMBOO, 2)
    for x, y in ((12, 18), (55, 30), (10, 36), (57, 16)):
        pen.line([(x - 2, y), (x + 2, y)], fill=hexed(BAMBOO[0]))

    board(pen, 0, 0, 67, 6)
    pole(pen, [(5, 8), (62, 8)], BAMBOO, 2)
    for x in (11, 34, 56):
        lashing(pen, x, 6)

    pen.line([(27, 9), (27, 17)], fill=hexed(ROPE[1]))
    pen.ellipse((24, 17, 31, 23), fill=hexed('#b48c40'), outline=hexed('#2a2420'))
    pen.line([(25, 18), (29, 18)], fill=hexed('#ecca78'))

    return finished(picture)


# from the keel down to the gunwale of the turned hull: how far down each band ends, and its colours
STRAKES = ((0.22, '#c8a884', '#e2c8a0'), (0.3, '#6c4c40', '#8a6450'), (0.54, '#a83c28', '#d05c34'),
           (0.62, '#e8c074', '#f8dc98'), (0.84, '#28606c', '#3c8488'), (1.01, '#1c3440', '#28606c'))


# an old hull gone grey, one band of its paint left
FADED = ((0.22, '#b89c7c', '#d8c098'), (0.3, '#5c4438', '#7c5c48'), (0.56, '#705c50', '#94806c'),
         (0.66, '#8c3c2c', '#b85438'), (0.86, '#4c4440', '#6c6058'), (1.01, '#2c2828', '#443c38'))


def hull_edges(x, length=128):
    """The keel row and the gunwale row at `x`: the sheer of an upright boat, turned over, both ends
    drawn down to a point."""
    reach = abs(x - (length - 1) / 2) / (length / 2 - 4)
    keel_row = 4 + round(24 * max(0, (reach - 0.5) / 0.5) ** 2)

    return keel_row, max(keel_row + 1, 21 + round(11 * reach**4))


def strake(pen, x, chance, strakes=STRAKES, length=128):
    top, foot = hull_edges(x, length)
    start = top
    for share, body, light in strakes:
        end = top + round((foot - top) * share)
        pen.line([(x, start), (x, end)], fill=hexed(light if x < length // 3 else body))
        pen.point((x, end), fill=hexed('#2a2028'))
        if chance.random() < 0.07:
            pen.point((x, (start + end) // 2), fill=hexed('#8a6450'))

        start = end + 1

    pen.point((x, foot + 1), fill=hexed('#141820'))


def boat_eye(pen, x, y):
    pen.polygon([(x - 5, y), (x, y - 3), (x + 6, y), (x, y + 3)], fill=hexed('#f4e6c8'), outline=hexed('#1c1418'))
    pen.ellipse((x - 1, y - 2, x + 3, y + 2), fill=hexed('#1c1418'))
    pen.point((x, y - 1), fill=hexed('#f4e6c8'))


def keel():
    """An old racing boat turned over and laid across the channel: its keel is the way, its two ends
    rest on stacked logs at the banks."""
    picture, pen = canvas(128, 42)
    for x in (0, 112):
        for row, inset in ((35, 0), (29, 2)):
            board(pen, x + inset, row, x + 15 - inset, 6)

    # the keel plank is shored up where the hull falls away under it
    for x in (6, 17, 110, 121):
        pole(pen, [(x, 4), (x, 30 if x in (6, 121) else 14)], WOOD, 2)

    # the open mouth of the hull, in shade under the near gunwale
    pen.polygon([(24, 22), (64, 21), (104, 22), (88, 26), (40, 26)], fill=hexed('#1c222c'))
    chance = np.random.default_rng(12)
    for x in range(4, 124):
        strake(pen, x, chance)

    for x in range(24, 108, 21):
        top, foot = hull_edges(x)
        pen.line([(x, top + 1), (x - 2, foot - 2)], fill=hexed('#2a2028'))

    boat_eye(pen, 104, 14)
    # the stem and the stern end in curled posts
    pole(pen, [(5, 29), (2, 31), (2, 35)], WOOD, 2)
    pole(pen, [(122, 29), (125, 31), (125, 35), (122, 36)], WOOD, 2)
    board(pen, 0, 0, 127, 4)
    for x in (18, 62, 104):
        lashing(pen, x, 4)

    return finished(picture)


def upturned(length=104):
    """A fishing boat turned on its face on two logs until the water comes back."""
    picture, pen = canvas(length, 36)
    for x in (18, length - 28):
        pen.rectangle((x, 24, x + 10, 35), fill=hexed(WOOD[2]), outline=hexed(WOOD[0]))
        for y in (27, 31):
            pen.line([(x + 1, y), (x + 9, y)], fill=hexed(WOOD[1]))

    hull, pen = canvas(length, 36)
    chance = np.random.default_rng(length)
    for x in range(4, length - 4):
        strake(pen, x, chance, FADED, length)

    for x in range(22, length - 18, 19):
        top, foot = hull_edges(x, length)
        pen.line([(x, top + 1), (x - 2, foot - 2)], fill=hexed('#2c2828'))

    top = [(x, hull_edges(x, length)[0]) for x in range(4, length - 3, 4)]
    pole(pen, top, WOOD, 2)
    # the two tips come down to the ground, the middle rides on the logs
    picture.alpha_composite(hull.crop((0, 0, length, 33)), (0, 3))

    return finished(picture)


def thatch(pen, left, right, top, eave):
    """A barn's roof seen from the front: straw in rows, ragged at the eave."""
    peak = (right - left) // 2 + left
    pen.polygon([(left, eave), (left + 14, top), (right - 14, top), (right, eave)], fill=hexed('#c89440'),
                outline=hexed('#4a2c1c'))
    chance = np.random.default_rng(right)
    for row in range(top + 2, eave + 3):
        for x in range(left + 2, right - 1):
            inside = left + (eave - row) * 14 // max(1, eave - top) + 1
            if inside < x < right - (inside - left) and chance.random() < 0.32:
                ink = ('#e8c060', '#8a5a2c', '#fbe498', '#8a5a2c')[int(chance.integers(0, 4))]
                pen.line([(x, row - 2), (x - 1, row)], fill=hexed(ink))

    pen.line([(left + 15, top), (right - 15, top)], fill=hexed('#fbe498'))
    pole(pen, [(left + 12, top - 1), (right - 12, top - 1)], WOOD, 2)
    pen.line([(peak, top), (peak, top - 3)], fill=hexed('#4a2c1c'))


def barn_floor():
    """The open floor of a rice barn: thatch over, sacks at its back, stout posts under."""
    picture, pen = canvas(92, 83)
    for x in (10, 80):
        pole(pen, [(x, 42), (x, 14)], WOOD, 3)

    # the woven back wall, in the shade of the eave
    pen.rectangle((13, 17, 78, 31), fill=hexed('#5a3a2c'))
    for x in range(14, 78, 4):
        for y in range(18, 31, 4):
            pen.line([(x, y + (x // 4) % 2 * 2), (x + 2, y + (x // 4) % 2 * 2)], fill=hexed('#8a5c3c'))

    thatch(pen, 0, 91, 3, 17)
    for x, tall in ((16, 9), (25, 11), (64, 8)):
        pen.ellipse((x, 42 - tall, x + 10, 44), fill=hexed('#d8c4a0'), outline=hexed('#3a2a24'))
        pen.line([(x + 3, 42 - tall), (x + 7, 42 - tall)], fill=hexed('#f4e4c0'))
        pen.polygon([(x + 3, 42 - tall), (x + 2, 39 - tall), (x + 8, 39 - tall), (x + 7, 42 - tall)], fill=hexed('#d8c4a0'),
                    outline=hexed('#3a2a24'))
        pen.line([(x + 3, 42 - tall), (x + 7, 42 - tall)], fill=hexed(ROPE[1]), width=2)
        pen.line([(x + 8, 46 - tall), (x + 8, 40)], fill=hexed('#a89070'))

    for x in (10, 34, 58, 80):
        pole(pen, [(x, 82), (x, 49)], WOOD, 5)
        pen.rectangle((x - 4, 79, x + 4, 82), fill=hexed(STONE[2]), outline=hexed(STONE[0]))
        pen.line([(x - 3, 80), (x + 3, 80)], fill=hexed(STONE[3]))

    board(pen, 4, 42, 87, 6)
    pole(pen, [(8, 51), (84, 51)], WOOD, 2)

    return finished(picture)


def timber_bridge():
    """Two heavy beams and their boards from the village bank to the post in the road: a low rail
    behind, a knee brace into the bank's face."""
    picture, pen = canvas(100, 46)
    for x in (6, 34, 64, 92):
        pole(pen, [(x, 14), (x, 2)], WOOD, 2)

    pole(pen, [(2, 4), (34, 6), (64, 5), (97, 3)], WOOD, 2)
    for foot, to in (((2, 38), 26), ((96, 40), 72)):
        pole(pen, [foot, (to, 22)], WOOD, 4)

    pole(pen, [(96, 45), (96, 20)], WOOD, 5)
    pen.rectangle((0, 36, 7, 42), fill=hexed(STONE[2]), outline=hexed(STONE[0]))
    pen.line([(1, 37), (6, 37)], fill=hexed(STONE[3]))

    board(pen, 0, 14, 99, 5)
    board(pen, 1, 20, 98, 5, ('#1c1418', '#3c2824', '#64402c', '#8a5c3c'))
    for x in range(8, 96, 17):
        pen.rectangle((x, 18, x + 3, 22), fill=hexed(WOOD[1]), outline=hexed(WOOD[0]))
        pen.point((x + 1, 19), fill=hexed(WOOD[3]))

    for x in (7, 50, 92):
        lashing(pen, x, 20)

    return finished(picture)


def wheel(pen, x, y, radius):
    """A cart wheel seen true from the side: felloe, ten spokes, hub."""
    for i in range(10):
        turn = i * np.pi / 5 + 0.3
        pole(pen, [(x, y), (x + round(np.cos(turn) * radius), y + round(np.sin(turn) * radius))], WOOD, 1)

    box = (x - radius, y - radius, x + radius, y + radius)
    pen.ellipse(box, outline=hexed(WOOD[0]), width=5)
    pen.ellipse((box[0] + 1, box[1] + 1, box[2] - 1, box[3] - 1), outline=hexed(WOOD[2]), width=3)
    pen.arc((box[0] + 1, box[1] + 1, box[2] - 1, box[3] - 1), 160, 290, fill=hexed(WOOD[3]), width=1)
    pen.ellipse((x - 4, y - 4, x + 4, y + 4), fill=hexed(WOOD[1]), outline=hexed(WOOD[0]))
    pen.ellipse((x - 2, y - 2, x, y), fill=hexed(WOOD[3]))


def bogged_cart():
    """An ox cart sunk to its axle, its pole down in the ford: the bed is the step. Turned so that
    its wheel stands off the bank at its left."""
    picture, pen = canvas(62, 42)
    for x in (13, 26, 39, 52):
        pole(pen, [(x, 16), (x, 2)], WOOD, 2)

    pole(pen, [(11, 3), (54, 3)], WOOD, 2)
    pole(pen, [(14, 17), (2, 32), (0, 40)], WOOD, 3)
    board(pen, 7, 8, 56, 7)
    pole(pen, [(8, 17), (55, 17)], WOOD, 2)
    wheel(pen, 37, 27, 15)
    pen.polygon([(12, 41), (20, 35), (30, 32), (44, 35), (58, 41)], fill=hexed('#96684a'), outline=hexed('#5a3428'))
    pen.line([(21, 36), (30, 33), (43, 36)], fill=hexed('#c89c74'))
    for x, y in ((19, 39), (30, 37), (40, 40), (48, 39)):
        pen.line([(x, y), (x + 3, y)], fill=hexed('#5a3428'))

    return finished(mirrored(picture))


def crane_stage():
    """The raiders' stage of lashed poles by their crane, a coil of rope hung on it."""
    picture, pen = canvas(68, 48)
    for x in (16, 52):
        pole(pen, [(x, 47), (x, 6)], ('#1c1418', '#3c2824', '#64402c', '#8a5c3c'), 3)

    pole(pen, [(6, 40), (62, 12)], WOOD, 2)
    pole(pen, [(62, 40), (6, 12)], WOOD, 2)
    for x, lean in ((7, -3), (61, 3)):
        pole(pen, [(x + lean, 47), (x, 6)], WOOD, 4)

    board(pen, 0, 0, 67, 6)
    board(pen, 2, 7, 65, 3)
    for x in (8, 34, 60):
        lashing(pen, x, 7)

    pen.line([(44, 10), (44, 15)], fill=hexed(ROPE[1]))
    for grow in (0, 2):
        pen.ellipse((39 + grow, 15 + grow, 49 - grow, 25 - grow), outline=hexed(ROPE[2]))

    return finished(picture)


def pieces():
    return {
        'bcProwShelf64': [prow_shelf()],
        'bcKeel128': [keel()],
        'bcBarnFloor80': [barn_floor()],
        'bcTimberBridge96': [timber_bridge()],
        'bcCart48': [bogged_cart()],
        'bcCraneStage64': [crane_stage()],
    }
