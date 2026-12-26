"""The trees that pass before the island while it comes nearer (`np-covers.png`): the great tree of
chatgpt/rework/np-great-tree-b.png with its bells and the two palm islets (np_gallop_palms.py), both on the
painter's own pixels, each tall enough to hide the island's tower. What is under the water is cut by the game
(in-the-lake.js)."""
import numpy as np
from PIL import Image

from np_art import graded, trimmed
from np_gallop_horse import LAKE, row
from np_gallop_own import REWORK, aired, own_pixels, without_pink
from np_gallop_palms import KEPT, palm_islets
from np_planes import firmed_up
from np_whole import whole

CELL = (264, 176)
# bits of a painted twig left alone in the air
CRUMB = 5
LIGHT, AIR = {'multiply': (0.86, 0.87, 0.82), 'saturation': 0.68}, 0.2
# the palms are all fringe, and so little of a leaf's green is left at this size
PALM_LIGHT = {'multiply': (0.86, 0.89, 0.8), 'saturation': 0.95}
# the bark of both is a warm rose and their leaves a brown olive; how much of the way each goes to the tones of
# the tree at the gate: the palms' dead fronds were painted red, which this lake never has
MUCH = (0.6, 1)
# the rows of each foot that are under the lake: the great tree's roots hang down from its sandbank
SUNK = (9, KEPT)
WET = (44, 84, 82)
# the leaves and the bark of the tree at the far bank's gate (np_gallop_gate.py), from the darkest to the
# lightest: the great tree is its neighbour on the same lake
LEAVES = [(40, 44, 36), (71, 74, 56), (99, 102, 69), (117, 119, 72), (144, 142, 94), (163, 157, 105)]
BARK = [(40, 42, 37), (69, 63, 54), (101, 88, 72), (139, 122, 97), (182, 163, 122), (196, 178, 134)]
GREY = np.array([0.3, 0.59, 0.11])


def yellower(colours):
    return colours[..., 1] - colours[..., 2] > colours[..., 1] * 0.2


def neighbourly(picture, much, is_leaf=yellower):
    """Each leaf and each piece of bark in the tone the gate's tree has for one as light."""
    pixels = np.asarray(picture).copy()
    colours = pixels[..., :3].astype(float)
    light = colours @ GREY
    leafy = is_leaf(colours)
    for ramp, mine in ((LEAVES, leafy), (BARK, ~leafy)):
        steps = np.array(ramp, float)
        toned = np.stack([np.interp(light, steps @ GREY, steps[:, channel]) for channel in range(3)], axis=-1)
        pixels[mine, :3] = (colours * (1 - much) + toned * much)[mine].round()

    return Image.fromarray(pixels)


def wet_foot(picture, sunk):
    """The last rows over the water, a tone deeper and cooler where they are wet."""
    pixels = np.asarray(picture).copy()
    water = picture.height - sunk
    for y in range(water - 4, water):
        share = 0.18 + 0.12 * (y - water + 4)
        pixels[y, :, :3] = pixels[y, :, :3] * (1 - share) + np.array(WET) * share

    return Image.fromarray(pixels)


def on_cell(piece):
    cell = Image.new('RGBA', CELL)
    cell.alpha_composite(piece, ((CELL[0] - piece.width) // 2, CELL[1] - piece.height))

    return cell


def main():
    great = trimmed(whole(without_pink(own_pixels(REWORK / 'np-great-tree-b.png', 5.7, exact=True)), CRUMB))
    trees = [
        firmed_up(wet_foot(aired(graded(neighbourly(tree, much), **light), AIR), sunk))
        for tree, much, light, sunk in zip((great, palm_islets()), MUCH, (LIGHT, PALM_LIGHT), SUNK)
    ]
    print([tree.size for tree in trees])
    row([on_cell(tree) for tree in trees]).save(LAKE / 'np-covers.png', optimize=True)


if __name__ == '__main__':
    main()
