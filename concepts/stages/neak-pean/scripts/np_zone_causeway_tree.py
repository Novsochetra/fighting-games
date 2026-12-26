"""The old lakeside fig on the far bank of the Drowned Causeway (`cw-shore-tree`), out of
../chatgpt/rework/cw-shore-tree-b.png: it leans back over the water, and the piece of quay its roots grip is
painted with it, so tree, roots and stone are one. It is laid over the kit's wall, its kerb on the walk.
Run: PYTHONDONTWRITEBYTECODE=1 ~/flux3-env/bin/python np_zone_causeway_tree.py"""
import numpy as np
from PIL import Image, ImageDraw

from np_art import save, trimmed
from np_settle import settled
from np_zone_causeway_painted import cut, tinted

# eight of the painting's px to one of the game's
WIDTH = 192
# leaves are the lake's dull olive, bark a grey brown, the stone the walls' own honey brown
LEAF = dict(multiply=(0.83, 0.9, 0.78), saturation=0.64)
BARK = dict(multiply=(0.88, 0.9, 0.82), saturation=0.74)
WALL = dict(multiply=(0.87, 0.97, 0.74), saturation=0.84)
WALK = dict(multiply=(1.2, 1.33, 1.24), saturation=0.54)
INK = (38, 36, 30)
# the kerb's first row and its last, and the columns of it between the roots, which stay as pale as all of the walk
KERB, UNDER = 97, 101
BARE = ((96, 109), (117, 130), (142, 153), (163, 184))
# the roots that go down over the stone
ROOTS = [
    [(110, 97), (120, 97), (116, 103), (112, 110), (111, 116), (108, 116), (108, 112), (106, 116), (104, 116), (106, 108), (110, 103)],
    [(131, 97), (143, 97), (141, 109), (137, 109), (136, 101), (134, 104), (134, 110), (133, 115), (131, 120), (126, 120), (128, 111), (130, 104)],
    [(153, 97), (164, 97), (163, 111), (159, 110), (158, 102), (155, 107), (154, 112), (155, 123), (151, 123), (150, 116), (146, 118), (148, 110), (152, 104)],
]


def masks(painted):
    """Where leaves are, and where stone is: leaves are greener than any bark, stone begins at the kerb."""
    roots = Image.new('L', painted.size)
    for outline in ROOTS:
        ImageDraw.Draw(roots).polygon(outline, fill=1)

    rows, columns = np.mgrid[:painted.height, :painted.width]
    stone = (rows >= KERB) & (np.asarray(roots) == 0)
    walk = np.zeros_like(stone)
    for left, right in BARE:
        walk |= stone & (rows <= UNDER) & (columns >= left) & (columns < right)

    raw = np.asarray(painted).astype(float)
    leaves = (raw[..., 1] > raw[..., 0] * 0.8) & (rows < KERB) & (raw[..., 3] > 0)

    return leaves, stone, walk


def tree():
    painted = trimmed(cut('rework/cw-shore-tree-b', WIDTH, 40))
    out = tinted(painted, **BARK)
    for tone, mask in zip((LEAF, WALL, WALK), masks(painted)):
        out.paste(tinted(painted, **tone), (0, 0), Image.fromarray(np.where(mask, 255, 0).astype(np.uint8)))

    pixels = np.asarray(settled(out, 0.02)).copy()
    solid = np.asarray(painted)[..., 3] > 0
    pixels[~solid] = 0
    pixels[solid, :3] = np.maximum(pixels[solid, :3], INK)

    return Image.fromarray(pixels)


if __name__ == '__main__':
    picture = tree()
    print(save(picture, 'dress/cw-shore-tree.png').name, picture.size, len(picture.getcolors(1 << 20)))
