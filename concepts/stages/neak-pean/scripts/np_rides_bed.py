"""The bed of the island's lake over the well's throat: silt with old stones sunk in it, `rework/e-beds`,
where the lake's picture ends and the paving under it begins. What of it lies in the lake is seen through
its water; its lower edge runs down between the paving's stones."""
import numpy as np

from np_rides_edges import ends_under, in_waves, outlined
from np_rides_paint import GREY, calmed, whole

WIDE = 384
# the strip in the painting: its rows, and its first column where the paving's begins on the screen
BED_WIDE, STRIP, FROM, BEGINS = 512, (148, 198), 5, 143
# how many of its rows stand over the lake picture's last one, and how far under that its foot reaches
OVER, UNDER = 40, 14
# how deep the silt lies between the paving's stones, stretch by stretch
DEEP = (2, 4, 9, 6, 3, 5, 12, 10, 4, 3, 7, 5, 11, 6, 3, 8, 13, 9, 4, 6, 3, 9, 5, 7, 11, 4)
# in the lake, and as wet earth where the lake is cut open
SUNK, WET = np.array((0.62, 0.86, 0.82)), np.array((0.62, 0.62, 0.56))
# how much of its own colour the lake leaves it
SEEN = 0.5
# the bank it falls off in at the opening: the rows its first columns stand lower
FALLS_OFF = (26, 19, 13, 10, 7, 5, 4, 3, 2, 1)
# a stem of grass is thinner than this
STEM = 5
# stones from further along the same strip, `(box, column, rows lower)`: its middle would lie bare and level
# over the wall's straight course
FALLEN = (((358, 156, 416, 187), 96, 1), ((450, 166, 484, 186), 150, 3))


def without_grass(strip):
    """The silt and the stones alone: blades are too thin to read at this size."""
    solid = strip[..., 3] > 0
    kept = np.zeros_like(solid)
    for shift in range(STEM):
        run = np.ones_like(solid)
        for step in range(STEM):
            run &= np.roll(solid, shift - step, 1)

        kept |= run

    out = strip.copy()
    out[~kept] = 0

    return out


def with_fallen(strip):
    out = strip.copy()
    for (left, top, right, foot), column, lower in FALLEN:
        stone = strip[top - STRIP[0]:foot - STRIP[0], left:right]
        row = top - STRIP[0] + lower
        spot = out[row:row + len(stone), FROM + column:FROM + column + right - left]
        solid = stone[:len(spot), :, 3] > 0
        spot[solid] = stone[:len(spot)][solid]

    return out


def lake_bed():
    top, foot = STRIP
    strip = without_grass(whole('e-beds', BED_WIDE, 28, keyed=True)[top:foot])
    strip = with_fallen(strip)[:, FROM:FROM + WIDE - BEGINS].astype(float)
    strip[..., :3] = calmed(strip[..., :3], 22)
    tall = OVER + UNDER
    out = np.zeros((tall, WIDE, 4))
    out[tall - len(strip):, BEGINS:] = strip
    for i, low in enumerate(FALLS_OFF):
        column = out[:, BEGINS + i].copy()
        out[:, BEGINS + i] = 0
        out[low:, BEGINS + i] = column[:tall - low]

    rows = np.arange(tall)[:, None]
    share = np.clip((rows - OVER + 6) / 12, 0, 1)[..., None]
    grey = (out[..., :3] @ GREY)[..., None]
    sunk = (grey + (out[..., :3] - grey) * SEEN) * SUNK
    out[..., :3] = sunk * (1 - share) + out[..., :3] * WET * share
    silt = out[OVER:, BEGINS:]
    silt[~ends_under(silt[..., :3], DEEP, pull=0.9, joints=0.08, course=in_waves)] = 0
    lined = outlined(out)
    # it lies in the stones' joints: a dark line round it there would rule the wall's whole top
    lined[OVER:, BEGINS + len(FALLS_OFF):] = out[OVER:, BEGINS + len(FALLS_OFF):]

    return lined
