"""Colours turned to other colours of the same small palette: a part in shade, a leg on the far side."""
import numpy as np

from sp_lions_paint import CLEAR, lab, nearest

# the far hind leg stands in the lion's own shadow, the painting's teal on its brightest edges
FAR = [(8, 6, 27), (20, 24, 46), (33, 35, 65), (33, 48, 76), (32, 83, 107), (42, 102, 113)]
RIM = [(42, 102, 113), (32, 83, 107)]
# what is left of red, green and blue on the curls behind the mane, where one part lies close under
# another, and deep under the belly
NECK = (0.64, 0.56, 0.54)
DEEP = (0.5, 0.4, 0.42)
BELLY = (0.26, 0.2, 0.3)


def table_of(colors, palette):
    table = np.full(CLEAR + 1, CLEAR, np.uint8)
    table[:len(palette)] = nearest(colors, palette)

    return table


def shade_table(palette, light):
    """For every colour, the palette's nearest to it in so much of its light."""

    return table_of(np.asarray(palette, float) * light, palette)


def ramp_table(palette, ramp):
    """For every colour, the ramp's colour as light as it is."""
    light = lab(palette)[..., 0]
    at = (light - light.min()) / np.ptp(light) * (len(ramp) - 1)
    low = np.clip(at.astype(int), 0, len(ramp) - 2)
    share = (at - low)[:, None]
    stops = np.asarray(ramp, float)

    return table_of(stops[low] * (1 - share) + stops[low + 1] * share, palette)


def far_leg(near, palette):
    """The far hind leg is the near one in the lion's shadow, lit teal along its front."""
    leg = ramp_table(palette, FAR)[near]
    solid = leg != CLEAR
    for depth, color in enumerate(RIM):
        edge = solid & ~np.roll(solid, -1 - depth, 1) & np.roll(solid, -depth, 1)
        leg[edge] = nearest(np.array(color), palette)

    return leg


# the painter lit the lions' far side a strong teal, and the game turns a lion that looks left round, that side to the
# sun: a stone grey-blue reads as shade on either side
CALM = np.array([0.95, 0.97, 1.0])


def calmed(palette):
    colors = np.asarray(palette, float)
    teal = (colors[:, 1] - colors[:, 0] > 25) & (colors[:, 2] - colors[:, 0] > 25)
    grey = (colors[teal] @ np.array([0.3, 0.59, 0.11]))[:, None]
    colors[teal] = (colors[teal] * 0.42 + grey * 0.58 + 6) * CALM

    return colors.round().astype(np.uint8)


# the painter's darks were indigo, plum and wine: on this mission's stone the shade is a blue-teal slate, as deep and
# never quite black, and a brick's shade is umber
SLATE, SMOKE = np.array([0.69, 1.084, 1.38]), np.array([0.8, 1.03, 1.22])
DEEPEST = 15


def hue(color):
    red, green, blue = (float(part) for part in color)
    top, span = max(color), max(1.0, float(max(color)) - float(min(color)))
    turn = (green - blue) / span if red == top else 2 + (blue - red) / span if green == top else 4 + (red - green) / span

    return turn * 60 % 360


def slated(palette):
    """The palette with every violet of its shade turned to slate, and every wine red to umber, as light as it was."""
    out = np.asarray(palette, float).copy()
    for i, color in enumerate(np.asarray(palette, float)):
        light, at = color @ np.array([0.3, 0.59, 0.11]), hue(color)
        if 224 < at < 332 and np.ptp(color) > 8:
            out[i] = max(light, DEEPEST) * (SMOKE if color[0] > color[1] + 8 and light > 30 else SLATE)
        elif 332 <= at < 352:
            out[i, 2] = color[1] * 0.98

    return np.clip(out, 0, 255).round().astype(np.uint8)
