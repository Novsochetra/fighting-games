"""The floor that heats up where the Pressure King will strike, the stones that hop on it and the streaks of his harpoon's
way: PixelLab's paintings through Pixelize, as sheets of the game.

The dock and its two ledges were painted over cuts of the game's own screen, so each stone lies where it lies in the game:
only what the heat changed is kept.

    PYTHONDONTWRITEBYTECODE=1 ~/flux3-env/bin/python ts_king_heat.py
"""
import numpy as np
from PIL import Image

from ts_art import GAME, MISSION, labelled
from ts_calm import share_alone
from ts_one_sheet import pixelized

PAINTED = MISSION / 'pixellab/boss-signs'
OUT = GAME / 'sprites/fx'
HEATS = ('cracked', 'warm', 'hot')
WIDE, TOP, FOOT = 384, 112, 200
# each cut: the column and row of the boss's screen it begins at, and its first and last row that may heat up
CUTS = {'ledge-left': (0, 112, 0, 38), 'ledge-right': (256, 112, 0, 38), 'dock': (0, 152, 18, 46)}
CHANGED, REDDER = 60, 24
# the white-hot middle of a crack is not red at all, only warm
WHITE, WARMER = 430, 30
BURSTS = (1, 4, 8, 10, 14)
CHIP = {'frame': 9, 'least': 14, 'most': 62, 'over': 44, 'kept': 4}
STREAKS, STREAK = (1, 3, 7, 13), (48, 7)
COLOURS = 24


def rgba(name):
    return np.asarray(Image.open(PAINTED / f'{name}.png').convert('RGBA')).astype(int)


def without_dots(mask):
    labels, count = labelled(mask)
    sizes = np.bincount(labels.ravel(), minlength=count + 1)

    return mask & (sizes[labels] > 2)


def heated(cut, heat):
    _, _, first, last = CUTS[cut]
    cold, hot = rgba(f'{cut}-cold'), rgba(f'{cut}-{heat}')
    red, green = hot[..., 0], hot[..., 1]
    glows = (red > green + REDDER) | ((hot[..., :3].sum(-1) > WHITE) & (red > hot[..., 2] + WARMER))
    mask = (np.abs(hot - cold).sum(-1) > CHANGED) & glows
    mask[:first] = mask[last:] = False
    hot[..., 3] = np.where(without_dots(mask), 255, 0)
    hot[hot[..., 3] == 0] = 0

    return Image.fromarray(hot.astype(np.uint8))


def floors(heat):
    canvas = Image.new('RGBA', (WIDE, FOOT - TOP))
    for cut, (x, y, *_) in CUTS.items():
        canvas.alpha_composite(heated(cut, heat).crop((0, 0, WIDE, min(64, FOOT - y))), (x, y - TOP))

    return canvas


def boxed(pixels):
    rows, columns = np.nonzero(pixels[..., 3])

    return Image.fromarray(pixels[rows.min():rows.max() + 1, columns.min():columns.max() + 1].astype(np.uint8))


def centred(picture, size):
    frame = Image.new('RGBA', size)
    frame.alpha_composite(picture, ((size[0] - picture.width) // 2, (size[1] - picture.height) // 2))

    return frame


def chips():
    found = []
    for burst in BURSTS:
        pixels = rgba(f'burst-{burst}')
        labels, count = labelled(pixels[..., 3] > 0)
        for label in range(1, count + 1):
            mask = labels == label
            if CHIP['least'] < mask.sum() < CHIP['most'] and np.nonzero(mask)[0].max() < CHIP['over']:
                chip = boxed(np.where(mask[..., None], pixels, 0))
                if max(chip.size) <= CHIP['frame']:
                    found.append(chip)

    found.sort(key=lambda chip: np.asarray(chip)[..., 3].sum())
    return [centred(chip, (CHIP['frame'],) * 2) for chip in found[:CHIP['kept']]]


def save(name, frames):
    width, height = frames[0].size
    strip = Image.new('RGBA', (width * len(frames), height))
    for i, frame in enumerate(frames):
        strip.alpha_composite(frame, (i * width, 0))

    strip.save(OUT / f'{name}.png', optimize=True)
    alpha = {value for _, value in strip.getchannel('A').getcolors()}
    print(name, len(frames), 'x', (width, height), len(strip.getcolors(9999)) - 1, 'colours, alpha', alpha,
          'alone', round(share_alone(strip), 3))


if __name__ == '__main__':
    sheets = {
        'kingHeat': [floors(heat) for heat in HEATS],
        'kingChip': chips(),
        'kingStreak': [centred(boxed(rgba(f'streak-{i}')), STREAK) for i in STREAKS],
    }
    parts = [(frame, frame.size) for frames in sheets.values() for frame in frames]
    done = iter(pixelized('king-heat', parts, COLOURS))
    for name, frames in sheets.items():
        save(name, [next(done) for _ in frames])
