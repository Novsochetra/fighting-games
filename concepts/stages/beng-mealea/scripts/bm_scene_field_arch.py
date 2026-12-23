"""The door in the end pavilion of the gallery, corbelled as the temple's vaults are: two straight posts, and over them each
course hangs out further than the one under it, stone by stone, none of them dressed to the others any more. The stone that
closed it has slipped and hangs jammed between the last two."""
import numpy as np

from bm_scene_field_bed import CLEAR, Bed
from bm_scene_field_tumble import stone

# in the zone's own columns and rows: the highest row that is open, the foot
CROWN, FOOT = 78, 135
# course by course from the top: the row it begins on, the first column that is open under it, the last, how thick the wall
# is seen on the side that looks up at the light, how light that is
STEPS = (
    (78, 1101, 1112, 3, 0.7), (82, 1099, 1114, 3, 0.8), (90, 1094, 1119, 4, 0.9), (99, 1088, 1124, 4, 0.78),
    (108, 1085, 1128, 4, 0.92), (121, 1086, 1127, 5, 0.8),
)
# the loose stone: its middle, its size, how it hangs
LOOSE = (1110.5, 83.5, 14, 8, 15)


def course(row):
    return [step for step in STEPS if step[0] <= row][-1]


def arch(row):
    """The first column that is open on a row, and the one past the last."""
    if not CROWN <= row < FOOT:
        return 1107, 1107

    top, first, last, *_ = course(row)
    # the lower corner of a stone is worn off where it hangs over
    worn = 1 if row == top and row > CROWN else 0

    return first + worn, last + 1 - worn


def opened(size, at):
    """Every pixel of a picture laid at `at` that is the door's air."""
    out = np.zeros(size[::-1], bool)
    for y in range(size[1]):
        first, last = arch(y + at[1])
        out[y, first - at[0]:last - at[0]] = True

    return out


def loose(size, at):
    """The light of the stone that hangs in it; NaN is air."""
    bed = Bed(at, size)
    stone(bed, *LOOSE, 8, 'crack')

    return np.where(bed.mat == CLEAR, np.nan, np.clip(bed.tone / 7, 0, 1))


def reveal(size, at):
    """The wall's own thickness on the far side, where the evening comes in."""
    out = np.zeros(size[::-1], bool)
    for row in range(CROWN, FOOT):
        last = arch(row)[1] - at[0]
        out[row - at[1], last:last + course(row)[3]] = True

    return out


def dressed(light, at):
    """The near side of each stone round it is dark, for it looks down and away, and so is its foot; the far side is as
    thick as the wall and pale, each of its stones with its own upper edge."""
    for row in range(CROWN - 2, FOOT):
        y = row - at[1]
        first, last = (edge - at[0] for edge in arch(max(row, CROWN)))
        top, *_, thick, lit = course(max(row, CROWN))
        if row < CROWN:
            light[y, first - 2:last + thick] = 0.1 if row == CROWN - 1 else 0.24
            continue

        light[y, first - 2:first] = (0.3, 0.1)
        face = np.linspace(lit - 0.02, lit - 0.26, thick)
        light[y, last:last + thick] = 0.12 if row == top else face + (0.1 if row == top + 1 else 0)
        light[y, last + thick] = 0.1

    for above, step in zip(STEPS, STEPS[1:]):
        # the foot of a course that hangs out over the next
        y = step[0] - at[1]
        for start, end in ((step[1], above[1]), (above[2] + 1, step[2] + 1)):
            light[y - 1, start - at[0]:end - at[0]] = 0.08
            light[y - 2, start - at[0]:end - at[0]] = np.minimum(light[y - 2, start - at[0]:end - at[0]], 0.34)

    return light
