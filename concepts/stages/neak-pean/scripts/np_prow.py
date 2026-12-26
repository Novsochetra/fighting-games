"""The Prow Bearer's sheet, cut from ChatGPT's paintings of him (../chatgpt/rework/p-*.png).

    ~/flux3-env/bin/python np_prow.py [--look <folder>]

writes assets/sprites/enemies/prow.png: his rows, the rows without his board and those of what he
drops (np_prow_strips.py), then for each stage of the board's wear the worn board alone, to lie over his
rows frame for frame where it stands upright. `tools/pack_enemy_sheets.py prow` then packs what the game
loads. A pose painted again drops in under its picture's name: only np_prow_poses.py needs another look.
"""
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageOps

from np_art import GAME
from np_fit import onto
from np_prow_board import BACK, UPRIGHT, board, held, over_gaps, pose, trimmed
from np_prow_inks import INKS
from np_prow_poses import POSES
from np_prow_strips import HIS, PLAIN, STAGES

SHEETS = GAME / 'sprites/enemies'
# the frame and the spot his feet stand on, the row his soles are in, as neak-pean-sheets.js has them
SIZE, FEET = (160, 118), (72, 110)


def pasted(frame, picture, ahead, down):
    """`ahead` and `down`: where the picture's first pixel lies from his feet."""
    box = picture.getbbox()
    if not box:
        return

    left, top = FEET[0] + ahead + box[0], FEET[1] + 1 + down + box[1]
    right, foot = left + box[2] - box[0], top + box[3] - box[1]
    if min(left, top) < 1 or right >= SIZE[0] or foot >= SIZE[1]:
        raise SystemExit(f'a picture at {(left, top, right, foot)} leaves the frame')

    frame.alpha_composite(picture.crop(box), (left, top))


def add_upright(frame, name, ahead, stage):
    _, (spot, floor), _ = pose(name)
    man, left, front = held(name)
    wood = board(stage)
    pasted(frame, man, ahead - spot, -floor)
    pasted(frame, wood, ahead + left - BACK.get(stage, 0), -wood.height - UPRIGHT[name].lift)
    pasted(frame, front, ahead - spot, -floor)


def thing(name, stage):
    picture = trimmed(name)
    has_worn = stage and f'{stage}{name.title()}' in POSES

    return over_gaps(picture, trimmed(f'{stage}{name.title()}')) if has_worn else picture


def add_thing(frame, part, stage):
    picture = thing(part.name, stage)
    picture = ImageOps.mirror(picture) if part.mirrored else picture
    picture = ImageOps.flip(picture) if part.upended else picture
    over = part.over if isinstance(part.over, int) else part.over[1] - picture.height // 2
    pasted(frame, picture, part.ahead - picture.width // 2, -picture.height - over)


def add_figure(frame, part):
    figure, (spot, floor), _ = pose(part.name)
    pasted(frame, figure, part.ahead - spot, -floor - part.over)


def is_thing(name):
    return name in ('whole', 'slants', 'leans', 'lies', 'bareback') or name.startswith(('oar', 'upper', 'lower'))


def drawn(parts, stage=None):
    frame = Image.new('RGBA', SIZE)
    for part in parts:
        if is_thing(part.name):
            add_thing(frame, part, stage)
        elif part.name in UPRIGHT:
            add_upright(frame, part.name, part.ahead, stage)
        else:
            add_figure(frame, part)

    return frame


def only_new(worn, plain):
    pixels = np.asarray(worn).copy()
    pixels[(pixels == np.asarray(plain)).all(-1)] = 0

    return Image.fromarray(pixels)


def rows():
    strips = [*HIS.values(), *PLAIN.values()]
    plain = [[drawn(parts) for parts in strip] for strip in strips]
    worn = [[only_new(drawn(parts, stage), drawn(parts)) for parts in strip] for stage in STAGES for strip in HIS.values()]

    return [*plain, *worn]


def sheet_of(frames):
    sheet = Image.new('RGBA', (SIZE[0] * max(map(len, frames)), SIZE[1] * len(frames)))
    for row, strip in enumerate(frames):
        for column, frame in enumerate(strip):
            sheet.paste(frame, (column * SIZE[0], row * SIZE[1]))

    return sheet


def indexed(picture, palette):
    """An indexed PNG, its first colour clear, as the packer keeps them."""
    pixels = np.asarray(picture)
    solid = pixels[..., 3] > 0
    out = np.zeros(solid.shape, np.uint8)
    for place, colour in enumerate(palette, start=1):
        out[solid & (pixels[..., :3] == colour).all(-1)] = place

    image = Image.fromarray(out, 'P')
    image.putpalette([0, 0, 0, *palette.ravel().tolist()] + [0] * (765 - palette.size))

    return image


def main():
    sheet = sheet_of(rows())
    sheet = onto(sheet, INKS)
    if '--look' in sys.argv:
        sheet.save(Path(sys.argv[sys.argv.index('--look') + 1]) / 'prow.png')
    else:
        indexed(sheet, INKS).save(SHEETS / 'prow.png', transparency=0, optimize=True)

    print('prow', sheet.size)


if __name__ == '__main__':
    main()
