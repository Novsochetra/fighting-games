"""What the lightning lights for a moment: a pale rim along the upper left of the shear legs and the fig,
and the tops of the yard's wall, each the shape of its own picture, to be added on
while the cloud flashes; and a few pale streaks on the flood."""
import numpy as np
from PIL import Image

from pd_art import home
from pd_hill_kit import picture_of
from pd_zone_cut_ground import surface

PALE = np.array((206, 222, 232), float)


def solid(name):
    return np.asarray(Image.open(home(f'{name}.png')).convert('RGBA'))[..., 3] > 0


def shifted(mask, down, across):
    out = np.zeros_like(mask)
    rows, columns = mask.shape
    out[max(down, 0):rows + min(down, 0), max(across, 0):columns + min(across, 0)] = mask[
        max(-down, 0):rows - max(down, 0), max(-across, 0):columns - max(across, 0)]

    return out


def rim(name, rows=None, reach=1):
    """The pixels of a picture that face the sky to the upper left, `reach` deep, brightest outside."""
    mask = solid(name)
    lit = np.zeros(mask.shape)
    for depth in range(1, reach + 1):
        edge = mask & (~shifted(mask, depth, 0) | ~shifted(mask, 0, depth))
        lit = np.maximum(lit, edge * (1 - (depth - 1) / reach))
    if rows is not None:
        lit[rows[1]:] = 0
        lit[:rows[0]] = 0

    return picture_of(np.dstack([np.broadcast_to(PALE, mask.shape + (3,)), lit * 255]))


def broken_line(lit, seed, keep=0.72):
    """A long rim lit in runs, so a straight top never shows as one ruled line."""
    rng = np.random.default_rng(seed)
    runs = np.repeat(rng.random(lit.shape[1] // 5 + 1) < keep, 5)[:lit.shape[1]]

    return lit * runs[None]


def flood_streaks(width=384, height=40, seed=3):
    """Pale dashes lying on the water, thicker toward the near side."""
    rng = np.random.default_rng(seed)
    pixels = np.zeros((height, width, 4))
    for _ in range(70):
        row = int(rng.integers(0, height))
        long = int(rng.integers(3, 6 + row // 5))
        x = int(rng.integers(0, width - long))
        pixels[row, x:x + long] = (*PALE, 150 + row * 2)

    return picture_of(pixels)


# the road's tops the lightning finds: every block's walk line from the bank to the end wall, its top
# row as `rim` lays it, then the decks of stone and the trunk; `(left, right, row)`
TOPS_ROW = 64
DECKS = [(160, 240, 72), (288, 384, 120), (624, 736, 72), (944, 1040, 88)]
# lower than this the tops are in the torrent and the flood
LOWEST = 160


def tops_rim(seed=6):
    """`cut-rim-tops`: a cold glint on the wet top of every ledge, in runs, brightest at its lit
    corner on the left, where a step faces the sky."""
    rng = np.random.default_rng(seed)
    pixels = np.zeros((216 - TOPS_ROW, 1152, 4))
    edges = [(x, x + 1, surface(x // 16)) for x in range(1152)] + [
        (x, x + 1, row) for left, right, row in DECKS for x in range(left, right)]
    for left, _, row in [edge for edge in edges if edge[2] <= LOWEST]:
        glint = 175 + 80 * (left % 16 < 2 and surface((left - 1) // 16) > row)
        pixels[row - TOPS_ROW, left] = (*PALE, glint)
        pixels[row - TOPS_ROW + 1, left] = (*PALE, glint * 0.5)
    pixels[..., 3] = broken_line(pixels[..., 3], seed, 0.66) * (rng.random((1, 1152)) < 0.9)
    for left, _, row in edges:
        for down, share in enumerate((0, 44, 40, 34, 26, 18, 10)):
            if row + down < LOWEST:
                spot = pixels[row - TOPS_ROW + down, left]
                spot[:] = (*PALE, max(spot[3], share))

    return picture_of(pixels)


def falling_light(name):
    """A fall in the flash: all of its water a little, the sides of its strands more."""
    mask = solid(name)
    sides = mask & (~shifted(mask, 0, 1) | ~shifted(mask, 0, -1))
    fading = np.linspace(1, 0.35, mask.shape[0])[:, None]

    return picture_of(np.dstack([np.broadcast_to(PALE, mask.shape + (3,)), (mask * 60 + sides * 70) * fading]))


def rims():
    return {
        'cut-rim-crane': rim('dress/cut-crane-0', (0, 100), 2),
        'cut-rim-fig': rim('dress/cut-fig', (0, 70), 2),
        'cut-rim-fall': falling_light('dress/cut-fall-0'),
        'cut-rim-strands': falling_light('dress/cut-strands-0'),
        'cut-rim-flood': flood_streaks(),
        'cut-rim-tops': tops_rim(),
    }
