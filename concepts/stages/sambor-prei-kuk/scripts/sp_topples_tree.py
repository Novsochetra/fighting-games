"""The dead tree of the forest gully: standing, and lying across it as a trunk to walk."""
import random

import numpy as np
from PIL import Image

from sp_topples_cut import bs_cut, piece
from sp_topples_shape import best_loop, levelled, longer, picture, values
from sp_zone_forest_bark import barked, upright

despeckled, trimmed = bs_cut.despeckled, bs_cut.trimmed


def litter(array):
    # the red leaves Krea heaped at its foot and the red rot in its cracks
    red, green, blue = (array[..., i].astype(int) for i in range(3))

    return (array[..., 3] > 0) & (red > green * 1.7) & (red > blue * 1.3) & (red > 60)


def rusted(image):
    """red rot to the dark brown of old wood"""
    array = values(image)
    mask = litter(array)
    array[mask, :3] = np.clip(array[mask, :3] * (0.5, 0.9, 0.7) + (14, 8, 4), 0, 255).astype(np.uint8)

    return picture(array)


def chopped(image, notch=(14, 6, 9)):
    """the raiders' fresh axe cut in its foot on the side it falls to: a wedge of pale new wood"""
    array = values(image)
    height = array.shape[0]
    up, deep, tall = notch
    middle = height - up
    for dy in range(-tall // 2, tall // 2 + 1):
        row = middle + dy
        solid = np.nonzero(array[row, :, 3])[0]
        if not solid.size:
            continue

        edge = int(solid[-1])
        cut = max(0, deep - abs(dy) * deep // (tall // 2 + 1))
        array[row, edge - cut + 1:edge + 1] = 0
        if cut:
            tone = (232, 214, 160) if dy < 0 else (196, 173, 122)
            array[row, edge - cut, :3] = (64, 39, 40) if dy == 0 else tone

    return picture(array)


def swept(array, rows):
    """the litter off its foot, every shade of it"""
    part = array[rows]
    red, green, blue = (part[..., i].astype(int) for i in range(3))
    part[(red > green * 1.35 + 6) & (red > blue * 1.1)] = 0

    return array


def standing_tree(height=146):
    """the painted tree without its litter, its trunk said again between its branches till it is tall
    enough"""
    tree = picture(swept(values(piece('sp-tree-fall', (0, 0, 50, 124))), slice(-20, None)))
    side = despeckled(tree, 10).transpose(Image.Transpose.ROTATE_270)
    while side.width < height:
        low, high = best_loop(side, 36, 96, min(16, height - side.width + 4))
        side = longer(side, [(low, high)])

    return upright(rusted(trimmed(side.transpose(Image.Transpose.ROTATE_90))), 34, 44)


def joined(left, right, overlap, seed=1):
    """two trunks end to end, their join a ragged one, each row changing over at its own column"""
    chance = random.Random(seed)
    one, two = values(left), values(right)
    out = np.concatenate([one, two[:, overlap:]], axis=1)
    start = one.shape[1] - overlap
    for y in range(out.shape[0]):
        turn = chance.randint(1, overlap - 1)
        out[y, start + turn:start + overlap] = two[y, turn:overlap]

    return picture(out)


def on_row(image, row, height):
    """on a canvas `height` tall, its top at `row`"""
    out = Image.new('RGBA', (image.width, height))
    out.paste(image, (0, row))

    return out


def lying_tree():
    """the painted fallen trunk without its litter, from its torn roots to its broken top; the middle
    of the standing trunk laid down between them makes it long enough, so nothing in it repeats"""
    tree = values(piece('sp-tree-fall', (106, 82, 224, 124)))[:26]
    tree = picture(swept(tree, slice(21, None)))
    height = tree.height
    roots, crown = tree.crop((0, 0, 64, height)), tree.crop((74, 0, tree.width, height))

    trunk = standing_tree().transpose(Image.Transpose.ROTATE_270)
    middle = trunk.crop((38, 0, 118, trunk.height))
    middle = trimmed(middle.crop((0, trunk.height - 32, 80, trunk.height - 8)))
    laid = on_row(levelled(middle, np.arange(middle.width), 0), 12, height)

    return barked(rusted(joined(joined(roots, laid, 6), crown, 6, seed=2)), (50, 128))
