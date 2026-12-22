"""The canoe moored in the levee's arch, in pure profile: one dug-out hull under one gunwale's line, a post at its
bow, the top of a fish basket and of a heaped net seen over its side, nothing of its inside; its rope down in the
water at its left, where it is as the flood lifts the boat."""
import numpy as np

from pd_kit_matter import noise, ramp
from pd_zone_fields_props import EDGE
from pd_zone_fields_tools import INK, blank, line, picture, ringed
from pd_zone_fields_wicker import basket

HULL = ramp('#3a2f27', '#54483d', '#6c6153', '#867a68', '#a09380', '#b8aa92', '#d4c8b0')
NET = ramp('#3b3a30', '#5a5848', '#7a7762', '#9b967c')
ROPE = ((158, 132, 92), (112, 90, 62))
LONG, REACH = 48, 13
# the hull's first column in the picture, and its gunwale's lowest row
BOW, WAIST = REACH, 13
WAKE = ((206, 204, 186), (164, 156, 130))


def sheer(column):
    """The gunwale's row in a column of the hull: level but for its two ends, the bow's a little higher."""
    ahead = max(0, 13 - column) / 13
    astern = max(0, column - LONG + 11) / 10

    return WAIST - round(3.4 * ahead ** 1.6 + 2.2 * astern ** 1.6)


def keel(column):
    """The hull's last row there: it leaves the water under each end."""
    ends = max(0, 1 - min(column, LONG - 1 - column) / 15)

    return WAIST + 7 - round((8 if column < LONG / 2 else 6) * ends ** 1.7)


def hull(out):
    """One side of one log: its gunwale pale with wear, a shade right under it, then the round of the hull
    going dark toward the water, and an adze's checks along it."""
    grain = noise((64, 16), (13, 1.3), 31)
    for column in range(LONG):
        top, foot = sheer(column), max(keel(column), sheer(column) + 2)
        for row in range(top, foot + 1):
            down = row - top
            tone = 5.6 if down == 0 else 4.4 if down == 1 else 2.0 if down == 2 else 4.1 - down * 0.5
            tone += grain[row % 16, column] * 0.8 * (down > 2) - (column > LONG * 0.7) * 0.7
            out[row, BOW + column] = (*HULL[int(np.clip(round(tone), 0, 6))].astype(int), 255)
    for column, row, long in ((10, 17, 6), (23, 18, 9), (35, 17, 4)):
        line(out, (BOW + column, row), (BOW + column + long, row), HULL[1].astype(int))
    # the post her rope is made fast to
    for row in range(sheer(1) - 3, sheer(1) + 1):
        out[row, BOW + 1:BOW + 3] = [(*HULL[tone].astype(int), 255) for tone in (5, 2)]

    return out


def load(out):
    """What she carries, as much of it as stands over her side."""
    creel = basket(13, 8, seed=8, pale=-0.6)
    creel[(creel[..., :3] == INK).all(-1), :3] = EDGE
    out[WAIST - 5:WAIST + 3, BOW + 9:BOW + 22] = creel
    mesh = noise((32, 16), (3, 2), 37)
    for column in range(13):
        crown = round(4.4 * (1 - abs((column - 5) / 7.5) ** 1.8))
        for row in range(WAIST - max(0, crown), WAIST + 1):
            tone = 2.4 - (column > 7) * 0.9 + mesh[row, column] * 0.9 - (row + column) % 3 * 0.35
            out[row, BOW + 27 + column] = (*NET[int(np.clip(round(tone), 0, 3))].astype(int), 255)

    return out


def moored(beat):
    """One beat on the water: the rope slack or drawn a pixel, rings let go from the hull's two ends."""
    out = ringed(hull(load(blank(REACH + LONG + 6, 24))), EDGE, foot=False)[1:-1, 1:-1]
    foot = WAIST + 7
    slack = (1.2, 1.8, 2.4, 1.8)[beat]
    for step in range(40):
        share = step / 39
        x = round(4 + (BOW - 3) * share)
        row = round(foot + (sheer(1) + 1 - foot) * share + slack * 4 * share * (1 - share) * 0.6)
        out[min(row, foot), x] = (*ROPE[x % 3 == 0], 255)
    out[foot, 1 + beat % 2:8 - beat % 2, :] = (*WAKE[0], 200)
    for side, start in ((-1, BOW + 9), (1, BOW + LONG - 10)):
        for ring in (beat, beat + 4):
            for step in range(3 + ring // 2):
                x = start + side * (ring * 2 + step)
                if BOW - 8 < x < out.shape[1] and (x + beat) % 4:
                    out[foot, x] = (*WAKE[ring > 3], 220 - ring * 18)

    return picture(out)


def canoe_pieces():
    return {f'fields-canoe-{beat}': moored(beat) for beat in range(4)}
