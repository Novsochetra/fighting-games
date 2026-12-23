"""What time and light have laid on the causeway's stones: moss over the lip, the green the water leaves, and the
shade of what stands on it. What hangs and stands there moves: bm_scene_causeway_sway.py."""
import numpy as np

from bm_scene_causeway_green import moss, mossed, wet

# the picture's first column is this far left of the zone's wall: the mission's own first column
BEFORE = 300
COLUMN = lambda offset: offset + BEFORE
ROW = lambda rise: 184 - rise


def growth(sheet):
    mossed(sheet, (COLUMN(3), 150, COLUMN(960), 200), 0.72)
    wet(sheet)
    for left, right, rise, deep in (
        (60, 71, 24, 5), (133, 149, 24, 6), (176, 184, 8, 4), (246, 260, 24, 5), (327, 341, 32, 7), (419, 428, 32, 6),
        (452, 461, 40, 5), (528, 542, 40, 6), (604, 618, 40, 4), (650, 662, 40, 7), (682, 691, 24, 4), (698, 709, 16, 6),
        (789, 798, 16, 5), (813, 822, 42, 4), (892, 906, 40, 6), (940, 950, 0, 5),
    ):
        moss(sheet, COLUMN(left), COLUMN(right), ROW(rise), deep)


# (from, to, rise): the floors under a roof or a deck, and where the sun gets through to them
SHADES = (
    (478, 640, 40, lambda x: False),
    (170, 226, 8, lambda x: x % 9 < 3),
)
# where the morning lies on the gate house's paving, a bay each: from and to on the walk line, and it runs on aslant
# down the slab's face (BEAMS in bm_scene_causeway_hall.py)
PATCHES = ((507, 521), (551, 563), (595, 608))


def shades(sheet):
    """One clean tone of shade under the walk line, which itself stays lit from end to end."""
    for left, right, rise, is_sunny in SHADES:
        first = ROW(rise) + 1
        for x in range(left, right):
            if not is_sunny(x):
                sheet.tone[first:first + 6, COLUMN(x)] -= 1.6

    sunlit_hall(sheet)


def sunlit_hall(sheet):
    """The gate house's floor lies in its shade from pier to pier, but for a pale patch in every bay."""
    top = ROW(40)
    shaded = sheet.tone[top, COLUMN(480):COLUMN(638)]
    shaded -= 1.7
    for left, right in PATCHES:
        for down in range(5):
            row = sheet.tone[top + down, COLUMN(left + down // 2):COLUMN(right + down // 2)]
            row[:] = np.where(np.isnan(row), row, 6.4 - down * 0.5)
