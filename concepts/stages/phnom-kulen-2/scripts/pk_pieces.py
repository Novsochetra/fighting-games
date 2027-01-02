"""A zone's pieces, cut from their paintings and put through Pixelize on shared sheets, so they share their colours."""
import numpy as np
from PIL import Image

from pk_art import MISSION, graded, grown, labelled, raw_path, trimmed
from pk_cut import cut
from pk_one_sheet import pixelized

FAR_COLOURS, FAR_SIZE = 24, (432, 288)


def alone(picture):
    """only the largest thing in a box: a leaf of the next tree on the painting comes along"""
    pixels = np.asarray(picture).copy()
    labels, count = labelled(grown(pixels[..., 3] > 0, 1))
    largest = max(range(1, count + 1), key=lambda label: (labels == label).sum())
    pixels[labels != largest] = 0

    return trimmed(Image.fromarray(pixels))


def far(zone, colours=FAR_COLOURS, part=None, **light):
    """`part`: only the painting's columns from 0 to there, and their mirror picture, so the two ends still meet"""
    picture = Image.open(raw_path(f'{zone}/far')).convert('RGBA')
    size = FAR_SIZE
    if part:
        left = picture.crop((0, 0, part, picture.height))
        picture = Image.new('RGBA', (part * 2, picture.height))
        picture.paste(left, (0, 0))
        picture.paste(left.transpose(Image.Transpose.FLIP_LEFT_RIGHT), (part, 0))
        size = (round(part * 2 * FAR_SIZE[1] / picture.height / 16) * 16, FAR_SIZE[1])

    return pixelized(f'{zone}-far', [(graded(picture, **light), size)], colours)[0]


def make(zone, sheets, lonely=(), far_light=None):
    """`sheets`: name -> ({piece: (painting, box, painted pixels in a game pixel, light)}, colours); a painting of
    another zone is named with its folder"""
    out = MISSION / f'art/{zone}'
    out.mkdir(parents=True, exist_ok=True)
    made = {'far': far(zone, **(far_light or {}))}
    for sheet, (cuts, colours) in sheets.items():
        parts = [cut(*(name.split('/') if '/' in name else (zone, name)), *rest) for name, *rest in cuts.values()]
        made |= dict(zip(cuts, pixelized(f'{zone}-{sheet}', parts, colours)))
    for name, picture in made.items():
        picture = alone(picture) if name in lonely else picture
        picture.save(out / f'{name}.png', optimize=True)
        print(name, picture.size)
