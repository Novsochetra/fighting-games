"""Whole trees for the play plane: the painted fig, and the forest's tall trunks under crowns of their own."""
import numpy as np
from PIL import Image

from sp_dress_kit import biggest, cut, sized, trimmed
from sp_zone_forest_hems import hemmed
from sp_zone_forest_trunks import flapped, shaded


def masked(image, *boxes):
    values = np.asarray(image).copy()
    for left, top, right, bottom in boxes:
        values[top:bottom, left:right] = 0

    return trimmed(Image.fromarray(values, 'RGBA'))


def rows_kept(image, height, middle):
    # a trunk gives up rows of its plain middle and is never scaled
    values = np.asarray(image)
    drop = image.height - height

    return Image.fromarray(np.concatenate([values[:middle], values[middle + drop:]]), 'RGBA') if drop > 0 else image


def fig_tree():
    tree = cut('sp-fig-mid-r2b', (527, 0, 1275, 672))

    return trimmed(biggest(masked(tree, (0, 104, 53, tree.height)), 0))


def recoloured(leaves, tones, light=1.0):
    # the fig's green turned to another tree's, by how light each leaf was painted
    values = np.asarray(leaves).astype(float).copy()
    share = np.clip(values[..., :3] @ (0.3, 0.59, 0.11) / 190 * light, 0, 1)[..., None]
    low, middle, high = np.array(tones, float)
    values[..., :3] = np.where(share < 0.5, low + (middle - low) * share * 2, middle + (high - middle) * (share * 2 - 1))
    values[values[..., 3] == 0] = 0

    return Image.fromarray(np.rint(values).astype(np.uint8), 'RGBA')


def crown(tones, width):
    # the fig's crown without its trunk, over pieces of itself in shade, which fill where the trunk was
    # and leave a ragged hem
    tree = fig_tree()
    leaves = tree.crop((0, 0, tree.width, 104))
    front = Image.fromarray(np.asarray(leaves).copy(), 'RGBA')
    front.paste((0, 0, 0, 0), (92, 80, 176, 104))
    back = recoloured(leaves.crop((40, 0, 150, 66)).transpose(Image.Transpose.FLIP_TOP_BOTTOM), tones, 0.45)
    out = Image.new('RGBA', (leaves.width, 122))
    for x, y in ((74, 54), (30, 40), (112, 44)):
        out.alpha_composite(back, (x, y))

    out.alpha_composite(recoloured(front, tones))

    # the painting's last row was a ruled edge: drooping leaves, bites and holes of light break it
    leaves = np.pad(np.asarray(sized(out, width=width)), ((0, 20), (0, 0), (0, 0))).copy()

    return trimmed(Image.fromarray(hemmed(leaves, tones, width), 'RGBA'))


GOLD = [(44, 54, 52), (142, 116, 58), (226, 192, 104)]
OLIVE = [(40, 56, 52), (112, 112, 58), (196, 184, 98)]


def trunk_of(height):
    # the paler of the two painted trunks, from its roots to where its crown hid it
    trees = cut('sp-forest-mid', (0, 0, 371, 672), whole=True, leaves=False)

    trunk = rows_kept(trimmed(biggest(masked(trees, (0, 0, 39, trees.height), (36, 0, trees.width, 22)), 0)), height, 60)

    # a red line of the painting's ground was left along its shaded side
    values = np.asarray(trunk).copy()
    red, green, blue = (values[..., i].astype(int) for i in range(3))
    values[(values[..., 3] > 0) & (red - green > 25) & (blue > green - 6), :3] = (74, 80, 84)

    return Image.fromarray(values, 'RGBA')


def tall_tree(tones, *, flip=False, height=150, width=170, hidden=34, flap=None):
    # `hidden` rows of trunk run up into the crown; `flap`: (column, how deep) of one more bunch before it
    trunk, leaves = trunk_of(height), crown(tones, width)
    top = trunk.crop((0, 0, trunk.width, 4)).getbbox()
    middle = (top[0] + top[2]) // 2
    behind, before = (Image.new('RGBA', (width, height + leaves.height - hidden)) for _ in range(2))
    behind.alpha_composite(trunk, (max(0, width // 2 - middle), leaves.height - hidden))
    before.alpha_composite(leaves, (0, 0))
    leafy = np.asarray(before)
    if flap:
        leafy = flapped(leafy, flap, tones, width)

    out = Image.fromarray(shaded(np.asarray(behind), leafy, tones), 'RGBA')
    out.alpha_composite(Image.fromarray(leafy, 'RGBA'))

    return out.transpose(Image.Transpose.FLIP_LEFT_RIGHT) if flip else out
