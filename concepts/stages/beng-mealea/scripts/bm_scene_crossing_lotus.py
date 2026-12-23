"""Lotus where one can see each plant: a few round leaves lying on the water, two or three held up on their
stalks, one flower or a bud. Drawn leaf by leaf from the raft's own height, the sun on the far left of each."""
import numpy as np

from bm_inks import LEAF, LOTUS, MARIGOLD
from bm_scene_crossing_life import grid
from bm_scene_crossing_parts import WATERS, clear, lay, picture

GREEN = LEAF['moat']
FLOWER_INKS = dict(w=LOTUS[5], c=LOTUS[4], s=LOTUS[2], d=LOTUS[1], y=MARIGOLD[4], g=GREEN[3], G=GREEN[1])
OPEN = (
    '.......w.......',
    '...w..wwc..c...',
    '..wwc.wwc.wcs..',
    '..wwcswwcswcs..',
    '...wwswwcsws...',
    'ww.wwswycswc.cs',
    '.wwcwwscyswcscs',
    '..scwwswcswscs.',
    '...sswccswss...',
    '.....gddg......',
)
# how far a leaf's face opens to the viewer: rows of a lying one and of one held up
LYING, HELD = 5, 7


def lying(tones, x, row, wide, notch=0.62):
    """A leaf on the water: its far rim in the sun, its fold a dark cut in from the near edge."""
    left = x - wide // 2
    for line in range(LYING):
        up = (line - 2) / 2.4
        half = wide / 2 * np.sqrt(max(0, 1 - up * up))
        first, last = round(x - half), round(x + half)
        for column in range(first, last):
            share = (column - left) / wide
            tone = (5, 4, 4, 3, 2)[line] - (share > 0.62) - (line == 1 and share > 0.8)
            tone += line == 1 and share < 0.3
            tones[row - 3 + line, column] = max(1, tone)

    for step in range(3):
        tones[row + 1 - step, left + round(wide * notch) - step] = 1


def held(tones, x, row, wide, high, lean=0):
    """One on its stalk, a shallow dish a little tipped to the sun, lighter inside than under it."""
    for up in range(high):
        column = x + round(lean * (up / high) ** 1.6)
        tones[row - up, column] = 3
        tones[row - up, column + 1] = 1

    x, top = x + lean, row - high - HELD + 2
    for column in range(x - wide // 2, x + wide // 2 + 1):
        across = (column - x) / (wide / 2)
        tip = round(across * 1.2)
        rim = top + 3 + tip - round(2 * np.sqrt(max(0, 1 - across ** 2)))
        foot = top + 3 + tip + round(3 * np.sqrt(max(0, 1 - across ** 2)))
        for line in range(rim, foot + 1):
            inside = line <= top + 3 + tip
            tones[line, column] = (5 if line == rim or across < -0.45 else 4) if inside else 2 if across < 0.3 else 1

        if abs(across) < 0.12:
            tones[top + 2 + tip, column] = 3


def in_green(tones):
    solid = ~np.isnan(tones)

    return picture(GREEN[np.nan_to_num(tones).astype(int).clip(0, 6)], solid)


def shaded(out, tones, row):
    """What they stand in: each leaf's shade under it on the water, a torn line of light before it."""
    pixels = np.asarray(out).copy()
    solid = ~np.isnan(tones[row - 4:row + 3]).all(0)
    for column in np.flatnonzero(solid):
        foot = row + 2 - (~np.isnan(tones[row - 4:row + 3, column]))[::-1].argmax()
        for down, keep in ((1, 1), (2, 3), (4, 2)):
            if (column // 3 + down) % 4 < keep and foot + down < pixels.shape[0] and column + down < pixels.shape[1]:
                pixels[foot + down, column + down] = (*WATERS[1 if down < 4 else 2], 255)

    return picture(pixels[..., :3].astype(float), pixels[..., 3] > 0)


def plant(size, row, lies, holds, blooms):
    """`lies`: (middle, rows nearer than `row`, how wide). `holds`: (middle, how wide, how high, how far it
    leans). `blooms`: (which, left edge, how high over the water)."""
    out, tones = clear(*size), np.full(size[::-1], np.nan)
    for x, down, wide in lies:
        lying(tones, x, row + down, wide, 0.5 + (x * 7 % 5) / 12)

    out = shaded(out, tones, row)
    for x, wide, high, lean in holds:
        held(tones, x, row - 1, wide, high, lean)

    out.alpha_composite(in_green(tones))
    for flower, x, high in blooms:
        cut = grid(flower, FLOWER_INKS)
        stalk = np.asarray(out).copy()
        for up in range(high):
            stalk[row - 1 - up, x + cut.width // 2] = (*GREEN[3], 255)

        out = lay(picture(stalk[..., :3].astype(float), stalk[..., 3] > 0), cut, x, row - high)

    return out


# the crossing's four islands, none like the next: (size, the water's row, what lies, what stands, what blooms)
ISLANDS = {
    'lotus-1': ((48, 44), 31, ((14, 2, 18), (34, -1, 15)), ((11, 13, 11, -2),), ((OPEN, 22, 5),)),
    'lotus-2': ((70, 44), 31, ((12, 1, 16), (28, -2, 13), (45, 3, 20), (60, 0, 12)), ((17, 15, 15, -2), (53, 12, 9, 2)), ((OPEN, 27, 4),)),
    'lotus-3': ((44, 40), 27, ((11, 1, 17), (31, 2, 20)), (), ((OPEN, 14, 2),)),
}


def lotus_island(name):
    return plant(*ISLANDS[name])
