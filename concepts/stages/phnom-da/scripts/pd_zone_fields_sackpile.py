"""The rice sacks to break on the road dike, whole and burst: the raiders' own, with dyed bands round their
cloth. Two more frames after the first ten of the mission's breakables; run it again after `pd_dress_water.py`, and
`pd_zone_canal_breakables.py` after it, which writes the ones on both sides of them.

    ~/flux3-env/bin/python pd_zone_fields_sackpile.py
"""
import numpy as np
from PIL import Image

from pd_art import GAME
from pd_kit_matter import noise
from pd_zone_fields_props import outlined
from pd_zone_fields_sacks import packed, sack
from pd_zone_fields_tools import blank, picture

SHEET = GAME / 'sprites/lake/pd-breakables.png'
FRAME, TALL, FIRST = 48, 30, 10
RICE = ((238, 230, 204), (208, 196, 164), (164, 148, 116))
# each sack: its left, breadth, height, how much lower its right end lies, the end it is tied at; its foot, seed
WHOLE = (((4, 20, 11, 0, -1), 29, 712), ((23, 21, 11, 0, 1), 29, 716), ((12, 21, 11, 1, 1), 19, 722))
BURST = (((3, 20, 9, 0, -1), 29, 712), ((27, 17, 8, 1, 1), 28, 716))


def bleached(out):
    """New jute, paler than the clay it lies on, its dye still red."""
    rgb = out[..., :3].astype(float)
    dyed = (rgb[..., 0] > rgb[..., 1] * 1.3) & (out[..., 3] > 0)
    rgb = rgb * (1.16, 1.15, 1.1) + 6
    rgb[dyed] *= (1.02, 0.7, 0.68)
    out[..., :3] = np.where(out[..., 3:] > 0, rgb.clip(0, 255), 0)

    return out


def pile(sacks):
    out = blank(FRAME, TALL)
    for spec, foot, seed in sacks:
        sack(out, spec, foot, seed)

    return bleached(out)


def spilt(out):
    """Rice run out of the split one: a low heap between the two and grains on past it."""
    grain = noise((64, 32), (2, 2), 731)
    for x in range(11, 40):
        crown = 8 * (1 - abs((x - 22 - 2 * (x > 22)) / 16) ** 1.3) + grain[0, x] * 0.7
        for row in range(round(TALL - max(1, crown)), TALL):
            down = row - (TALL - crown)
            tone = 0 if down < 1.4 or grain[row, x] > 0.55 else 2 if grain[row, x] < -0.5 or x > 31 else 1
            out[row, x] = (*RICE[tone], 255)
    for x in (6, 9, 42, 45):
        out[TALL - 1, x] = (*RICE[1], 255)

    return out


def frames():
    whole = outlined(np.pad(packed(pile(WHOLE)), ((1, 1), (1, 1), (0, 0))))[1:-1, 1:-1]
    burst = outlined(np.pad(spilt(pile(BURST)), ((1, 1), (1, 1), (0, 0))))[1:-1, 1:-1]

    return picture(whole), picture(burst)


def with_sacks(sheet):
    out = Image.new('RGBA', ((FIRST + 2) * FRAME, sheet.height))
    out.paste(sheet.crop((0, 0, FIRST * FRAME, sheet.height)), (0, 0))
    for i, frame in enumerate(frames()):
        out.paste(frame, ((FIRST + i) * FRAME, sheet.height - TALL))

    return out


if __name__ == '__main__':
    done = with_sacks(Image.open(SHEET).convert('RGBA'))
    done.save(SHEET, optimize=True)
    print(SHEET.name, done.size)
