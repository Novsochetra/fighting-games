"""What stands in and beside the water, and the carved stone that only watches: serpent ends and
their rail, the drowned gate, lotus on long stems, sunk mossy blocks, reeds.
"""
import numpy as np

from bc_dress_morning_tools import (canvas, cut, despeckled, finished, hexed, mirrored, ordered, sized,
                                    stack, swapped)

GREYS = ('#2c3438', '#46545a', '#64706c', '#848c7c', '#a8a890', '#cac4a4')
MOSS = ('#23413a', '#4c6a3a', '#7c9040', '#b4bc58')


def weathered(red, green, blue):
    """The red and the green patches the order painted on the gate."""
    patch_red = (red > green * 1.35) & (red > 70)
    patch_green = (green > red * 1.12) & (green > blue * 1.05)

    return patch_red | patch_green


def gate():
    """The gate stands to its sill in the moat; the egrets on it keep their white."""
    whole = despeckled(ordered('drowned-gate', (0, 0, 1254, 1254), 150), 20)
    grey = swapped(whole, weathered, GREYS)

    return {'mt-gate': [finished(grey)]}


def serpents():
    left = finished(ordered('serpent-heads', (60, 40, 495, 674), 92))
    rail = finished(ordered('serpent-heads', (568, 390, 1610, 674), 42))

    return {
        'cw-serpent-head': [left],
        'cw-serpent-head-east': [mirrored(left)],
        'cw-serpent-rail': [rail],
    }


def stem(pen, x, top, foot, lean):
    pen.line([(x + lean, top), (x, (top + foot) // 2), (x, foot)], fill=hexed(MOSS[0]), width=1)
    pen.line([(x + lean + 1, top), (x + 1, (top + foot) // 2), (x + 1, foot)], fill=hexed(MOSS[1]))


def lotus(heads, pads, width, height, line):
    """Flowers and buds over the water on their stems, pads lying on the line `line`; what is under
    the line are the stems going down into the clear water."""
    pad_wide = finished(sized(cut('life-water', 4), width=22))
    pad_small = finished(sized(cut('life-water', 1), width=15))
    bud = finished(sized(cut('life-water', 8), height=13))
    flower = finished(sized(cut('life-water', 10), height=14))
    frames = []
    for lean in (0, 1):
        picture, pen = canvas(width, height)
        for x, top, _ in heads:
            stem(pen, x, top + 6, height - 1, lean)

        for x, wide in pads:
            stem(pen, x + 6, line, height - 3, 0)

        for x, wide in pads:
            pad = pad_wide if wide else pad_small
            flat = pad.resize((pad.width, max(5, pad.height // 2)), 0)
            picture.alpha_composite(flat, (x, line - flat.height // 2))

        for x, top, open_ in heads:
            head = flower if open_ else bud
            picture.alpha_composite(head, (max(0, x + lean - head.width // 2), top))

        frames.append(finished(picture))

    return frames


def lotus_beds():
    return {
        'mt-lotus': lotus(((14, 2, True), (30, 10, False), (42, 6, True)), ((0, True), (24, False), (34, True)),
                          60, 46, 24),
        'mt-lotus-few': lotus(((10, 4, False), (21, 0, True)), ((0, False), (16, True)), 40, 42, 22),
        'mt-lotus-tall': lotus(((12, 0, False), (24, 6, True), (36, 2, False)), ((2, True), (28, False)), 48, 58, 34),
    }


def sunk_block(width, height, moss):
    """A fallen block of the revetment, mossed on its shoulder."""
    picture, pen = canvas(width, height)
    pen.polygon([(1, 3), (3, 1), (width - 4, 0), (width - 1, 3), (width - 1, height - 1), (0, height - 1)],
                fill=hexed('#848c7c'), outline=hexed('#22242c'))
    pen.line([(3, 2), (width - 4, 1)], fill=hexed('#cac4a4'))
    pen.line([(1, 4), (1, height - 2)], fill=hexed('#a8a890'))
    pen.rectangle((width - 6, 3, width - 2, height - 2), fill=hexed('#46545a'))
    pen.line([(width // 2, 3), (width // 2 - 1, height - 2)], fill=hexed('#46545a'))
    pen.line([(3, height - 3), (width - 6, height - 3)], fill=hexed('#64706c'))
    # the grain of the sandstone: pits and lit grains, the same at every build
    chance = np.random.default_rng(width * height)
    for _ in range(width * height // 22):
        x, y = int(chance.integers(2, width - 7)), int(chance.integers(3, height - 2))
        pen.point((x, y), fill=hexed(('#64706c', '#a8a890', '#64706c')[(x + y) % 3]))

    pen.line([(width // 4, 3), (width // 4 + 2, height // 2), (width // 4, height // 2 + 2)], fill=hexed('#46545a'))
    for x, deep in moss:
        pen.polygon([(x - 4, 2), (x + 4, 1), (x + 3, 3), (x + 1, deep), (x - 1, 4), (x - 3, deep - 2)],
                    fill=hexed(MOSS[1]))
        pen.line([(x - 3, 1), (x + 2, 1)], fill=hexed(MOSS[2]))
        pen.point((x - 1, 0), fill=hexed(MOSS[3]))

    return [finished(picture)]


def blocks():
    return {
        'mt-block': sunk_block(30, 17, ((6, 9), (22, 7))),
        'mt-block-low': sunk_block(40, 11, ((30, 8),)),
        'mt-block-tall': sunk_block(20, 26, ((8, 14),)),
    }


def leaves_of_the_edge():
    reeds = sized(cut('tile-cause-dress-r2', 11), height=26)
    lily = sized(cut('life-water', 14), width=30)
    pads = stack(52, 12, [(sized(cut('life-water', 4), width=22).resize((22, 7), 0), 0, 5),
                          (sized(cut('life-water', 1), width=15).resize((15, 5), 0), 18, 7),
                          (sized(cut('life-water', 4), width=18).resize((18, 6), 0), 33, 4)])

    return {
        'cw-reeds': [finished(reeds)],
        'mt-lily': [finished(lily)],
        'mt-pads': [finished(pads)],
    }


def drips():
    """Drops off the gate and the bank, and the ring one makes."""
    frames = []
    for beat in range(6):
        picture, pen = canvas(15, 40)
        if beat < 4:
            y = 2 + beat * 9
            pen.line([(7, y), (7, y + 3)], fill=hexed('#9cd8c4'))
            pen.point((7, y + 4), fill=hexed('#e0f4e8'))
        else:
            wide = 3 + (beat - 4) * 3
            pen.arc((7 - wide, 36, 7 + wide, 39), 0, 360, fill=hexed('#d8f4e0' if beat == 4 else '#6cc0ac'))

        frames.append(finished(picture))

    return {'mt-drip': frames}


def pieces():
    return {**gate(), **serpents(), **lotus_beds(), **blocks(), **leaves_of_the_edge(), **drips()}
