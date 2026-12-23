"""The thorny cane that holds her when a swoop has run into a thicket: it comes over her crown from behind it,
bends round the back of her head and across the fall of her hair, and goes down before it into the thicket it
grows in."""
import numpy as np

from bm_ap_curve import around, line_through, measured, smooth
from bm_ap_inks import CANE_INKS, CLEAR, LINE
from bm_ap_tilt import turned

# measured from the middle of her face; the turn of it is that of her head
HELD = np.array([(-1, -34), (-10, -27), (-23, -17), (-32, -7), (-35, 4), (-30, 13), (-17, 20), (-3, 26), (7, 36), (12, 47), (12, 58)],
                float)
BROKEN = 0.33
# her crown stands out past it: so far, from one row to the next
CROWN = ((-18, -4), (9, 0))
WIDE = 1.0
EVERY = 9


def thorns_of(curve, along, left):
    """The lines of every thorn, from the cane to its tip: first on one side of the cane, then on the
    other, broad at its foot and hooked back the way the cane came."""
    length = np.hypot(*np.diff(curve, axis=0).T).sum()
    for i, at in enumerate(np.arange(EVERY / 2, length - 3, EVERY) / length):
        dot = np.abs(along - at).argmin()
        out, back = left[dot] * (1 if i % 2 else -1), np.array([left[dot][1], -left[dot][0]])
        foot = curve[dot] + out
        yield line_through(np.linspace(foot - back, foot + out + back * 0.2, 9)), CANE_INKS[2]
        yield line_through(np.linspace(foot, foot + out * 2.4 + back * 1.1, 9)), CANE_INKS[3]


def cane(grid, points, whole=(True, True)):
    """The cane over the picture of her, thin at an end that is `whole`: there it goes in under her hair."""
    rows, columns, nearest, offset, left, dots, curve = around(grid, points, WIDE + 1.2)
    far = dots[nearest]
    from_end = np.minimum(far if whole[0] else 1, 1 - far if whole[1] else 1)
    wide = WIDE * np.clip(from_end / 0.08, 0.3, 1)
    along, lefts = measured(smooth(points))
    thorns = [(x, y, ink) for line, ink in thorns_of(curve, along, lefts) for x, y in line]
    for column, row, _ in thorns:
        grid[row - 1 : row + 2, column] = CANE_INKS[0]
        grid[row, column - 1 : column + 2] = CANE_INKS[0]

    close = np.abs(offset) <= wide + 1.2
    rows, columns, offset, left, wide = (part[close] for part in (rows, columns, offset, left, wide))
    body = np.abs(offset) <= wide
    grid[rows[~body], columns[~body]] = CANE_INKS[0]
    lit = offset * (left @ (-0.6, -0.8)) > 0.45
    grid[rows[body], columns[body]] = np.where(lit[body], CANE_INKS[2], CANE_INKS[1])
    for column, row, ink in thorns:
        grid[row, column] = ink


def pressed(grid, middle, points):
    """What of her hair stood out past the cane gives way where the cane bends round it, less the nearer to her crown."""
    x, y = (points[2:6] - middle).T
    for row in range(int(np.ceil(y[0])), int(y[-1])):
        out = np.interp(row, *CROWN) if row < CROWN[0][-1] else 0
        edge = int(round(np.interp(row, y, x) - out)) + middle[0]
        line = grid[middle[1] + row]
        if (line[:edge] != CLEAR).any():
            line[:edge], line[edge] = CLEAR, LINE


def held(aside=(0, 0), degrees=0, tight=0):
    """It round her, so many pixels aside from where it lies and turned as her head is; as she strains against it, it
    is so many pixels `tight`er round the back of her head."""
    bends = np.clip(-HELD[:, :1] / 35, 0, 1) * (tight, 0)

    def bind(grid, middle):
        points = turned(HELD + bends, degrees) + np.array(aside)
        if tight:
            pressed(grid, middle, points + middle)

        cane(grid, points + middle, (True, False))

    return bind


def snapped(*pieces, kept=1):
    """The two halves of it falling clear of her: how far each has fallen and how far it has turned, and
    what share of each is `kept` from where it broke."""

    def fall(grid, middle):
        curve = smooth(HELD)
        cut = int(len(curve) * BROKEN)
        first, last = int(cut * (1 - kept)), cut + int((len(curve) - cut) * kept)
        halves = (curve[first:cut:6], (True, False), -1), (curve[cut:last:6], (False, True), 0)
        for (half, whole, torn), (aside, degrees) in zip(halves, pieces):
            centre = half.mean(axis=0)
            lies = turned(half - centre, degrees) + centre + middle + np.array(aside)
            cane(grid, lies, whole=whole)
            x, y = np.round(lies[torn]).astype(int)
            grid[y, x : x + 2] = CANE_INKS[3]

    return fall
