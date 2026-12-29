"""What lives in the shrine cave and the Deep: which painted poses make each motion (see pb_life_day.py)."""
import numpy as np
from PIL import Image

from pb_life_cut import FLIP, beating, hanging, on_one_canvas, pose, standing

# wings up, half down, level, down, folding and coming up
BEATS = (0, 2, 3, 4, 5, 1)
HANG = 13
ASLEEP, LOOKING, STIRRING = 3, 4, 5
# they are painted with a bar under their claws
HELD = (0, 0.12, 1, 1)
# three sleepers side by side: the columns of their middles and their rows, the middle one before the others
SPOTS = ((60, 0), (290, 4), (175, 14))
# a scatter's size; where each of its bats goes to by the end, from the knot, and the beat it starts on
SCATTER, WAYS = (76, 58), ((-30, -34, 0), (-12, -42, 2), (12, -40, 4), (31, -30, 1), (-33, -14, 3), (33, -10, 5))


def creamed(picture):
    """the blind fish was painted pink: this mission's stone is cream, and so is it"""
    return toned(picture, 0, (1.04, 1.0, 0.86))


def brown(picture):
    """what crawls here was painted a little orange"""
    return toned(picture, 0.6, (0.44, 0.4, 0.32))


def toned(picture, kept, tint):
    values = np.asarray(picture).astype(float)
    light = values[..., :3] @ (0.3, 0.59, 0.11)
    values[..., :3] = values[..., :3] * kept + light[..., None] * np.array(tint)

    return Image.fromarray(values.clip(0, 255).round().astype(np.uint8))


def umber(picture):
    """the bats were painted rust red: the mission's are umber, their wings lighter than their backs"""
    return toned(picture, 0.5, (0.6, 0.49, 0.38))


def knot(who):
    sheet = Image.new('RGBA', (27 * HANG, 15 * HANG))
    for (middle, row), which in zip(SPOTS, who):
        sleeper = umber(pose('cave', which, part=HELD))
        sheet.alpha_composite(sleeper, (middle - sleeper.width // 2, row))

    return sheet, (27, 15)


def motions():
    crickets = [pose('cave', 12, part=(0, 0, 0.64, 1)), pose('cave', 11, part=(0, 0, 0.62, 1))]

    return {
        'fx/air-bat': beating([umber(pose('bat', which, flip=True)) for which in BEATS], 21),
        'dress/cv-fish': on_one_canvas([creamed(pose('cave', which)) for which in (7, 8)], [(0, 0), (0, 0)], 22),
        'dress/cv-frog': standing([brown(pose('cave', 10)), brown(pose('cave', 9))], 14.5),
        'dress/cv-cricket': standing([brown(each) for each in crickets], 15),
        'dress/bat-cluster': [knot(who) for who in ((ASLEEP,) * 3, (ASLEEP, ASLEEP, LOOKING), (LOOKING, ASLEEP, LOOKING))],
        'bat-waking': hanging([umber(pose('cave', STIRRING, part=HELD))], HANG),
    }


def scatter(waking, beats):
    """The knot lets go: each bat of it on its own beat and its own way, the painted beats moved whole."""
    wide, tall = SCATTER
    foot = wide // 2, tall - 8
    out = []
    for step in range(8):
        sheet = Image.new('RGBA', SCATTER)
        share = (step / 7) ** 0.8
        for across, up, first in WAYS:
            beat = waking if step == 0 else beats[(first + step) % len(beats)]
            beat = beat.transpose(FLIP) if across < 0 else beat
            reach = share if step else 0.28
            x = foot[0] + round(across * reach) - beat.width // 2
            y = foot[1] + round(up * share) - beat.height // 2
            sheet.alpha_composite(beat, (min(max(0, x), wide - beat.width), min(max(0, y), tall - beat.height)))
        out.append(sheet)

    return out
