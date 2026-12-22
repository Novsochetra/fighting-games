"""What lives here (`dress/<name>-<frame>.png`), at the game's scale, frames of one creature all on one
canvas and lined up by its feet or its beak:

    dove-0..5       at rest, a twitch, wings up, half down, level, preening
    hornbill-sit-0..1   egret-0..2 standing, stalking, stooping (in flight: fx/, sp_layers_west_fx.py)      kingfisher-0..3   perched, a bob, two of its dive
    bee-eater-0..1  oxen-0..5 breathing, grazing, startled      monitor-0..3   squirrel-0..3   gecko-0..2
    frog-0..2       dragonfly-0..1   butterfly-0..2   butterfly-pale-0..2   ants-0..3 on their root   hare-0..1   snake-0..1

    python3 sp_life.py [--look]
"""
import numpy as np
from PIL import Image
from scipy import ndimage

import sp_art as art
from sp_dress_kit import biggest, clean, dice, folded, main, sized, toned, trimmed
from sp_frog import on_an_olive_leaf
from sp_roots import FIG_ROOT, strand
from sp_zone_moat_bits import unblacked

BIRDS, SMALL = 'sp-life-birds', 'sp-life-small'
INK = (24, 30, 40)


def inked(image):
    # a dark red fringe left on a cool creature's outline is outline
    values = np.asarray(image).copy()
    solid = values[..., 3] > 0
    edge = solid & ~ndimage.binary_erosion(solid, np.ones((3, 3)))
    red, green, blue = (values[..., i].astype(int) for i in range(3))
    values[edge & (red > green + 22) & (red > blue + 8) & (red + green + blue < 330), :3] = INK

    return Image.fromarray(values, 'RGBA')


def pose(sheet, box, *, sat=0.86, light=0.98, ink=False, navy=False, scale=1.0, cover=0.5):
    image = trimmed(biggest(art.keyed(sheet, box, leaves=False)))
    image = inked(image) if ink else image

    return trimmed(clean(sized(toned(image, sat, light), scale=scale, cover=cover), navy))


def beak(image):
    solid = np.asarray(image)[..., 3] > 0
    x = int(np.nonzero(solid.any(axis=0))[0].max())

    return x, int(np.nonzero(solid[:, x])[0].mean())


def feet(image):
    solid = np.asarray(image)[..., 3] > 0

    return 0, int(np.nonzero(solid.any(axis=1))[0].max())


def lined_up(name, images, by=feet, colours=16, first=0):
    marks = [by(image) for image in images]
    left, top = max(x for x, _ in marks), max(y for _, y in marks)
    width = left + max(image.width - x for image, (x, _) in zip(images, marks))
    height = top + max(image.height - y for image, (_, y) in zip(images, marks))
    sheets = []
    for image, (x, y) in zip(images, marks):
        sheet = Image.new('RGBA', (width, height))
        sheet.alpha_composite(image, (left - x, top - y))
        sheets.append(sheet)

    palette = art.palette_of(sheets, colours)

    return {f'{name}-{first + i}': art.onto(sheet, palette) for i, sheet in enumerate(sheets)}


def moved(image, box, dx, dy):
    # part of a creature moved by a pixel, what it leaves keeping its old colour
    part = image.crop(box)
    out = image.copy()
    out.alpha_composite(part, (max(0, box[0] + dx), max(0, box[1] + dy)))

    return out


def breathing(image, belly):
    # its back rises a pixel: the row at `belly` comes twice
    values = np.asarray(image)

    return Image.fromarray(np.concatenate([values[:belly], values[belly - 1:]]), 'RGBA')


def legged(image):
    # a wader's one thin leg is lost as it is made smaller: it is drawn again up to its body
    out = image.copy()
    solid = np.asarray(image)[..., 3] > 0
    foot = int(np.nonzero(solid.any(axis=1))[0].max())
    x = int(np.nonzero(solid[foot])[0].mean())
    body = int(np.nonzero(solid.sum(axis=1) > image.width * 0.35)[0].max())
    for y in range(body, foot + 1):
        out.putpixel((x, y), (*INK, 255))

    for step in (0, 1, 2):
        out.putpixel((min(image.width - 1, x + step), foot), (*INK, 255))

    return out


