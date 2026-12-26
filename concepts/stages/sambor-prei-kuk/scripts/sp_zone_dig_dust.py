"""The dust a block of the Dig's footing throws up as it lands (src/render/scene/collapse-dust.js), cut from the painted
dust at its own pixels and brought to the Dig's own umber, never as pale as the towers' under the sun.

dig-roll    6 frames of 60 x 26, the roll that runs along the floor to the right, its thick end leading
dig-plume   6 frames of 72 x 56, what goes up over the block, thins there and settles

Run: ~/ComfyUI-Installs/ComfyUI/ComfyUI/.venv/bin/python3 sp_zone_dig_dust.py  (writes into the game's fx folder)
"""
from pathlib import Path

import numpy as np
from PIL import Image

import sp_art as art
from sp_dress_kit import save, trimmed

BY_HAND = Path(__file__).resolve().parents[1] / 'by-hand'
BURST, PUFFS = 'sp-fx-dust-burst', 'sp-fx-dust-puffs'
# how big these two sheets' pixels are, which the finder gets wrong
art.PIXEL.update({BURST: 5.0, PUFFS: 6.35})
# lit crown to shaded foot, the light that parts each two of them on each sheet, and what is still its black ground
TONES = np.array([(212, 180, 136), (184, 150, 110), (152, 120, 90), (116, 90, 72)])
STEPS = {BURST: (222, 170, 115), PUFFS: (222, 184, 140)}
GROUND = {BURST: 60, PUFFS: 78}


def dust(sheet, box, crop=None):
    """one painted puff in the Dig's four tones; `crop` is in its own pixels"""
    values, columns, rows = art.snapped(sheet)
    values = values[art.inside(rows, box[1], box[3]), art.inside(columns, box[0], box[2])]
    light = values @ np.array([0.3, 0.59, 0.11])

    out = np.zeros((*light.shape, 4), np.uint8)
    solid = light > GROUND[sheet]
    out[solid, :3] = TONES[np.sum([light < step for step in STEPS[sheet]], axis=0)[solid]]
    out[solid, 3] = 255
    puff = trimmed(Image.fromarray(out, 'RGBA'))

    return puff.crop(crop) if crop else puff


def packed(size, frames):
    """(puff, left) or (puff, left, rows sunk into the floor) each, on the frame's floor"""
    out = Image.new('RGBA', (size[0] * len(frames), size[1]))
    for i, placed in enumerate(frames):
        frame = Image.new('RGBA', size)
        for puff, left, *sunk in placed:
            frame.paste(puff, (left, size[1] - puff.height + sum(sunk)), puff)

        out.paste(frame, (i * size[0], 0))

    return out


def puffs():
    """every puff of the soft sheet by what it does"""
    return {
        'splash': dust(PUFFS, (875, 250, 1105, 356)),
        'puff': dust(PUFFS, (680, 480, 775, 556)),
        'small': dust(PUFFS, (870, 45, 1110, 160)),
        'big': dust(PUFFS, (270, 45, 600, 160)),
        'curl': dust(PUFFS, (350, 435, 595, 556)),
        'low': dust(PUFFS, (860, 645, 1300, 736)),
        'settled': dust(PUFFS, (75, 250, 590, 356)),
        'gone': dust(PUFFS, (80, 645, 765, 736)),
    }


def plume(soft):
    first = dust(BURST, (10, 240, 245, 432))
    rising = dust(BURST, (262, 240, 600, 432), (29, 0, 65, 28))
    whole = dust(BURST, (610, 240, 962, 432))
    # the fourth stage's cloud, the hole in it closed in the Pixelize editor
    thinning = Image.open(BY_HAND / 'dust-thinning.png').convert('RGBA')
    frames = [
        [(soft['splash'], 20)],
        [(rising, 28), (first, 6)],
        [(whole, 2)],
        [(thinning, 2)],
        [(soft['settled'], 2)],
        [(soft['gone'], -8, 3)],
    ]

    return packed((72, 56), frames)


def roll(soft):
    frames = [('puff', 44), ('small', 26), ('big', 14), ('curl', 27), ('low', 1), ('low', 1, 5)]

    return packed((60, 26), [[(soft[name], *place)] for name, *place in frames])


if __name__ == '__main__':
    SOFT = puffs()
    save(roll(SOFT), 'dig-roll', 'fx')
    save(plume(SOFT), 'dig-plume', 'fx')
