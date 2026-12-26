"""Animals cut from the paintings of any mission, for a mission that needs one its own sheets do not have. A
script never draws a creature: it only cuts one out, makes it smaller, matches its colours and packs its frames.

    animal('np-life-small', 8, width=18)          the snake, 18 game pixels long, facing right as it was painted
    animal(..., box=(0, 0, 41, 14))               only that part of it, in the painting's own pixels
    packed((30, 13), (picture, 3, 12))            on a canvas of 30 x 13, from column 3, its feet on row 12

A sheet's things are numbered by size as `sp_art.pieces` finds them. Run with ~/ComfyUI-Installs/ComfyUI/ComfyUI/.venv/bin/python3
"""
import sys
from functools import cache
from pathlib import Path

import numpy as np
from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'sambor-prei-kuk/scripts'))
import sp_art as art  # noqa: E402
from sp_dress_kit import biggest, folded, reduced, toned, trimmed  # noqa: E402, F401

FLIP = Image.Transpose.FLIP_LEFT_RIGHT
# the smallest thing on a sheet that counts, as a share of the biggest
SHARE = 0.004
THIN = 0.22


@cache
def on_sheet(sheet):
    path = next(path for path in sorted(art.PAINTED.rglob(f'{sheet}_00001_.png')))
    art.FOLDERS[:] = dict.fromkeys([*art.FOLDERS, path.parent])

    return [picture for _, picture in art.pieces(art.keyed(sheet, leaves=False), share=SHARE)]


def smaller(image, scale, cover, legs, sharp):
    size = max(1, round(image.width * scale)), max(1, round(image.height * scale))
    small = reduced(image, *size, sharp=sharp, cover=cover)
    if legs:
        row = round(legs * scale)
        thin = reduced(image, *size, sharp=sharp, cover=THIN).crop((0, row, *size))
        small.paste(thin, (0, row))

    return small


def animal(sheet, number, *, box=None, clean=None, width=None, height=None, flip=False, turn=0, cover=0.5, legs=None, sharp=0.55, colours=14, **tone):
    """`box` cuts a part out, `clean` takes off what the sheet has round it, `turn` is in quarter turns, and `cover` is how much of a pixel must be painted for it
    to stay; from the painting's row `legs` down much less is enough, or a wader loses its one thin leg. `tone` is
    `toned`'s sat, light, air and share."""
    image = on_sheet(sheet)[number]
    image = trimmed(image.crop(box)) if box else image
    image = clean(image) if clean else image
    image = image.rotate(90 * turn, expand=True) if turn else image

    scale = width / image.width if width else height / image.height if height else 1
    small = smaller(image, scale, cover, legs, sharp) if scale < 1 else image

    small = folded(trimmed(toned(small, **tone)), colours)

    return small.transpose(FLIP) if flip else small


def packed(size, *placed):
    """(picture, left, foot) each, its lowest row on the row `foot`; what falls outside is cut off."""
    out = Image.new('RGBA', size)
    for picture, left, foot in placed:
        out.paste(picture, (left, foot + 1 - picture.height), picture)

    return out


def far_birds(**tone):
    """One of a flock far off, its wings up, half way and down."""
    beats = [animal('bs-life-birds', number, box=box, width=8, **tone) for number, box in ((1, None), (3, None), (4, (24, 0, 48, 23)))]

    return [packed((8, 9), (beat, 0, 7)) for beat in beats]


def nudged(image, box, right=0, down=0):
    """A painted part moved by a pixel or so, a head that dips or a tail that flicks. It lies over the rest, which
    keeps its own colour where the part was, so nothing tears."""
    part = image.crop(box)
    out = image.copy()
    out.paste(part, (box[0] + right, box[1] + down), part)

    return out


def swung(image, box, right=0, down=0):
    """As `nudged`, but the part leaves its old place empty: a thin tail against the sky."""
    part = image.crop(box)
    out = image.copy()
    out.paste((0, 0, 0, 0), box)
    out.paste(part, (box[0] + right, box[1] + down), part)

    return out


def breathing(image, row):
    """The back rises a pixel: `row` comes twice."""
    values = np.asarray(image)

    return Image.fromarray(np.concatenate([values[:row], values[row - 1:]]), 'RGBA')
