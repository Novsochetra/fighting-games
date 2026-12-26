"""Animals cut from the paintings of any mission, for a mission that needs one its own sheets do not have. A
script never draws a creature: it only cuts one out, makes it smaller with the user's Pixelize, matches its colours and
packs its frames.

    animal('pk-life-birds', 11)                   a small bird as it was painted, facing right
    animal('kr-life-wings', 8, by=2)              an egret, two of the painting's pixels to one of the game's
    animal(..., box=(0, 0, 41, 14))               only that part of it, in the painting's own pixels
    packed((30, 13), (picture, 3, 12))            on a canvas of 30 x 13, from column 3, its feet on row 12

What a sheet has at the size it needs, or at twice that, stays sharp; at four times it is a smear, so look for a smaller
painting of it first. A sheet's things are numbered by size as `sp_art.pieces` finds them. Pixelize shows each one on its
Agents page as it is made. Run with ~/ComfyUI-Installs/ComfyUI/ComfyUI/.venv/bin/python3
"""
import sys
from functools import cache
from pathlib import Path

import numpy as np
from PIL import Image
from scipy import ndimage

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'sambor-prei-kuk/scripts'))
import sp_art as art  # noqa: E402
from pixelize import Colours, Options, pixelize  # noqa: E402
from sp_dress_kit import biggest, folded, toned, trimmed  # noqa: E402, F401

FLIP = Image.Transpose.FLIP_LEFT_RIGHT
# the smallest thing on a sheet that counts, as a share of the biggest
SHARE = 0.004
# Pixelize reads the middle of what becomes one pixel, so each of the painting's own is given to it as a block
BLOCK = 8
# an outline's red, green and blue together come to less than this
INK = 150
NEIGHBOURS = [(-1, -1), (-1, 0), (-1, 1), (0, -1), (0, 1), (1, -1), (1, 0), (1, 1)]


@cache
def on_sheet(sheet):
    path = next(path for path in sorted(art.PAINTED.rglob(f'{sheet}_00001_.png')))
    art.FOLDERS[:] = dict.fromkeys([*art.FOLDERS, path.parent])

    return [unstained(picture) for _, picture in art.pieces(art.keyed(sheet, leaves=False), share=SHARE)]


def unstained(image):
    """The dark red the sheet's pink ground leaves on an outline takes the darkest colour beside it."""
    values = np.pad(np.asarray(image), ((1, 1), (1, 1), (0, 0)))
    red, green, blue, solid = (values[..., i].astype(int) for i in range(4))
    around = [np.roll(solid, step, (0, 1)) for step in NEIGHBOURS]
    stained = (solid > 0) & (np.min(around, axis=0) == 0) & (red > green + 45) & (green < 70) & (red < 175) & (blue > green - 12)

    out = values.copy()
    for y, x in zip(*np.nonzero(stained)):
        spots = [(y + down, x + right) for down, right in NEIGHBOURS]
        beside = [values[spot] for spot in spots if solid[spot] and not stained[spot]]
        if beside:
            out[y, x] = min(beside, key=lambda colour: int(colour[:3].astype(int).sum()))

    return Image.fromarray(out[1:-1, 1:-1], 'RGBA')


def smaller(image, by, colours, name):
    blocks = image.resize((image.width * BLOCK, image.height * BLOCK), Image.Resampling.NEAREST)

    return pixelize(blocks, Options(width=max(1, round(image.width / by)), colours=Colours('none', colours)), name).image


def animal(sheet, number, *, box=None, clean=None, by=1, flip=False, colours=14, **tone):
    """`box` cuts a part out, `clean` takes off what the sheet has round it, and `by` is how many of the painting's
    pixels go into one of the game's. `tone` is `toned`'s sat, light, air and share."""
    image = on_sheet(sheet)[number]
    image = trimmed(image.crop(box)) if box else image
    image = clean(image) if clean else image
    image = smaller(image, by, colours, f'{sheet} {number}') if by > 1 else image
    image = folded(trimmed(toned(image, **tone)), colours)

    return image.transpose(FLIP) if flip else image


def packed(size, *placed):
    """(picture, left, foot) each, its lowest row on the row `foot`; what falls outside is cut off."""
    out = Image.new('RGBA', size)
    for picture, left, foot in placed:
        out.paste(picture, (left, foot + 1 - picture.height), picture)

    return out


def by_light(colours):
    return colours[np.argsort(colours.sum(axis=1, dtype=int), kind='stable')]


def in_coat_of(image, other, warm=-255):
    """`image` in the colours of `other` but its yellow bill (only those `warm` more red than blue), darkest for darkest
    up to lightest for lightest: two sheets' birds of a kind, one that sits and one that flies. The outline of one goes
    to the outline of the other."""
    coat = np.asarray(other)
    inside = ndimage.binary_erosion(coat[..., 3] > 0, np.ones((3, 3)))
    warmth = coat[..., 0].astype(int) - coat[..., 2]
    plumage = by_light(coat[inside & (warmth >= warm) & (warmth < 120)][:, :3])

    values = np.asarray(image).copy()
    light = values[..., :3].sum(axis=2, dtype=int)
    outline = (values[..., 3] > 0) & (light < INK)
    values[outline, :3] = by_light(coat[coat[..., 3] > 0][:, :3])[0]

    feathers = (values[..., 3] > 0) & ~outline
    shades, which, counts = np.unique(light[feathers], return_inverse=True, return_counts=True)
    middles = (np.cumsum(counts) - counts / 2) / counts.sum()
    values[feathers, :3] = plumage[(middles * len(plumage)).astype(int)][which]

    return Image.fromarray(values, 'RGBA')


def far_birds(**tone):
    """One of a flock far off, its wings up, half way and down: painted that small, so its own size."""
    beats = [animal('pv-life-swifts', number, **tone) for number in (9, 11, 12)]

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
