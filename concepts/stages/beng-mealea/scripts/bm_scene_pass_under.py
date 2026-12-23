"""The lower gallery behind the two cellars, seen between the piers of the floors that are left: rows of squat
columns in still water, and far off a door and two windows of the court, each in a frame of its own, that lie on
it in streaks. Part of the wall's second plane (bm_scene_pass_mid.py), on its own columns."""
import numpy as np

from bm_kit_matter import noise

SPAN, TOP, LINE, FOOT = (501, 948), 144, 181, 216
# a door or a window of day at the far end: (its middle, half its width, its top row, its sill). None stands where
# the day of the hall's own hole falls, or it would slide past behind the beam
DAYS = ((540, 7, 162, 174), (656, 10, 160, 180), (788, 7, 162, 174), (880, 10, 160, 180))
# the far row of columns, then the near one: (their middles, half a width, the row they go into the water on)
FAR_ROW = (tuple(range(528, 944, 32)), 3, 182)
NEAR_ROW = ((511, 562, 618, 692, 744, 818, 914), 6, 187)
LINTEL = 155


def day_near(x, y):
    """How much of the day reaches a spot: round each opening, and down the water before it."""
    out = np.zeros(np.broadcast_shapes(x.shape, y.shape))
    for middle, half, top, sill in DAYS:
        air = np.clip(1.2 - np.hypot((x - middle) / (half * 3.8), (y - (top + sill) / 2) / 28), 0, 1)
        lane = np.clip(1.25 - np.abs(x - middle) / (half * 1.4 + (y - LINE).clip(0) * 0.35), 0, 1) * (y >= LINE)
        out = np.maximum(out, np.maximum(air * 0.8, lane) * (0.5 + half / 26))

    return out


def column(tones, middle, half, foot, tone):
    """One squat column: a wide head, a ring, a foot in the water and its image in it, broken by ripples."""
    for row in range(TOP + 7, foot):
        wide = half + (2 if row < TOP + 11 else 1 if row in (TOP + 12, TOP + 13, foot - 3, foot - 2, foot - 1) else 0)
        for i in range(-wide, wide + 1):
            tones[row, middle + i] = tone + (1.1 if i < -wide + 2 else 0 if i < wide - 1 else -0.9)

        if row in (TOP + 11, TOP + 14):
            tones[row, middle - wide:middle + wide + 1] = tone - 1

    for row in range(foot, FOOT):
        if (row + middle) % 4 == 3:
            continue

        sway = round(1.6 * np.sin(row * 1.1 + middle))
        tones[row, middle - half + sway:middle + half + 1 + sway] = tone - 1.3 - 0.03 * (row - foot)


def framed(tones, day):
    """The stone round an opening: the head and the left jamb in shade, the right one and the sill in its light."""
    middle, half, top, sill = day
    left, right = middle - half, middle + half
    tones[top - 5:sill + 4, left - 5:right + 5] = 1.7
    tones[top - 5, left - 5:right + 5] = 2.7
    tones[top - 2:top, left - 2:right + 2] = 0.5
    tones[top:sill, left - 2:left] = 0.6
    tones[top:sill, right:right + 2] = 4.2
    tones[top:sill, right + 2] = 1.0
    tones[sill:sill + 2, left - 3:right + 3] = 4.6
    tones[sill + 2, left - 3:right + 3] = 0.8


def undercroft(width):
    """Tones on the plane's own ramp, NaN where it is not; the openings are the court's to fill."""
    first, last = SPAN
    x, y = np.arange(width)[None].astype(float), np.arange(FOOT)[:, None].astype(float)
    day = day_near(x, y)
    size = (width, FOOT)
    wall = 0.9 + 2.4 * day + 0.5 * noise(size, (15, 7), 41) - 0.35 * (((x // 17 + y // 8) % 3) == 0)
    water = 0.8 + 3.0 * day + 1.3 * (noise(size, (21, 1.5), 43) > 0.5) * (0.4 + day) - 0.02 * (y - LINE)
    tones = np.where(y < LINE, wall, water)
    tones[LINE] = 2.4 + 2.6 * day[LINE]
    for opening in DAYS:
        framed(tones, opening)

    for (middles, half, foot), tone in ((FAR_ROW, 1.9), (NEAR_ROW, 1.1)):
        # no far column before an opening: it would cut it in two
        for middle in [each for each in middles if tone < 1.5 or all(abs(each - at) > wide + 7 for at, wide, *_ in DAYS)]:
            column(tones, middle, half, foot, tone + 1.6 * day[TOP + 24, middle])

        # the beam that goes from head to head
        over = slice(TOP, LINTEL - (0 if tone < 1.5 else 3))
        tones[over, first:last] = 0.7 if tone < 1.5 else 1.3
        tones[over.stop - 1, first:last] = tone + 0.9

    tones[:TOP], tones[:, :first], tones[:, last:] = np.nan, np.nan, np.nan

    return tones
