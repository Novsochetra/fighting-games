"""The stack of laterite that carries the raiders' planks in the yard: seven sawn blocks, no two of a size,
their joints apart, laid by hand and lit from the storm's side."""
import numpy as np

from pd_fx_tools import wavy
from pd_hill_kit import picture_of
from pd_zone_cut_blocks import MOSS

WIDE, TALL = 34, 50
# the bench's own wet laterite, a step nearer the light than whoever hides before it
STONE = np.array([(46, 17, 17), (92, 34, 21), (126, 48, 25), (152, 62, 29), (176, 78, 36), (200, 98, 48),
                  (222, 126, 70)], float)
WET = [(204, 142, 108), (164, 172, 170), (226, 176, 138)]
# `(left, top, wide, tall, its own light)`, the lowest course first; `CHIP` is the corner one has lost
BLOCKS = [(0, 34, 21, 14, 3.5), (22, 32, 12, 16, 3.0), (2, 19, 11, 15, 4.0), (14, 17, 19, 15, 3.4),
          (0, 6, 18, 13, 3.8), (19, 4, 13, 13, 3.3), (3, 1, 26, 5, 3.6)]
CHIP = (14, 17, 19, 15)
SEAM = (3, 34, 13)


def face(pixels, box, light, seed):
    """One block: broad patches of tone, its left end and brow lit, its foot dark, its corners worn, and
    laterite's own pits in beds."""
    left, top, wide, tall = box
    rng = np.random.default_rng(seed)
    rows, columns = np.mgrid[0:tall, 0:wide]
    tones = light + wavy((tall, wide), 7, 4, seed) * 1.1 - columns / wide * 0.7 - rows / tall * 0.5
    tones += 1.3 * (columns < 2) + 0.8 * (rows < 2) - 1.3 * (columns > wide - 3) - 1.2 * (rows > tall - 3)
    for _ in range(wide * tall // 26):
        row, x = int(rng.integers(2, max(tall - 2, 3))), int(rng.integers(2, wide - 3))
        tones[row, x:x + int(rng.integers(1, 4))] -= 1.7
        tones[min(row + 1, tall - 1), x] += 1.1
    corner = np.minimum(columns, wide - 1 - columns) + np.minimum(rows, tall - 1 - rows)
    kept = corner >= 1 + (rng.random((tall, wide)) < 0.3)
    painted = STONE[np.clip(np.round(tones), 0, len(STONE) - 1).astype(int)]
    place = pixels[top:top + tall, left:left + wide]
    place[kept] = np.dstack([painted, np.full((tall, wide), 255.0)])[kept]


def open_to_rain(pixels, box, seed):
    """The wet along the top of a block where no other lies on it."""
    left, top, wide, _ = box
    rng = np.random.default_rng(seed)
    for x in range(left + 1, left + wide - 1):
        covered = top > 0 and pixels[top - 1, x, 3] > 0 and pixels[top - 1, x, :3].max() > 60
        if not covered:
            pixels[top, x, :3] = WET[int(rng.choice((0, 0, 1, 2)))]


def chipped(pixels):
    """The corner knocked off the middle course's long block, fresh and pale where it broke."""
    left, top, wide, tall = CHIP
    for row in range(7):
        gone = 7 - row
        x = left + wide - gone
        pixels[top + tall - 1 - row, x:left + wide] = (*STONE[0], 255)
        pixels[top + tall - 1 - row, x - 1:x + 1, :3] = STONE[6 if row % 3 else 5]


def moss(pixels):
    """A line of it in one joint, hanging where the water leaves it."""
    left, row, wide = SEAM
    rng = np.random.default_rng(4)
    for x in range(left, left + wide):
        for down in range(int(rng.choice((1, 1, 2, 3, 4, 6)))):
            pixels[row + down - 1, x, :3] = MOSS[max(3 - down - (x % 3 == 0), 0)]


def stack():
    """`cut-stack`: as tall as the planks it carries stand over the low block, its shade in the last rows."""
    pixels = np.zeros((TALL, WIDE, 4))
    pixels[2:47, 2:WIDE - 3] = (*STONE[0], 255)
    for i, (*box, light) in enumerate(BLOCKS):
        face(pixels, box, light, 60 + i)
    for i, (*box, _) in enumerate(BLOCKS):
        open_to_rain(pixels, box, 80 + i)
    chipped(pixels)
    moss(pixels)
    pixels[48:50, 1:WIDE - 1] = (24, 12, 12, 120)

    return picture_of(pixels)
