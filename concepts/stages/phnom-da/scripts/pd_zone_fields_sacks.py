"""The raiders' rice sacks under their stage: courses laid in bond, each sack over the joint of the two
below it and with a line of its own, tied off at both ends, two bands of one faded blue round its cloth,
brown shade between them. The two low courses are pale, the two under the stage's boards lie in its
shade: the camp's fight is fought before it, and a raider's head and arms stand clear of the dark."""
import numpy as np

from pd_dress_water_motion import shadowed
from pd_kit_matter import noise, ramp
from pd_zone_fields_tools import blank, picture, ringed

SACK = ramp('#3d2f24', '#5a4c3a', '#7b6d52', '#9b8c69', '#b8aa82', '#d3c79f')
SHADE = (74, 57, 42)
EDGE = (66, 50, 38)
DYE = np.array(((138, 58, 48), (60, 84, 112)), float)
# the boards over it keep the day off its two top courses: the last rows of their shade, how much is left
BOARDS_SHADE = ((12, (0.6, 0.58, 0.6)), (21, (0.72, 0.7, 0.71)))
DAY = np.array((232, 208, 146), float)
INDIGO = (0.76, 0.8, 0.86)
WIDE, TALL = 62, 42
# each course from the ground up: its foot row, and its sacks as [left, wide, tall, how much lower its
# right end lies, the end it is tied at] with a seed: an odd one is dyed blue, 711 and 719 have no bands
COURSES = (
    (40, (((4, 25, 10, 0, -1), 713), ((29, 28, 10, 0, 1), 707))),
    (31, (((6, 13, 9, 0, -1), 719), ((18, 24, 10, 0, 1), 711), ((42, 13, 9, 0, 1), 703))),
    (21, (((4, 24, 10, 0, -1), 705), ((28, 27, 10, 0, 1), 713))),
    (12, (((8, 14, 8, 0, -1), 711), ((21, 24, 9, 0, 1), 707), ((44, 10, 7, 0, 1), 719))),
)


def bulge(across):
    """A full sack is as thick to near its ends, where it is drawn in to its ties."""
    return (1 - abs(across) ** 4.4) ** 0.5


def sack(out, spec, foot, seed):
    """One sack from its side, heavy at the bottom: lit along its back, gathered to the end it is tied at
    with two creases running out of it, dull where it lies on the next."""
    left, wide, tall, tilt, tied = spec
    weave = noise((32, 16), (4, 2), seed)
    for column in range(wide):
        across = (column + 0.5) / wide * 2 - 1
        full, drop = bulge(across), round(tilt * across)
        top, last = round(foot - tall * (0.42 + 0.58 * full)) + drop, round(foot - tall * 0.4 * (1 - full)) + drop
        for row in range(top, last + 1):
            down = (row - top) / max(1, last - top)
            tone = 3.9 - down * 2.3 - max(0, across) * 0.8 + weave[row % 16, column] * 0.8 - (row == last) * 1.1
            tone -= (across * tied > 0.72) * 0.7
            out[row, left + column] = (*SACK[int(np.clip(round(tone), 0, 5))].astype(int), 255)
    banded(out, spec, foot, seed)
    end = left + (wide - 2 if tied > 0 else 1)
    for way, long in ((-1, 3), (1, 4)):
        for step in range(1, long + 1):
            out[foot - tall // 2 + round(way * step * 0.5), end - tied * step, :3] = SACK[1 if step < long else 2]
    ear = foot - tall // 2 + round(tilt * tied)
    for step, reach in ((1, 1), (2, 2)):
        column = end + tied * step
        if 0 <= column < out.shape[1]:
            out[ear - reach:ear + reach, column] = (*SACK[4 if step == 2 else 1].astype(int), 255)

    return out


def banded(out, spec, foot, seed):
    """Two bands dyed round the cloth toward the end that is not tied, bulging with it."""
    if seed % 5 in (1, 4):
        return out

    dye = DYE[seed % 2]
    left, wide, tall, _, tied = spec
    for step in (0, 2):
        middle = left + round(wide * (0.42 if tied > 0 else 0.58)) - tied * step
        for row in range(foot - tall, foot + 1):
            column = middle - tied * (0 if row < foot - tall + 3 or row > foot - 3 else 1)
            if 0 <= row < len(out) and out[row, column, 3]:
                cloth = out[row, column, :3].astype(float)
                out[row, column, :3] = (dye * cloth.mean() / 100 * 0.74 + cloth * 0.26).clip(0, 255)

    return out


def under_boards(out):
    """The stage's own shade on it: over its two top courses, and no lower."""
    ragged = noise((WIDE + 2, 16), (5, 16), 71)[0, :WIDE] * 1.2
    rows = np.arange(TALL)[:, None] + ragged[None]
    left = np.ones((TALL, WIDE, 3))
    for last, share in reversed(BOARDS_SHADE):
        left[rows < last] = share
    out[..., :3] = (out[..., :3] * left).round()

    return out


def bleached(out):
    """The day on its cloth, and its bands a deep blue: the lines between the sacks stay as they are."""
    rgb = out[..., :3].astype(float)
    rgb[rgb[..., 2] > rgb[..., 0]] *= INDIGO
    share = np.where((rgb.max(-1) > 90) & (rgb[..., 0] > rgb[..., 2]), 0.3, 0)[..., None]
    out[..., :3] = (rgb + (DAY - rgb) * share).round()

    return out


def packed(out):
    """What is seen between the sacks is the shade of the ones behind, never the night."""
    solid = out[..., 3] > 0
    for row in range(out.shape[0]):
        columns = np.flatnonzero(solid[row])
        if len(columns):
            gap = np.arange(columns[0], columns[-1] + 1)
            out[row, gap[~solid[row, gap]]] = (*SHADE, 255)

    return out


def stacked():
    """Each sack ringed by itself, so it is seen where one ends and the next begins."""
    out = blank(WIDE, TALL)
    for foot, sacks in COURSES:
        for spec, seed in sacks:
            own = ringed(sack(blank(WIDE, TALL), spec, foot, seed), EDGE, foot=False)[1:-1, 1:-1]
            out = np.where(own[..., 3:] > 0, own, out)

    return out


def sack_pieces():
    return {'fields-sacks': shadowed(picture(under_boards(bleached(packed(stacked())))))}
