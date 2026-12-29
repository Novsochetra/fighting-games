"""The small animals' poses, cut whole out of paintings: ChatGPT's (chatgpt/small-life, cave-life, macaque, bat-small)
and, for the poses those do not have, the painted life sheets of this mission and the others. Nothing is drawn here: a pose
is cut, turned, mirrored, set under another by what the two share, and made paler for a far plane.
"""
from functools import cache

import numpy as np
from PIL import Image

from pb_art import MISSION, RAW, cleared, grown, labelled

FLIP = Image.Transpose.FLIP_LEFT_RIGHT
QUARTER = 4
SMALLEST = 40
LINE = 130
GREY = np.array((0.98, 1.02, 1.0))
SHEETS = {
    **{name: MISSION / f'chatgpt/{file}.png' for name, file in (
        ('small', 'small-life'), ('cave', 'cave-life'), ('macaque', 'macaque'), ('bat', 'bat-small'), ('boats', 'bridge-boats'),
        ('columns', 'columns'))},
    **{name: RAW / f'{file}_00001_.png' for name, file in (
        ('myna', 'phnom-banan/pb-life-myna'), ('own', 'phnom-banan/pb-life-small'), ('leaves', 'phnom-banan/pb-life-leaves'),
        ('bank', 'phnom-banan/pb-tile-bank-dress'), ('bats', 'phnom-banan/pb-life-bats'), ('egrets', 'tonle-sap/r4-life-egret'), ('egret', 'beng-mealea/bm-life-egret'),
        ('kingfisher', 'banteay-srei/bs-life-kingfisher'), ('swifts', 'preah-vihear/pv-life-swifts'),
        ('insects', 'neak-pean/np-life-insects'), ('buffalo', 'beng-mealea/bm-life-buffalo'), ('calf', 'phnom-da/pd-life-buffalo'))},
}


@cache
def sheet(name):
    return cleared(Image.open(SHEETS[name]))


@cache
def boxes(name):
    """where each separate thing of a sheet is, numbered from its top row down"""
    picture = sheet(name)
    small = np.asarray(picture.resize((picture.width // QUARTER, picture.height // QUARTER), Image.NEAREST))
    labels, count = labelled(grown(small[..., 3] > 0, 1))
    out = []
    for one in range(1, count + 1):
        ys, xs = np.nonzero(labels == one)
        if len(ys) >= SMALLEST:
            out.append(tuple(int(edge) * QUARTER for edge in (xs.min(), ys.min(), xs.max() + 1, ys.max() + 1)))

    return out


def trimmed(picture):
    return picture.crop(picture.getchannel('A').getbbox())


def pose(name, which, *, part=None, flip=False, turn=0):
    """`which` is a thing's number on its sheet; `part` cuts a box out of it, in shares of its size. `turn` is in degrees,
    nose down for what faces right"""
    piece = sheet(name).crop(boxes(name)[which])
    if part:
        left, top, right, bottom = part
        piece = piece.crop([round(edge) for edge in (left * piece.width, top * piece.height, right * piece.width, bottom * piece.height)])
    piece = greyed(trimmed(largest(piece)))
    piece = piece.transpose(FLIP) if flip else piece

    return trimmed(piece.rotate(-turn, Image.NEAREST, expand=True)) if turn else piece


def greyed(picture):
    """no plum in this mission: what the paint has of it (a dragonfly's wing) is brought to grey"""
    values = np.asarray(picture).copy()
    plum = np.minimum(values[..., 0], values[..., 2]) > values[..., 1]
    light = values[plum][:, :3] @ (0.3, 0.59, 0.11)
    values[plum, :3] = (light[:, None] * GREY).clip(0, 255)

    return Image.fromarray(values)


def largest(picture):
    """a box also catches what stands close to a thing: only the greatest piece is it"""
    values = np.asarray(picture).copy()
    small = values[::QUARTER, ::QUARTER, 3] > 0
    labels, count = labelled(grown(small, 1))
    if count > 1:
        sizes = [((labels == one) & small).sum() for one in range(1, count + 1)]
        mine = labels == 1 + int(np.argmax(sizes))
        near = np.repeat(np.repeat(grown(mine, 1), QUARTER, 0), QUARTER, 1)[:values.shape[0], :values.shape[1]]
        values[~near] = 0

    return Image.fromarray(values)


def shift_under(first, other):
    """how far `other` is set off so that the body the two beats share lies on the same spot"""
    one, two = (np.asarray(each)[::QUARTER, ::QUARTER].astype(int) for each in (first, other))
    best = (-1, (0, 0))
    for down in range(-two.shape[0] // 2, one.shape[0] - two.shape[0] // 2):
        for right in range(-two.shape[1] // 2, one.shape[1] - two.shape[1] // 2):
            top, left = max(0, down), max(0, right)
            here = one[top:down + two.shape[0], left:right + two.shape[1]]
            there = two[top - down:top - down + here.shape[0], left - right:left - right + here.shape[1]]
            alike = (here[..., 3] > 0) & (there[..., 3] > 0) & (np.abs(here[..., :3] - there[..., :3]).sum(-1) < 48)
            best = max(best, (int(alike.sum()), (right, down)))

    return tuple(step * QUARTER for step in best[1])


def on_one_canvas(poses, spots, scale):
    """The poses at their `spots` on canvases of one size, which is a whole number of game pixels of `scale` each; and
    that size in game pixels"""
    left, top = (min(spot[axis] for spot in spots) for axis in (0, 1))
    size = [max(spot[axis] + each.size[axis] for each, spot in zip(poses, spots)) - (left, top)[axis] for axis in (0, 1)]
    cells = [int(np.ceil(edge / scale)) for edge in size]
    out = []
    for each, (x, y) in zip(poses, spots):
        canvas = Image.new('RGBA', [round(cell * scale) for cell in cells])
        # what stands keeps its foot on the last row
        canvas.alpha_composite(each, (round(x - left), max(0, round(canvas.height - size[1] + y - top))))
        out.append(canvas)

    return [(canvas, tuple(cells)) for canvas in out]


def beating(poses, scale):
    """the beats of a wing, the body in one place"""
    return on_one_canvas(poses, [shift_under(poses[0], each) for each in poses], scale)


def standing(poses, scale):
    """feet on one row, middles together"""
    return on_one_canvas(poses, [(-each.width / 2, -each.height) for each in poses], scale)


def hanging(poses, scale):
    return on_one_canvas(poses, [(-each.width / 2, 0) for each in poses], scale)


def aired(picture, colour, share):
    """the haze of a far plane over it"""
    values = np.asarray(picture).astype(float)
    solid = values[..., 3] > 0
    values[solid, :3] = values[solid, :3] * (1 - share) + np.array(colour) * share

    return Image.fromarray(values.round().astype(np.uint8))


def unlined(picture, by=2):
    """without its dark outline: at five game pixels a line would be all there is of a leaf"""
    values = np.asarray(picture).copy()
    dark = values[..., :3].astype(int).sum(-1) < LINE
    for _ in range(by * QUARTER):
        clear = values[..., 3] == 0
        values[dark & grown(clear, 1)] = 0

    return trimmed(Image.fromarray(values))