def doves():
    scale = 0.29
    rest, level, up, half = (pose('sp-life-doves', box, scale=scale) for box in
                             ((36, 159, 352, 582), (335, 272, 773, 506), (749, 90, 1145, 534), (1109, 153, 1531, 491)))
    head = (rest.width // 2, 0, rest.width, 6)
    twitch = moved(rest, head, 1, 0)
    preen = moved(rest, head, -1, 1)
    sitting = lined_up('dove', [rest, twitch, preen])
    flying = lined_up('dove', [up, half, level], beak)

    return {'dove-0': sitting['dove-0'], 'dove-1': sitting['dove-1'], 'dove-2': flying['dove-0'], 'dove-3': flying['dove-1'],
            'dove-4': flying['dove-2'], 'dove-5': sitting['dove-2']}


def birds():
    sit = pose(BIRDS, (1114, 40, 1343, 380), scale=0.46, sat=0.8)
    tall, low = (pose(BIRDS, box, scale=0.5, cover=0.3) for box in ((32, 395, 277, 704), (251, 448, 468, 704)))
    fisher, dive = (pose(BIRDS, box, scale=0.52, navy=True) for box in ((820, 479, 959, 662), (970, 465, 1144, 702)))
    eater = pose(BIRDS, (1158, 454, 1342, 749), scale=0.52, sat=0.6)

    return {
        **lined_up('hornbill-sit', [sit, moved(sit, (0, 0, round(sit.width * 0.6), 9), -1, 0)]),
        **lined_up('egret', [legged(one) for one in (tall, moved(tall, (0, 0, tall.width, 8), 1, 0), low)]),
        **lined_up('kingfisher', [fisher, moved(fisher, (0, 0, fisher.width, 6), 0, 1)]),
        **lined_up('kingfisher', [dive, moved(dive, (0, 0, dive.width // 2, dive.height // 2), -1, 0)], beak, first=2),
        **lined_up('bee-eater', [eater, moved(eater, (0, 0, eater.width, 6), 1, 0)]),
    }


# the front ox is a bullock: what was painted under its belly takes the shade of the leg behind it
UNDER = [(12, 34, 21, 47), (96, 34, 105, 47), (175, 34, 187, 47)]


def oxen():
    sheet = np.asarray(art.keyed('sp-life-oxen', (15, 160, 1560, 531), leaves=False)).copy()
    for left, top, right, bottom in UNDER:
        part = sheet[top:bottom, left:right]
        red, green = part[..., 0].astype(int), part[..., 1].astype(int)
        rosy = (part[..., 3] > 0) & (red > green + 14)
        part[rosy, :3] = (50, 78, 104)

    herd = [trimmed(inked(one)) for _, one in art.pieces(Image.fromarray(sheet, 'RGBA'), join=0, share=0.3)]
    stand, graze = (trimmed(clean(sized(toned(one, 0.82, 0.97), scale=0.7))) for one in herd[:2])
    belly = round(stand.height * 0.55)
    up = breathing(stand, belly)
    ear = moved(stand, (round(stand.width * 0.52), 6, round(stand.width * 0.62), 16), 0, 1)
    start = moved(up, (round(up.width * 0.55), 0, up.width, round(up.height * 0.5)), 1, 0)

    herd = [warmed(one) for one in (stand, up, ear, graze, breathing(graze, belly), start)]

    return lined_up('oxen', herd, colours=24)


def warmed(image):
    # white zebu in a gold morning: their white to cream, their blue shade to the kit's grey teal
    values = np.asarray(image).astype(float)
    grey = values[..., :3] @ (0.3, 0.59, 0.11)
    cool = values[..., 2] > values[..., 0] + 8
    values[cool, :3] = values[cool, :3] * 0.3 + grey[cool, None] * (0.68, 0.68, 0.6)
    values[grey > 175, :3] *= (0.94, 0.9, 0.8)
    values[values[..., 3] == 0] = 0

    return Image.fromarray(np.clip(np.rint(values), 0, 255).astype(np.uint8), 'RGBA')


def small_things():
    walk, low = pose(SMALL, (40, 179, 286, 283), scale=0.8), pose(SMALL, (299, 203, 537, 278), scale=0.8)
    gecko = pose(SMALL, (542, 190, 773, 273), scale=0.42)
    sit, sit_two, run = (pose(SMALL, box, scale=0.4) for box in ((785, 125, 933, 278), (970, 125, 1119, 278), (1156, 131, 1333, 267)))
    frog = on_an_olive_leaf(pose(SMALL, (47, 339, 243, 463), scale=0.42, sat=0.7))
    closed, wide = (pose(SMALL, box, scale=0.32) for box in ((270, 317, 390, 457), (411, 340, 555, 457)))
    dart, dart_up = (pose(SMALL, box, scale=0.46, navy=True) for box in ((571, 338, 764, 463), (792, 316, 933, 463)))
    hare = pose(SMALL, (1157, 487, 1301, 660), scale=0.48)
    snake = pose(SMALL, (787, 536, 1132, 658), scale=0.5, sat=0.6)

    upright = gecko.rotate(90, expand=True)
    pale = [toned(one, 0.25, 1.1, (244, 236, 206), 0.35) for one in (closed, wide)]

    return {
        **lined_up('monitor', [walk, moved(walk, (round(walk.width * 0.7), 0, walk.width, walk.height // 2), 0, 1), low, moved(low, (0, 0, low.width // 4, low.height), 0, -1)]),
        **lined_up('gecko', [upright, moved(upright, (0, 0, upright.width, upright.height // 3), 1, 0), moved(upright, (0, upright.height * 2 // 3, upright.width, upright.height), 1, 0)]),
        **lined_up('squirrel', [sit, sit_two, moved(sit, (sit.width // 2, 0, sit.width, sit.height // 2), 0, 1), run]),
        **lined_up('frog', [frog, breathing(frog, frog.height // 2), moved(frog, (frog.width // 2, 0, frog.width, 5), 0, 1)]),
        **lined_up('butterfly', [closed, wide, closed.resize((max(3, closed.width // 2), closed.height), Image.Resampling.NEAREST)]),
        **lined_up('butterfly-pale', [pale[0], pale[1], pale[0].resize((max(3, closed.width // 2), closed.height), Image.Resampling.NEAREST)]),
        **lined_up('dragonfly', [unblacked(dart, '#2a4c58'), unblacked(dart_up, '#2a4c58')], beak),
        **lined_up('hare', [hare, moved(hare, (0, 0, hare.width, hare.height // 3), 1, 0)]),
        **lined_up('snake', [snake, moved(snake, (snake.width * 2 // 3, 0, snake.width, snake.height), 1, 0)]),
    }


def ants(width=44):
    # weaver ants going one way along a root that lies on the ground, a leaf over each
    root = np.zeros((width, 9, 4), np.uint8)
    strand(root, dice('ant-root'), 2, 0, width, 5, FIG_ROOT, 0.25, 0.0)
    bough = Image.fromarray(root, 'RGBA').rotate(-90, expand=True)
    frames = []
    for beat in range(4):
        out = Image.new('RGBA', (width, 15))
        out.alpha_composite(bough, (0, 6))
        solid = np.asarray(out)[..., 3] > 0
        for i in range(5):
            x = (i * 9 + beat * 9 // 4 + 1) % (width - 4)
            column = np.nonzero(solid[:, min(width - 1, x + 1)])[0]
            if len(column):
                y = int(column.min())
                for dx, dy, tone in ((0, -1, (140, 52, 36)), (1, -1, (96, 38, 34)), (2, -1, (150, 60, 40)), (beat % 2, 0, (74, 34, 32)), (2 - beat % 2, 0, (74, 34, 32))):
                    out.putpixel((x + dx, max(0, y + dy)), (*tone, 255))

                for dx, dy, tone in ((0, -3, (150, 152, 78)), (1, -3, (118, 124, 62)), (1, -4, (168, 166, 84)), (2, -4, (118, 124, 62))) if i % 2 == 0 else ():
                    out.putpixel((x + dx, max(0, y + dy)), (*tone, 255))

        frames.append(folded(out))

    return {f'ants-{i}': frame for i, frame in enumerate(frames)}


def build():
    return {**doves(), **birds(), **oxen(), **small_things(), **ants()}


if __name__ == '__main__':
    main(build, 'life', scale=4)
