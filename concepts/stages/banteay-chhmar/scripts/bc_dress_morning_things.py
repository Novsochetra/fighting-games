"""The middle things of a village at its work and of the raiders' camp on the causeway, each brought
to its size beside a hero of 30 w: a jar at his knee, a gong's beam at his chin.
"""
from bc_dress_morning_tools import ROPE, canvas, cut, finished, hexed, pole, sized
from bc_dress_morning_works import stone_block


def small(name, index, height):
    return [finished(sized(cut(name, index), height=height))]


def household():
    return {
        'br-jar': small('breakables-crates', 0, 14),
        'br-jar-big': small('breakables-crates', 0, 20),
        'br-jar-lidded': small('tile-baray-dress', 9, 13),
        'br-jar-stack': small('dress-village', 5, 27),
        'br-pot-stones': small('tile-baray-dress', 2, 15),
        'br-stove': small('dress-village', 8, 22),
        'br-rice-tray': small('dress-village', 3, 9),
        'br-tub': small('dress-village', 7, 11),
        'br-winnow': small('dress-village-r2b', 1, 30),
        'br-spinning': small('dress-village', 0, 30),
        'br-drum': small('dress-village', 1, 23),
        'br-gong-stand': small('dress-village', 2, 29),
        'br-bench': small('dress-village', 4, 12),
    }


def harvest():
    return {
        'br-basket-tipped': small('tile-baray-dress', 0, 13),
        'br-coil': small('tile-baray-dress', 10, 8),
        'br-sheaf': small('tile-baray-dress', 4, 19),
        'br-rack-sticks': small('tile-baray-dress', 6, 20),
        'br-paddle': small('tile-baray-dress', 7, 30),
        'br-dipper': small('tile-baray-dress', 8, 7),
        'br-chillies': small('tile-baray-dress', 11, 9),
        'br-cotton': small('tile-baray-dress', 5, 9),
        'br-pods': small('tile-baray-dress', 3, 24),
        'br-fruit': small('dress-offerings', 5, 18),
        'br-hen-brood': small('dress-village', 6, 16),
    }


def camp():
    """The raiders' loading place: crates of straw, sledges, tarps, tackle."""
    return {
        'cw-crate-open': small('dress-raiders', 0, 25),
        'cw-crates': small('dress-raiders', 2, 27),
        'cw-saw-rack': small('dress-raiders', 4, 32),
        'cw-tool-rack': small('dress-raiders-r2b', 4, 32),
        'cw-sledge-stone': small('dress-raiders', 6, 21),
        'cw-tackle': small('dress-raiders-r2b', 1, 34),
        'cw-sacks': small('dress-raiders-r2b', 5, 17),
        'cw-sack': small('dress-raiders', 7, 17),
        'cw-rolls': small('dress-raiders', 5, 12),
        'cw-rope-gear': small('dress-raiders', 9, 17),
        'cw-tarp-tent': small('dress-raiders', 8, 40),
        'cw-tarp-shade': small('dress-raiders-r2b', 7, 38),
        'cw-mallet': small('tile-cause-dress', 8, 16),
        'cw-rope': small('tile-cause-dress', 5, 11),
        'cw-hook-rope': small('tile-cause-dress', 3, 8),
        'cw-oil-lamp-stone': small('tile-cause-dress', 9, 12),
        'cw-post-rope': small('tile-cause-dress-r2', 4, 22),
        'cw-bollard': small('tile-cause-dress-r2', 10, 13),
    }


def stones():
    """Fallen stone, cut flat to the eye: the painting's three-quarter blocks are left out."""
    return {
        'cw-block': [finished(stone_block(22, 15))],
        'cw-cobbles': small('tile-cause-dress-r2', 9, 7),
    }


def guardians():
    return {
        'cw-lion': small('cause-near', 0, 34),
        'cw-lotus-tall': small('cause-near', 3, 48),
        'cw-grass-stool': small('cause-near', 4, 22),
        'cw-hoist-frame': small('cause-near', 2, 22),
        'cw-lantern-crook': small('cause-near', 5, 66),
    }


def fern():
    """Fronds off one root, arching to both sides."""
    picture, pen = canvas(30, 17)
    for tip_x, tip_y, ink in ((1, 10, '#4c6a3a'), (5, 3, '#7c9040'), (14, 0, '#4c6a3a'), (23, 2, '#9aa844'),
                              (28, 9, '#7c9040')):
        middle = ((15 + tip_x) // 2, tip_y - 1 if tip_y > 4 else tip_y + 3)
        pen.line([(15, 16), middle, (tip_x, tip_y)], fill=hexed('#23413a'))
        for share in (0.3, 0.55, 0.8, 1.0):
            x = 15 + (tip_x - 15) * share
            y = 16 + (tip_y - 16) * min(1, share * 1.35)
            pen.line([(x - 2, y + 1), (x, y), (x + 2, y + 1)], fill=hexed(ink))

    return {'cw-fern': [finished(picture)]}


def covers():
    """The fallen lump of paving under the camp's tarp: roped at two places, stones on its hem."""
    picture, pen = canvas(56, 38)
    cloth = [(2, 34), (6, 17), (13, 7), (22, 5), (30, 9), (40, 1), (47, 10), (51, 23), (54, 34)]
    pen.polygon(cloth, fill=hexed('#c49448'), outline=hexed('#4a2c1c'))
    pen.polygon([(30, 10), (40, 2), (46, 11), (50, 23), (53, 33), (38, 33), (35, 20)], fill=hexed('#96684a'))
    pen.polygon([(7, 16), (14, 7), (22, 5), (27, 8), (16, 14), (10, 24), (4, 31)], fill=hexed('#e8c074'))
    pen.line([(14, 8), (21, 6), (29, 9), (40, 4)], fill=hexed('#fbe498'))
    for path in ([(27, 9), (22, 20), (23, 33)], [(30, 9), (36, 21), (33, 33)], [(13, 12), (16, 22), (12, 33)]):
        pen.line(path, fill=hexed('#8a5a2c'))

    for x, lean in ((19, -2), (41, 2)):
        pole(pen, [(x, 5 if x < 30 else 3), (x + lean, 33)], ROPE, 1)

    for x, wide in ((0, 10), (17, 8), (31, 9), (46, 9)):
        pen.ellipse((x, 31, x + wide, 37), fill=hexed('#7c887c'), outline=hexed('#22242c'))
        pen.line([(x + 2, 32), (x + wide - 3, 32)], fill=hexed('#b8bc9c'))

    return {'hide-tarp': [finished(picture)]}


def pieces():
    return {**household(), **harvest(), **camp(), **stones(), **guardians(), **fern(), **covers()}
