"""The torrent's mouth in the gully's wall: wet stone going back into the dark under a squared lintel of
the wall's own stone. Columns and rows are the wall picture's own."""
import numpy as np
from PIL import Image

from pd_zone_cut_quarry import WALL


def holed(picture, left, right, top, foot):
    """The torrent's mouth: wet stone going back into the dark under its lintel, in the wall's own tones."""
    pixels = np.asarray(picture).copy().astype(float)
    for row in range(top, foot):
        broken = max(0, 3 - (row - top))
        deep = 0.22 + 0.3 * (row - top) / (foot - top)
        inside = pixels[row, left + broken:right - broken, :3]
        pixels[row, left + broken:right - broken, :3] = inside * deep + np.array((10, 14, 20)) * (1 - deep) * 0.6
        pixels[row, left + broken:left + broken + 2, :3] = WALL[4]
        pixels[row, right - broken - 1, :3] = WALL[0]
    lintel(pixels, left - 6, right + 6, top - 9)

    return Image.fromarray(pixels.round().astype(np.uint8))


# row by row: the wet lip, the dressed face, its foot, the dark under it; a tone over the wall it is set in
FACE = (5, 4, 4, 3, 4, 3, 3, 2, 0)


def lintel(pixels, left, right, top):
    """One long squared block set into the wall over the mouth, in the wall's own mauve: a flat chiselled face,
    a corner broken off, a crack near its middle, its left end lit and its shade on the wall under it."""
    rng = np.random.default_rng(12)
    crack = (left + right) // 2 + 5
    strokes = [(int(x), int(rng.integers(2, 6)), int(rng.integers(3, 7))) for x in rng.integers(left + 3, right - 9, 9)]
    for x in range(left, right):
        gone = max(0, 3 - (right - 1 - x))
        for row, tone in enumerate(FACE):
            if row < gone:
                continue
            tone = min(tone + 1, 5) if x == left and 0 < row < 8 else 2 if x == right - 1 and row < 8 else tone
            pixels[top + row, x] = (*WALL[tone], 255)
        for down in range(2):
            pixels[top + len(FACE) + down, x, :3] *= 0.6 + 0.2 * down
    for x, row, long in strokes:
        pixels[top + row, x:x + long, :3] = WALL[2]
        pixels[top + row + 1, x:x + long, :3] = WALL[4]
    for row in range(1, 8):
        pixels[top + row, crack + (row > 3) - (row > 6), :3] = WALL[1]


def without(picture, left, right, row):
    """The wall open from `row` down between two columns: the far country shows there."""
    pixels = np.asarray(picture).copy()
    pixels[row:, max(left, 0):right] = 0

    return Image.fromarray(pixels)
