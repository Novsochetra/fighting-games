"""The crack in the natural arch: a slot broken right through its crown, that the day of the sump goes on down by."""
import numpy as np

from pd_kit_matter import noise, ramp

# the slot from the walk line to the crown's underside, as (row, its middle, half its width): wide where the crust has
# broken off into it, and all the way wider than the ray in it (`cave-beam-pool`), which touches no stone
CRACK = [(119, 320.4, 4.2), (121, 321.2, 3.8), (124, 322.8, 3.3), (128, 325, 3.4), (132, 327.2, 3.3), (137, 329.8, 3.8)]
# down to this row nothing hangs under it: a tooth there would have lost its root
CLEAR_TO = 148
DEEP = ramp('#161a2a', '#1e2438', '#283048')
DAY = ramp('#46566a', '#6f8494', '#a5b8bf')
# what else gave when it broke: hairlines off either side, as (row, its way, how long, how it falls)
HAIRS = [(123, -1, 6, 0.5), (127, 1, 5, 0.35), (131, -1, 4, 0.8)]


def edges(row):
    """The slot's first column and the one after its last, as the stone broke: in steps, never both sides alike."""
    rows, middles, halves = zip(*CRACK)
    left, right = (noise((64, 8), (3, 8), seed)[0][row % 64] for seed in (177, 178))
    middle, half = np.interp(row, rows, middles), np.interp(row, rows, halves)

    return int(round(middle - half + min(left, 0) * 1.6)), int(round(middle + half + max(right, 0) * 1.6))


def cracked(pixels, left, top):
    """Dark in its depth, its left side in its own shade, its right one lit by the day that goes down past it."""
    stone = pixels[..., 3] > 0
    for row in range(CRACK[0][0], CRACK[-1][0] + 1):
        first, end = edges(row)
        line, solid = pixels[row - top], stone[row - top]
        for x in range(first - 1, end + 2):
            if not solid[x - left]:
                continue

            if x < first:
                line[x - left, :3] *= 0.5
            elif x < end:
                line[x - left, :3] = DEEP[int(np.clip((row - 119) / 6, 0, 2))]
            else:
                line[x - left, :3] = DAY[2 - (row > 124)] if x == end else line[x - left, :3] * 0.6 + DAY[1] * 0.35

    first, end = edges(CRACK[-1][0])
    pixels[CRACK[-1][0] + 1 - top : CLEAR_TO - top, first - 1 - left : end + 1 - left] = 0

    return haired(pixels, left, top)


def haired(pixels, left, top):
    for row, way, long, fall in HAIRS:
        first, end = edges(row)
        for step in range(1, long + 1):
            y, x = row + round(step * fall) - top, (end if way > 0 else first - 1) + way * step - left
            if pixels[y, x, 3]:
                pixels[y, x, :3] *= 0.45

    return pixels
