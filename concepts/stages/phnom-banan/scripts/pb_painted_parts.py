"""What a ground kit is laid from, cut out of ChatGPT's two paintings of a material (chatgpt/ground: `<name>-wall`, all
of it, and `<name>-edges`, its top, underside and two ends on magenta). The user's Pixelize makes the pixels and the one
set of colours of all of them in one run; after it whole pixels are only moved, joined where two pictures differ least
and cut along the painted joints.
"""
import numpy as np
from PIL import Image

from pb_art import MISSION, cleared, labelled
from pb_layers_cave_kit import best_line
from pb_one_sheet import pixelized

GROUND = MISSION / 'chatgpt/ground'
SCALE = 4
CELL = 16
LIGHT = np.array([0.3, 0.59, 0.11])


def boxes(picture, smallest=9000):
    small = np.asarray(picture)[::SCALE, ::SCALE, 3] > 0
    labels, count = labelled(small)
    found = []
    for one in range(1, count + 1):
        ys, xs = np.nonzero(labels == one)
        if len(ys) * SCALE * SCALE >= smallest:
            found.append(tuple(int(edge) * SCALE for edge in (xs.min(), ys.min(), xs.max() + 1, ys.max() + 1)))

    return found


def edge_pieces(name):
    """the top, the underside, the left end and the right end"""
    picture = cleared(Image.open(GROUND / f'{name}.png'))
    found = boxes(picture)
    wide = sorted((box for box in found if box[2] - box[0] > 900), key=lambda box: box[1])
    tall = sorted((box for box in found if box[2] - box[0] <= 900), key=lambda box: box[0])
    assert (len(wide), len(tall)) == (2, 2), (name, found)

    return [picture.crop(box) for box in (*wide, *tall)]


def quieter(picture, grey, light):
    """ground stands back behind the fighters: less strong and darker, before Pixelize picks the colours"""
    values = np.asarray(picture).astype(float)
    flat = (values[..., :3] @ LIGHT)[..., None]
    values[..., :3] = (values[..., :3] * (1 - grey) + flat * grey) * light

    return Image.fromarray(values.clip(0, 255).astype(np.uint8), 'RGBA')


def material(wall, edges, colours, crop=0, quiet=(0, 1), lit=(0, 1)):
    """the painted parts on the game's pixels: wall, top, underside, left end, right end"""
    painted = Image.open(GROUND / f'{wall}.png').convert('RGBA')
    pictures = [quieter(painted.crop((0, crop, painted.width, painted.height)), *quiet)]
    pictures += [quieter(piece, *lit) for piece in edge_pieces(edges)]
    parts = [(one, (round(one.width / SCALE), round(one.height / SCALE))) for one in pictures]

    return [np.asarray(one).copy() for one in pixelized(f'ground-{edges}', parts, colours)]


def grey(part):
    return np.where(part[..., 3] > 0, part[..., :3] @ LIGHT, 255)


def joined(left, right, overlap):
    """two pictures side by side, the second over the first's last columns, along the line where they differ least"""
    old, new = left[:, -overlap:], right[:, :overlap]
    line = best_line(np.abs(old.astype(float) - new).sum(-1))
    seam = np.where((np.arange(overlap)[None] < np.array(line)[:, None])[..., None], old, new)

    return np.concatenate([left[:, :-overlap], seam, right[:, overlap:]], 1)


def looped(part, wide, overlap=24, step=150):
    """`wide` columns that join themselves: the picture, then more of it from another place, then round"""
    out = part
    while out.shape[1] < wide + overlap:
        out = joined(out, part[:, step % (part.shape[1] // 2):], overlap)
        step += 70

    out = out[:, :wide + overlap]
    whole = joined(out, out[:, :overlap].copy(), overlap)

    return np.roll(whole[:, overlap:], overlap, 1) if whole.shape[1] != wide else whole


def turned(part):
    return part.swapaxes(0, 1)


def stacked_down(part, tall, overlap=14, step=20):
    return turned(looped(turned(part), tall, overlap, step))


def freed(part, first, last):
    """nothing from a line on, which runs along the painted dark joints between the columns `first` and `last`"""
    out = part.copy()
    line = first + np.array(best_line(grey(part)[:, first:last]))
    out[np.arange(part.shape[1])[None] > line[:, None]] = 0

    return out


def freed_below(part, first, last):
    return turned(freed(turned(part), first, last))


def flipped(part, axis):
    return np.flip(part, axis)
