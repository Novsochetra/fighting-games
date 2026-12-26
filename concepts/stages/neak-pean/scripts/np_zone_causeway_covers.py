"""What the raiders of the Drowned Causeway hide behind, each a whole thing of its own painting with few and
big parts: their stack of poles (`cw-poles`), the fallen lintel with its four lotuses (`cw-lintel`).
From ../chatgpt/rework/cw-*-b.png.
Run: PYTHONDONTWRITEBYTECODE=1 ~/flux3-env/bin/python np_zone_causeway_covers.py [name ...]"""
import sys

import numpy as np
from PIL import Image

from np_art import MISSION, graded, painting, save, trimmed
from np_layers_temple_kit import image, pixels, ramped

REWORK = MISSION / 'chatgpt/rework'
# how many columns the whole painting gets, so that one of the painter's own pixels is one of the game's
WIDE = {'cw-poles-b': 101, 'cw-lintel-b': 95}
COLOURS = 44

# a tone for each light of the painting. Poles as brown as the crane's, darker than any stone; the gaps between them middle brown, as
# a hero in black stands before them
POLES = [(0, (62, 43, 28)), (54, (72, 50, 32)), (70, (86, 61, 38)), (88, (99, 71, 44)), (104, (113, 82, 51)),
         (124, (127, 94, 59)), (145, (142, 107, 68)), (164, (155, 120, 77)), (182, (168, 132, 88))]
# the whole stack a step darker and greyer than the men who fight before it, or a diver is lost in it
BEHIND_MEN = dict(multiply=(0.86, 0.89, 0.82), saturation=0.84)
HEMP = [(0, (76, 57, 39)), (76, (99, 76, 51)), (100, (120, 95, 65)), (124, (141, 115, 81)), (150, (159, 134, 97)),
        (172, (175, 151, 112))]
LINEN = [(0, (67, 60, 50)), (76, (81, 74, 61)), (92, (97, 90, 74)), (112, (113, 105, 87)), (136, (128, 120, 101)),
         (166, (144, 135, 114))]
# the quay's own sandstone, its moss and what lies in the dark under it
STONE = [(0, (35, 39, 36)), (26, (43, 45, 41)), (40, (54, 52, 46)), (52, (66, 61, 52)), (66, (82, 74, 60)), (82, (99, 88, 71)),
         (96, (115, 103, 80)), (112, (132, 117, 89)), (128, (147, 130, 97)), (146, (161, 141, 104)), (164, (175, 153, 111)),
         (182, (188, 166, 120)), (205, (199, 177, 129))]
MOSS = [(0, (58, 68, 42)), (84, (72, 84, 47)), (108, (88, 101, 55)), (130, (104, 117, 62)), (150, (121, 132, 72))]
UNDER = [(0, (50, 41, 32)), (58, (58, 48, 37)), (110, (67, 56, 43)), (160, (76, 63, 48))]

# [left, top, right, foot] of the cloth over the poles and of the two ropes round them, in the cut
CLOTH, ROPES = (6, 0, 23, 26), ((21, 0, 27, 36), (24, 0, 30, 3), (50, 0, 56, 36), (54, 0, 57, 3))
# the lintel's own lower edge, the stone under it that shows best, and where it lies again behind the others
SOFFIT, BLOCK, BEHIND, LAST = 17, (23, 18, 48, 29), ((14, 18), (37, 17)), 67


def cut(name):
    return trimmed(painting(str(REWORK / f'{name}.png'), width=WIDE[name], colours=COLOURS))


def inside(shape, *boxes):
    mask = np.zeros(shape, bool)
    for left, top, right, foot in boxes:
        mask[top:foot, left:right] = True

    return mask


def rosy(picture):
    """How rosy a colour is and not orange: the painter's linen."""
    red, green, blue = (part.astype(float) for part in np.moveaxis(pixels(picture)[..., :3], -1, 0))
    share = (green - blue) / np.maximum(red - blue, 1)

    return (red > 98) & (share < np.where(red > 190, 0.43, 0.37))


def poles():
    stack = cut('cw-poles-b')
    shape = (stack.height, stack.width)
    cloth = inside(shape, CLOTH) & rosy(stack)
    ropes = inside(shape, *ROPES) & ~cloth & (pixels(stack)[..., 0] > 125)
    bare = ramped(stack, POLES, ~cloth & ~ropes)
    out = np.where(cloth[..., None], pixels(ramped(stack, LINEN, cloth)), pixels(bare))

    return graded(image(np.where(ropes[..., None], pixels(ramped(stack, HEMP, ropes)), out)), **BEHIND_MEN)


def behind(lintel):
    """Closed for a man to hide behind: the painting's own stone once more under it, brown and in the dark."""
    solid = pixels(lintel)[..., 3] > 0
    opening = np.zeros(solid.shape, bool)
    for row in range(SOFFIT, lintel.height):
        columns = np.nonzero(solid[row, :LAST])[0]
        opening[row, columns[0]:columns[-1] + 1] = True

    opening &= ~solid

    dark = np.zeros((*solid.shape, 4), np.uint8)
    dark[opening] = (*UNDER[0][1], 255)
    dark = image(dark)
    for spot in BEHIND:
        dark.alpha_composite(ramped(lintel.crop(BLOCK).transpose(Image.FLIP_LEFT_RIGHT), UNDER), spot)

    return image(pixels(dark) * opening[..., None])


def lintel():
    painted = cut('cw-lintel-b')
    red, green, blue = (part.astype(float) for part in np.moveaxis(pixels(painted)[..., :3], -1, 0))
    moss = inside(red.shape, (0, 0, painted.width, 11)) & (green > red * 0.74) & (blue < red * 0.56)
    out = behind(painted)
    stone = pixels(ramped(painted, STONE, ~moss))
    out.alpha_composite(image(np.where(moss[..., None], pixels(ramped(painted, MOSS, moss)), stone)))

    return out


PICTURES = {'cw-poles': poles, 'cw-lintel': lintel}

if __name__ == '__main__':
    for name in sys.argv[1:] or PICTURES:
        picture = PICTURES[name]()
        print(save(picture, f'dress/{name}.png').name, picture.size, len(picture.getcolors()), 'colours')
