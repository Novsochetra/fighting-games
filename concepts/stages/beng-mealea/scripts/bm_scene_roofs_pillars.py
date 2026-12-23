"""What each pillar under the roofs has come to by itself: one has lost a corner of its head, a creeper has another,
and only the pier by the drowned gallery keeps the pale scar they were all painted with."""
import numpy as np
from PIL import Image

from bm_kit_matter import noise
from bm_scene_roofs_fig_foot import creeper

# round the shaft from its head down, behind it, and round once more: its stems, its leaves [x, row, which, turned]
STEMS = ((19, 7), (15, 11), (9, 14), (4, 18)), ((18, 38), (14, 42), (8, 45), (4, 50)), ((17, 53), (15, 56))
LEAVES = (
    (17, 3, 0, -1), (12, 8, 1, 1), (8, 13, 2, 1), (2, 15, 1, -1), (17, 35, 1, 1), (11, 39, 0, 1), (6, 44, 2, -1),
    (2, 48, 1, 1), (15, 51, 2, 1),
)
# the corner that broke off, how far in from the right on each row from the top, and a flake off its flank
CORNER = (12, 12, 11, 10, 10, 8, 7, 7, 6, 5, 5, 3, 3, 2, 1)
FLAKE = (36, (1, 2, 3, 4, 4, 3, 4, 3, 2, 2, 1))


def unscarred(pixels, shades):
    """The two pale patches under its head go: three pillars with the same one are one picture."""
    head = pixels[7:19, 4:20]
    pale = np.any([(head[..., :3] == shades[tone].astype(int)).all(-1) for tone in (4, 5, 6)], axis=0)
    stain = noise((24, 24), (6, 4), 21)[:12, :16] > 0.1
    head[pale, :3] = np.where(stain[..., None], shades[3], shades[2])[pale]


def broken(picture, shades):
    pixels = np.asarray(picture).copy()
    unscarred(pixels, shades)
    wide = pixels.shape[1]
    for first, line in ((0, CORNER), FLAKE):
        for row, deep in enumerate(line, first):
            right = int(np.flatnonzero(pixels[row, :, 3])[-1]) + 1
            pixels[row, right - deep:right] = 0
            # raw stone, out of the sun: a step paler than the face and then its line
            pixels[row, right - deep - 1, :3] = shades[0]
            pixels[row, max(0, right - deep - 4 + row % 2):right - deep - 1, :3] = shades[3 + (row % 5 == 0)]

    pixels[len(CORNER):len(CORNER) + 1, wide - 5:wide - 2, :3] = shades[4]

    return Image.fromarray(pixels)


def overgrown(picture, shades):
    pixels = np.asarray(picture).copy()
    unscarred(pixels, shades)
    creeper(pixels, STEMS, LEAVES)

    return Image.fromarray(pixels)
