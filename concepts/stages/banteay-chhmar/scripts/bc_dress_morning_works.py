"""The things put together for this mission: water from a bamboo pipe, the cooking fire, the plough
and the mortar, mooring posts, the raiders' sledge and their timber crane with its hanging stone.
"""
from bc_dress_morning_decks import wheel
from bc_dress_morning_tools import (BAMBOO, ROPE, STONE, WOOD, canvas, cut, finished, hexed, pole, sized,
                                    squeezed, stack)

WATER = ('#2e6c6c', '#6cc0ac', '#d8f4e0')
FLAMES = (((0, 9), (-3, 6), (3, 5)), ((1, 11), (-3, 4), (3, 7)), ((-1, 8), (-4, 7), (2, 4)), ((0, 10), (-2, 5), (4, 6)))


def tongue(pen, x, foot, tall, lean):
    for width, share, ink in ((5, 1.0, '#c8441c'), (3, 0.75, '#f08c20'), (1, 0.45, '#ffe488')):
        pen.polygon([(x - width // 2, foot), (x + width // 2, foot), (x + lean, foot - round(tall * share))],
                    fill=hexed(ink))


def fire(pen, x, foot, beat):
    pole(pen, [(x - 9, foot - 1), (x + 6, foot - 4)], WOOD, 2)
    pole(pen, [(x + 9, foot - 1), (x - 6, foot - 4)], WOOD, 2)
    for i, (lean, tall) in enumerate(FLAMES[beat]):
        tongue(pen, x + lean, foot - 2, tall, (i + beat) % 3 - 1)


def cook_fire():
    """A clay pot on three stones over its fire."""
    pot = sized(cut('dress-raiders', 3).crop((0, 0, 22, 14)), height=12)
    frames = []
    for beat in range(4):
        picture, pen = canvas(28, 26)
        fire(pen, 14, 25, beat)
        for x in (3, 23):
            pen.ellipse((x - 3, 19, x + 3, 25), fill=hexed(STONE[2]), outline=hexed(STONE[0]))
            pen.point((x - 1, 21), fill=hexed(STONE[3]))

        frames.append(finished(stack(28, 26, [(picture, 0, 0), (pot, 14 - pot.width // 2, 4)])))

    return frames


def spout():
    """A thread of water off a bamboo pipe, held on a forked stick, into the jar."""
    jar = sized(cut('breakables-crates', 0), height=18)
    frames = []
    for beat in range(4):
        picture, pen = canvas(48, 48)
        pole(pen, [(8, 47), (9, 20)], WOOD, 3)
        pole(pen, [(9, 22), (5, 15)], WOOD, 2)
        pole(pen, [(9, 22), (13, 16)], WOOD, 2)
        pole(pen, [(0, 12), (32, 20)], BAMBOO, 4)
        for x in (10, 22):
            pen.line([(x, 14 + x // 4 - 3), (x, 14 + x // 4 + 1)], fill=hexed(BAMBOO[0]))

        picture.alpha_composite(jar, (28, 48 - jar.height))
        top, foot = 23, 48 - jar.height + 1
        pen.line([(34, 21), (36, top), (36, foot)], fill=hexed(WATER[1]), width=1)
        for y in range(top + beat * 2 % 8, foot, 8):
            pen.line([(36, y), (36, min(y + 2, foot))], fill=hexed(WATER[2]))

        for side in (-1, 1):
            pen.point((36 + side * (1 + (beat + (side > 0)) % 3), foot - (beat + side) % 2), fill=hexed(WATER[2]))

        frames.append(finished(picture))

    return frames


def jars_stand():
    """Water jars on their stand, a coconut dipper beside."""
    bench = squeezed(cut('dress-village', 4), 34, 12)
    jar = sized(cut('breakables-crates', 0), height=15)
    lidded = sized(cut('tile-baray-dress', 9), height=12)
    dipper = sized(cut('tile-baray-dress', 8), height=6)
    picture = stack(36, 28, [(bench, 1, 16), (jar, 4, 2), (lidded, 17, 5), (dipper, 24, 11)])

    return [finished(picture)]


def plough():
    picture, pen = canvas(48, 27)
    pole(pen, [(46, 8), (30, 14), (14, 17)], WOOD, 3)
    pole(pen, [(6, 2), (10, 9), (13, 18), (12, 24)], WOOD, 3)
    pole(pen, [(12, 24), (26, 26)], WOOD, 2)
    pen.polygon([(22, 23), (31, 26), (22, 26)], fill=hexed('#8c94a0'), outline=hexed('#22242c'))
    pen.line([(23, 24), (28, 25)], fill=hexed('#d0d8d8'))
    pole(pen, [(43, 9), (45, 18)], WOOD, 2)
    for x, y in ((12, 17), (30, 14)):
        pen.line([(x - 1, y - 2), (x + 1, y + 2)], fill=hexed(ROPE[2]), width=2)

    return [finished(picture)]


def mortar():
    """A rice mortar with its long pestle leaning in it."""
    picture, pen = canvas(22, 34)
    pole(pen, [(17, 2), (8, 20)], WOOD, 3)
    pen.polygon([(2, 16), (17, 16), (14, 25), (16, 33), (3, 33), (5, 25)], fill=hexed(WOOD[2]), outline=hexed(WOOD[0]))
    pen.line([(3, 17), (16, 17)], fill=hexed(WOOD[3]))
    pen.line([(4, 19), (6, 25), (4, 32)], fill=hexed(WOOD[3]))
    pen.line([(14, 19), (13, 25), (14, 32)], fill=hexed(WOOD[1]), width=2)
    pen.line([(5, 25), (14, 25)], fill=hexed(WOOD[0]))
    pen.line([(5, 26), (14, 26)], fill=hexed(WOOD[3]))

    return [finished(picture)]


def mooring(posts, width):
    picture, pen = canvas(width, 34)
    for x, top in posts:
        pole(pen, [(x, 33), (x, top + 1)], WOOD, 5)
        pen.ellipse((x - 3, top - 1, x + 3, top + 2), fill=hexed(WOOD[3]), outline=hexed(WOOD[0]))
        for y in (top + 7, top + 10):
            pen.line([(x - 3, y), (x + 3, y + 1)], fill=hexed(ROPE[2]), width=2)
            pen.line([(x - 3, y + 2), (x + 3, y + 3)], fill=hexed(ROPE[1]))

    for (x, top), (next_x, next_top) in zip(posts, posts[1:]):
        middle = (x + next_x) // 2
        pen.line([(x + 3, top + 9), (middle, max(top, next_top) + 17), (next_x - 3, next_top + 9)], fill=hexed(ROPE[0]),
                 width=3)
        pen.line([(x + 3, top + 9), (middle, max(top, next_top) + 17), (next_x - 3, next_top + 9)], fill=hexed(ROPE[2]))

    return [finished(picture)]


def sledge():
    """The camp's sledge with three dressed blocks roped under a slip of tarp: a raider's cover."""
    picture, pen = canvas(56, 40)
    for block, x, y in ((stone_block(22, 17), 6, 16), (stone_block(21, 15), 29, 18), (stone_block(24, 14), 14, 3)):
        picture.alpha_composite(block, (x, y))

    pen.polygon([(12, 5), (22, 0), (37, 1), (42, 9), (36, 8), (31, 13), (27, 6), (19, 8)], fill=hexed('#d8b060'),
                outline=hexed('#4a3020'))
    pen.line([(14, 5), (22, 2), (35, 2)], fill=hexed('#f4d890'))
    for path in ([(9, 33), (20, 3)], [(47, 33), (33, 2)]):
        pen.line(path, fill=hexed(ROPE[0]), width=3)
        pen.line(path, fill=hexed(ROPE[2]))

    pole(pen, [(2, 37), (46, 37), (51, 35), (54, 29)], WOOD, 4)
    for x in (10, 28, 45):
        pole(pen, [(x, 36), (x, 33)], WOOD, 3)

    return [finished(picture)]


def cart_axle():
    """The middle cart of the ford under its loose boards: two wheels and the axle left of it."""
    picture, pen = canvas(58, 32)
    pole(pen, [(8, 14), (50, 14)], WOOD, 3)
    pole(pen, [(29, 14), (29, 2)], WOOD, 3)
    pole(pen, [(14, 3), (44, 3)], WOOD, 2)
    wheel(pen, 14, 18, 13)
    wheel(pen, 43, 19, 12)
    for x, wide in ((0, 29), (28, 29)):
        pen.polygon([(x, 31), (x + 8, 25), (x + 18, 24), (x + wide, 31)], fill=hexed('#96684a'), outline=hexed('#5a3428'))
        pen.line([(x + 9, 26), (x + 17, 25)], fill=hexed('#c89c74'))

    return [finished(picture)]


def stone_block(width, height):
    picture, pen = canvas(width, height)
    pen.rectangle((0, 0, width - 1, height - 1), fill=hexed('#a49a78'), outline=hexed(STONE[0]))
    pen.line([(1, 1), (width - 2, 1)], fill=hexed('#d8ccA0'))
    pen.line([(1, 1), (1, height - 2)], fill=hexed('#d8cca0'))
    pen.rectangle((width - 5, 2, width - 2, height - 2), fill=hexed('#5c6660'))
    pen.line([(2, height - 2), (width - 2, height - 2)], fill=hexed('#5c6660'))
    for x, y in ((6, 6), (13, 9), (18, 4), (9, 13)):
        pen.line([(x, y), (x + 2, y)], fill=hexed('#c49448'))

    return picture


def crane_frame(swing):
    """The raiders' timber crane: two braced legs, a long arm, a block of the temple on its rope."""
    picture, pen = canvas(92, 118)
    pole(pen, [(22, 117), (34, 16)], WOOD, 6)
    pole(pen, [(48, 117), (36, 16)], WOOD, 6)
    pole(pen, [(2, 117), (33, 50)], WOOD, 4)
    pole(pen, [(27, 84), (43, 84)], WOOD, 4)
    pole(pen, [(10, 34), (35, 14), (86, 8)], WOOD, 5)
    pole(pen, [(35, 2), (35, 20)], WOOD, 4)
    pen.line([(35, 2), (86, 7)], fill=hexed(ROPE[1]))
    pen.line([(35, 2), (10, 33)], fill=hexed(ROPE[1]))
    pen.line([(10, 33), (8, 112)], fill=hexed(ROPE[2]))
    for x, y in ((35, 14), (86, 9), (34, 50), (35, 84)):
        pen.line([(x - 3, y - 3), (x + 3, y + 3)], fill=hexed(ROPE[2]), width=2)
        pen.line([(x - 3, y + 1), (x + 1, y + 4)], fill=hexed(ROPE[1]))

    pen.ellipse((80, 9, 90, 19), fill=hexed(WOOD[2]), outline=hexed(WOOD[0]))
    pen.ellipse((83, 12, 87, 16), fill=hexed(WOOD[0]))
    hook = 85 + swing
    pen.line([(85, 19), (hook, 58)], fill=hexed(ROPE[0]), width=3)
    pen.line([(85, 19), (hook, 58)], fill=hexed(ROPE[2]))
    pen.line([(hook - 12, 68), (hook, 57), (hook + 6, 68)], fill=hexed(ROPE[2]), width=2)
    picture.alpha_composite(stone_block(24, 18), (hook - 17, 66))
    for x in (hook - 12, hook + 1):
        pen.line([(x, 66), (x, 84)], fill=hexed(ROPE[1]), width=2)

    return finished(picture)


def pieces():
    return {
        'br-cook-fire': cook_fire(),
        'br-spout': spout(),
        'br-jars-stand': jars_stand(),
        'br-plough': plough(),
        'br-mortar': mortar(),
        'br-cart-axle': cart_axle(),
        'cw-mooring-post': mooring([(6, 8)], 13),
        'cw-mooring-rope': mooring([(5, 10), (38, 4)], 45),
        'hide-sledge': sledge(),
        'cw-crane': [crane_frame(swing) for swing in (0, 1, 2, 1, 0, -1, -2, -1)],
    }
