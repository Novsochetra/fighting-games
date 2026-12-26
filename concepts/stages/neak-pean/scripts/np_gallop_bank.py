"""The bank the heroes wait on for Balaha, laid over its tiles: the dry turf of the dyke before it
(`chatgpt/rework/edge-turf`, np_zone_edge_turf.py), a lock of it hanging over each end, the leafy earth of
`chatgpt/rework/e-beds.png` under it, and old blocks of `c-banks.png` that hold its foot in the lake.
One picture; its row TOP is the road's."""
import numpy as np
from PIL import Image

from np_art import BACKDROPS, graded
from np_gallop_own import REWORK, own_pixels, without_pink
from np_gallop_passing import banks
from np_settle import settled
from np_zone_edge_turf import DRY, locks, mat, strip

WIDE, TOP, HIGH = 264, 22, 52
# its last stones lie out past the turf, under the raft's stern, each whole
PAST = 22
# the morning on the lake is duller than the dyke's evening
TURF = {'multiply': (0.94, 0.96, 0.9), 'saturation': 0.8}
EARTH = {'multiply': (0.66, 0.66, 0.6), 'saturation': 0.55}
STONE = {'multiply': (0.64, 0.61, 0.54), 'saturation': 0.55}
# how far under the grass the earth begins, how far in from the bank's ends it stops, and how many of
# its rows are laid twice, the second lower, so it reaches the lake's floor
BEGINS, INSET, LOWER = 2, 5, 13
# which of the sheet's stones, its left column, the row its top is on, if it is turned round
STONES = [
    (4, 7, 34, False), (6, 58, 38, True), (2, 96, 36, False), (5, 170, 35, True), (4, 238, 37, True), (6, 229, 30, False),
]
# how far the grass keeps off an end its lock covers
KEEP = 34
# the zone's ground is drawn from this column of the picture on: what stands before it is cut off
FROM = 8


def earth():
    sheet = without_pink(own_pixels(REWORK / 'e-beds.png', 4))
    bed = np.asarray(graded(sheet.crop((0, 59, 392, 80)), **EARTH))
    wide = np.arange(WIDE - INSET * 2 - FROM)
    out = np.zeros((HIGH, WIDE + PAST, 4), np.uint8)
    for row, shift in ((TOP + BEGINS, 0), (TOP + BEGINS + LOWER, 150)):
        rows = min(len(bed), HIGH - row)
        part = bed[:rows, (wide + shift) % bed.shape[1]]
        under = out[row:row + rows, FROM + INSET:WIDE - INSET]
        under[part[..., 3] > 0] = part[part[..., 3] > 0]

    return Image.fromarray(out)


def laid(out, pixels, x, share):
    """Turf with its walked row on the road's."""
    turf = settled(graded(Image.fromarray(pixels), **TURF))
    row = TOP - mat(pixels, share)
    out.alpha_composite(turf.crop((0, max(0, -row), turf.width, turf.height)), (x, max(0, row)))


def main():
    out = earth()
    stones = banks()
    for which, x, y, turned in STONES:
        stone = graded(stones[which], **STONE)
        stone = stone.transpose(Image.FLIP_LEFT_RIGHT) if turned else stone
        out.paste(stone, (x, y), stone)

    out = settled(out, 0.035)
    laid(out, strip(DRY)[:, 30 + FROM:30 + WIDE - KEEP * 2], FROM + KEEP, 0.95)
    left, right = locks('l')[0], locks('r')[0]
    laid(out, left, FROM, 0.85)
    laid(out, right, WIDE - right.shape[1], 0.85)
    out.save(BACKDROPS / 'dress/gl-bank.png', optimize=True)
    print(out.size)


if __name__ == '__main__':
    main()
