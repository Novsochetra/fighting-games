"""The vaults under the terrace: corbelled openings between its piers, each course a little further out than the
one under it, and the first of them walled up behind, with a clay lamp in its niche."""
import numpy as np

from bm_scene_causeway_block import lay, lengths, stone
from bm_scene_causeway_body import ink_of, pier

FLOOR = 192
SPRING = 176


def vault(sheet, left, right, row, spring=SPRING, courses=4):
    """The stones over one opening, from the terrace's underside `row` down to where it is as wide as it gets."""
    middle, half = (left + right) / 2, (right - left) / 2
    edges = np.linspace(row, spring, courses + 1).round().astype(int)
    for i, (top, foot) in enumerate(zip(edges, edges[1:])):
        open_half = 1.5 + (half - 2) * ((i + 0.4) / courses) ** 0.8
        for start, end in ((left - 1, round(middle - open_half)), (round(middle + open_half), right + 1)):
            if end - start < 3:
                continue

            course(sheet, start, end, top, foot - top + 1, i)


def course(sheet, start, end, top, tall, depth):
    for wide in lengths(end - start, (8, 17), sheet.random) if end - start > 17 else [end - start]:
        stone(sheet, (start, top, wide, tall), 2.0 + depth * 0.12, ink_of(sheet, 0.1), chips=1, lit=0.6)
        # the day off the water lies on what looks down
        lay(sheet, np.full((1, max(1, wide - 3)), 3.2), (start + 1, top + tall - 2), 'stone')
        start += wide


def chamber(sheet, left, right, row):
    """The walled-up opening: small dark courses behind."""
    top = row
    while top < FLOOR + 2:
        tall = int(sheet.random.integers(7, 10))
        start = left
        for wide in lengths(right - left, (9, 16), sheet.random):
            stone(sheet, (start, top, wide, min(tall, FLOOR + 3 - top)), 1.3, 'stone', chips=1, lit=0.5)
            start += wide

        top += tall


def niche(sheet, x, y, wide=11, tall=13):
    """A pointed niche with its sill and the lamp in it, its back glowing from the flame up; `x`, `y` the middle of its
    floor."""
    for up in range(tall):
        half = wide // 2 if up < tall - 5 else max(0, wide // 2 - (up - tall + 6))
        back = 5.4 - up * 0.36 - np.abs(np.arange(-half, half + 1)) * 0.42
        # its left cheek is turned away from the day, its right one takes the flame
        lay(sheet, np.concatenate([[0.4], back[1:-1], [4.4 - up * 0.2]])[None], (x - half, y - up), 'lamplit')

    lay(sheet, np.full((1, 3), 0.4), (x - 1, y - tall + 1), 'lamplit')
    stone(sheet, (x - wide // 2 - 3, y + 1, wide + 6, 5), 4.8, 'lamplit', chips=0)
    bowl = np.array([[3, 5, 5, 4, 3, 3, 1], [np.nan, 3, 4, 3, 2, 1, np.nan], [np.nan, np.nan, 2, 2, 1, np.nan, np.nan]])
    lay(sheet, bowl, (x - 3, y - 2), 'clay')


# the slabs that lie awash: how wide, how far each has sunk, the gap after it
AWASH = ((13, 0, 1), (9, 2, 1), (15, 0, 2), (8, 1, 1), (14, 0, 0))


def sunken_course(sheet, left, row):
    """The floor where the moat stands over it: broad flat slabs, their tops just out of the water in the sun, so a
    wader's road is seen from pier to pier; their faces go off into the green."""
    x = left
    for i, (wide, down, gap) in enumerate(AWASH):
        ink = 'odd_stone' if i in (1, 4) else 'stone'
        for deep, tone in enumerate((6.6, 5.6, 4.6, 3.8, 3, 2.2, 1.6)):
            lay(sheet, np.full((1, wide), tone - down * 0.4), (x, row + down + deep), ink if deep < 5 else 'moss')

        lay(sheet, np.array([[7], [5.6], [4.4]]), (x, row + down), ink)
        lay(sheet, np.full((6, 1), 1.0), (x + wide - 1, row + down + 1), 'stone')
        # worn hollows, wet
        lay(sheet, np.full((1, max(2, wide // 4)), 3.6), (x + wide // 2, row + down + 1), ink)
        x += wide + gap

    for at, wide in ((left + 30, 5), (left + 57, 4)):
        lay(sheet, np.array([[3.8] * wide, [2.4] * wide]), (at, row), 'moss')


def vaults(sheet, bays, row, foot):
    """Every opening of the terrace, and the piers left whole between two of them."""
    for (_, left), (right, _) in zip(bays, bays[1:]):
        pier(sheet, left, right, row, foot, tones=(3.5, 2.8), ragged=1, talls=(8, 12))

    for left, right in bays:
        vault(sheet, left, right, row)
