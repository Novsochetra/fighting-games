"""The landings' legs where they stand in the moat: whole down to the waterline, and under it only what the ripples
give back of them, in level dashes that slip a pixel or two from row to row. Called by sp_rides.py (`landings`).
"""
import numpy as np

from sp_layers_west_kit import image, rgba

# a dash from its sunlit left end to its shaded right one, paler as it lies deeper
TONES = [(222, 178, 118), (156, 124, 92), (62, 98, 104)]
FOAM = (226, 240, 222)


def runs(row):
    # (first column, columns) of every leg cut by this row
    solid = np.flatnonzero(row[:, 3] > 0)

    return [(run[0], len(run)) for run in np.split(solid, np.flatnonzero(np.diff(solid) > 1) + 1) if len(run) > 3]


def dashed(out, left, wide, y, down):
    if (down * 5 + left) % 7 in (2, 5):
        return

    slip = round(1.7 * np.sin(down * 1.35 + left))
    short = down // 9 + (down * 3) % 4
    for x in range(left + slip + short // 2, left + slip + wide - (short + 1) // 2):
        share = (x - left - slip) / wide
        tone = np.array(TONES[0 if share < 0.3 else 1 if share < 0.7 else 2], float)
        if 0 <= x < out.shape[1]:
            out[y, x] = (*np.rint(tone * (1 - down / 90) + np.array((60, 130, 130)) * down / 90), 255)


# the near landing's cross beam: its rows, where it stops short under the planks, and columns of it like the ones it lacks
BEAM_ROWS, STOPS, LIKE = slice(65, 71), slice(91, 96), slice(71, 76)


def beam_carried_out(landing):
    # out to the planks' own end, so the shore's stones do not show in the corner between them
    values = rgba(landing)
    values[BEAM_ROWS, STOPS] = np.where(values[BEAM_ROWS, STOPS, 3:] > 0, values[BEAM_ROWS, STOPS], values[BEAM_ROWS, LIKE])
    values[BEAM_ROWS, STOPS.stop - 1] = values[BEAM_ROWS.start, LIKE.start]

    return image(values)


def standing_in_water(landing, waterline=74):
    values = rgba(landing)
    legs = runs(values[waterline])
    values[waterline:] = 0
    for left, wide in legs:
        for y in range(waterline + 1, values.shape[0]):
            dashed(values, left, wide, y, y - waterline)

        # the water parts white round it
        for x in range(max(0, left - 2), min(values.shape[1], left + wide + 3)):
            if (x - left) % 4 != 1:
                values[waterline + (left <= x < left + wide), x] = (*FOAM, 255)

    return image(values)
