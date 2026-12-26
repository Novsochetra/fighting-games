"""The small things that stir about the road, from `rework/e-small.png`: the hen, the smoke of an
incense stick, and the kingfisher that leaves its post.

    dress/hen-0..4            standing, head up, pecking, scratching, stepping
    fx/air-smoke-0..7         a thread of smoke that climbs, breaks and thins
    dress/cw-kingfisher-0..4  sitting twice, leaping off, its wings up, its wings down

    ~/flux3-env/bin/python np_small_yard.py
"""
import numpy as np
from PIL import Image

from np_art import BACKDROPS, graded, painting, save, trimmed
from np_small_cut import REWORK, centred, cropped, lifted_at

SMALL = REWORK / 'e-small.png'
HENS = ((154, 452, 292, 584), (416, 438, 560, 584), (684, 478, 830, 584), (954, 456, 1102, 584),
        (1236, 446, 1384, 584))
# leaping off, wings up, wings down
FLIGHT = ((180, 736, 376, 896), (492, 704, 712, 880), (1144, 736, 1366, 902))
# each puff's columns on the sheet, and the rows of them all
PUFFS = ((120, 176), (292, 348), (466, 532), (646, 720), (824, 882), (1016, 1056), (1192, 1242), (1388, 1414))
ROWS = (82, 312)


def smoke(columns, height, alpha):
    """One puff on a canvas of its own height, its root in the middle of the foot."""
    box = (columns[0], ROWS[0], columns[1], ROWS[1])
    width = round((columns[1] - columns[0] + 16) * height / (ROWS[1] - ROWS[0]))
    picture = painting(cropped(SMALL, box), width=width, colours=8)
    pixels = np.asarray(graded(trimmed(picture), (1.06, 1.14, 1.02), lift=24)).copy()
    pixels[..., 3] = np.where(pixels[..., 3] > 0, alpha, 0)

    return Image.fromarray(pixels)


def plume(prefix, size, alpha):
    out = {}
    for i, columns in enumerate(PUFFS):
        puff = smoke(columns, size[1], alpha)
        root = int(np.nonzero(np.asarray(puff)[-3:, :, 3])[1].mean())
        canvas = Image.new('RGBA', size)
        canvas.paste(puff, (size[0] // 2 - root, size[1] - puff.height))
        out[f'{prefix}-{i}'] = canvas

    return out


def hens():
    frames = centred([lifted_at(SMALL, box, 11, colours=12) for box in HENS])

    return {f'dress/hen-{i}': frame for i, frame in enumerate(frames)}


def kingfisher():
    sitting = [Image.open(BACKDROPS / f'dress/kingfisher-{i}.png').convert('RGBA') for i in range(2)]
    flying = [lifted_at(SMALL, box, 14.5, colours=14) for box in FLIGHT]
    out = {}
    for i, pose in enumerate([*sitting, *flying]):
        canvas = Image.new('RGBA', (16, 15))
        lift = 0 if i < 3 else 2
        canvas.alpha_composite(pose, ((16 - pose.width) // 2, max(0, 15 - pose.height - lift)))
        out[f'dress/cw-kingfisher-{i}'] = canvas

    return out


def build():
    return {**hens(), **plume('fx/air-smoke', (11, 56), 90), **kingfisher()}


if __name__ == '__main__':
    for name, picture in build().items():
        save(picture, f'{name}.png')
        print(name, picture.size)
