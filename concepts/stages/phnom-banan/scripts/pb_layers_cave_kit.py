"""What the scenery layers of the caves and the hilltop share: a painting read onto a chosen width by
Pixelize, shapes cut out along drawn corners, pieces joined along the line where they differ
least, and small clean-ups that never blend two colours.
"""
import numpy as np
from PIL import Image, ImageDraw

from pb_art import MISSION, painting, raw_path

CHATGPT = MISSION / 'chatgpt'
TALL = 216


def source_of(name):
    return CHATGPT / f'{name}.png' if (CHATGPT / f'{name}.png').exists() else raw_path(name)


def read(name, width, keyed=False, colours=48):
    """A painting `width` pixels across, by the user's Pixelize."""
    return painting(str(source_of(name)), width, colours, keyed)


def inside(size, corners):
    mask = Image.new('L', size)
    ImageDraw.Draw(mask).polygon(corners, fill=255)

    return np.asarray(mask) > 0


def cut(picture, corners):
    """Only what lies within the drawn corners, still where it was."""
    values = np.asarray(picture).copy()
    values[~inside(picture.size, corners)] = 0

    return Image.fromarray(values, 'RGBA')


def mirrored(picture):
    return picture.transpose(Image.Transpose.FLIP_LEFT_RIGHT)


def best_line(cost):
    # the cheapest way down through the columns, a step aside at most a row
    total = cost.astype(float).copy()
    for row in range(1, len(total)):
        above = np.pad(total[row - 1], 1, constant_values=np.inf)
        total[row] += np.minimum(np.minimum(above[:-2], above[1:-1]), above[2:])

    line = [int(total[-1].argmin())]
    for row in range(len(total) - 2, -1, -1):
        at = line[-1]
        low, high = max(0, at - 1), min(total.shape[1], at + 2)
        line.append(low + int(total[row, low:high].argmin()))

    return line[::-1]


def joined(first, second, overlap):
    """`second` after `first`, `overlap` columns shared and parted where the two are most alike."""
    left, right = np.asarray(first), np.asarray(second)
    shared_left, shared_right = left[:, -overlap:].astype(int), right[:, :overlap].astype(int)
    line = best_line(np.abs(shared_left - shared_right).sum(-1))
    middle = np.where((np.arange(overlap)[None] < np.array(line)[:, None])[..., None], shared_left, shared_right)
    whole = np.concatenate([left[:, :-overlap], middle.astype(np.uint8), right[:, overlap:]], axis=1)

    return Image.fromarray(whole, 'RGBA')


def calmed(picture, rounds=1, least=2):
    """Loose single pixels take the colour most of their neighbours hold: far things are flat."""
    values = np.asarray(picture).copy()
    for _ in range(rounds):
        padded = np.pad(values, ((1, 1), (1, 1), (0, 0)), mode='edge')
        near = np.stack([padded[1 + y:1 + y + values.shape[0], 1 + x:1 + x + values.shape[1]]
                         for y in (-1, 0, 1) for x in (-1, 0, 1) if (x, y) != (0, 0)])
        packed = near.astype(np.uint32) @ np.array([1 << 24, 1 << 16, 1 << 8, 1], np.uint32)
        own = values.astype(np.uint32) @ np.array([1 << 24, 1 << 16, 1 << 8, 1], np.uint32)
        same = np.stack([(packed == each).sum(axis=0) for each in packed])
        winner = same.argmax(axis=0)
        chosen = np.take_along_axis(near, winner[None, ..., None], axis=0)[0]
        loose = ((packed == own).sum(axis=0) < least) & (same.max(axis=0) >= 4)
        values[loose] = chosen[loose]

    return Image.fromarray(values, 'RGBA')


def placed(width, items, height=TALL):
    """(picture, x, top) each, the later over the earlier; what runs past an edge is left off."""
    out = Image.new('RGBA', (width, height))
    for picture, x, top in items:
        layer = Image.new('RGBA', out.size)
        layer.paste(picture, (x, top))
        out.alpha_composite(layer)

    return out


def recoloured(picture, change):
    """Every colour of the picture through `change` (an n by 3 array in and out)."""
    values = np.asarray(picture).copy()
    solid = values[..., 3] > 0
    values[solid, :3] = np.clip(np.round(change(values[solid][:, :3].astype(float))), 0, 255)

    return Image.fromarray(values, 'RGBA')


def inked(picture, tones, bounds=(52, 92, 150)):
    """What stands against the light keeps its drawing, in a few dark tones from its own deepest up."""
    return recoloured(picture, lambda colours: np.array(tones, float)[np.digitize(colours @ np.array([0.3, 0.59, 0.11]), bounds)])
