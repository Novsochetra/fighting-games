"""The light between the farthest trunks of the Dry Forest's wood: it ended on one row in every gap, like the sill of a
row of windows. Each gap gets a foot of its own, higher or lower, over the round tops of far shrubs.
"""
import numpy as np

# the rows the painting's light ended between, and how bright light is
SILL = (100, 119)
BRIGHT = 655
# how far each gap's foot goes from there, one gap after the next: up is less
FEET = [-9, 4, -3, 7, -13, 1, -6, 5, -4, -11, 8, -1, -8, 3]
# gaps this near are one: a twig stands between them
TWIG = 2


def gaps(feet):
    """each gap's columns, first and last"""
    columns = np.flatnonzero(feet)
    breaks = np.flatnonzero(np.diff(columns) > TWIG + 1)

    return zip(columns[np.r_[0, breaks + 1]], columns[np.r_[breaks, len(columns) - 1]])


def shrubs(xs, left, seed):
    """how high the round top of a shrub stands over the gap's foot at each column, a lesser one at its side"""
    wide = 11 + seed * 5 % 6
    share = ((xs - left + seed * 3) % wide) / wide * 2 - 1
    lesser = np.abs(xs - left - 3 - seed % 4) / 3.5

    return np.rint(np.maximum(4.5 * np.sqrt(1 - share ** 2), 5.5 * np.sqrt(np.maximum(0, 1 - lesser ** 2)))).astype(int)


def middling(values, rows, columns):
    """the plain colour of a patch"""
    left, right = columns
    patch = values[rows[0]:rows[1], left:right + 1].reshape(-1, values.shape[2])

    return patch[np.argsort(patch[:, :3].astype(int).sum(axis=1))[len(patch) // 2]]


def uneven(values):
    light = values[..., :3].astype(int).sum(axis=2) > BRIGHT
    top, bottom = SILL
    band = light[top:bottom]
    feet = np.where(band.any(axis=0), bottom - 1 - band[::-1].argmax(axis=0), 0)

    for number, span in enumerate(gaps(feet)):
        inks = middling(values, (bottom, bottom + 5), span), middling(values, (top - 8, top), span)
        xs = np.arange(span[0], span[1] + 1)
        for x, rise in zip(xs, shrubs(xs, span[0], number)):
            if feet[x]:
                ended(values[:, x], light[:, x], (feet[x], 114 + FEET[number % len(FEET)] - rise), inks)


def ended(column, light, feet, inks):
    """a column's light ends at its new row in place of its own"""
    (own, foot), (haze, glow) = feet, inks
    if foot >= own:
        column[own - 1:foot + 1] = glow
        return

    under = np.arange(len(column)) > foot
    column[under & light & (np.arange(len(column)) <= own)] = haze
    # the last leaves let some of it through
    column[foot + 1, :3] = (haze[:3].astype(int) + glow[:3]) // 2
