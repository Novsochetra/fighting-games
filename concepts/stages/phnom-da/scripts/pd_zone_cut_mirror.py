"""What the flood shows of the Laterite Cut, laid on its sheet: the falls as pale smears that break up
toward the viewer, and the rust of every pier in a dark band under its foot. Four beats each. Columns
of the piers' strip are offsets in the zone."""
import numpy as np

from pd_fx_tools import SPILL
from pd_hill_kit import picture_of
from pd_zone_cut_ground import surface

FRAMES = 4
RUST = [(50, 24, 20), (84, 38, 24), (118, 54, 30)]


def dashes(rng, wide, share):
    """One row of a smear: which columns of it show, in level strokes, `share` of it in all."""
    row = np.zeros(wide, bool)
    x = int(rng.integers(0, 3))
    while x < wide:
        long = int(rng.integers(2, 8))
        if rng.random() < share:
            row[x:x + long] = True
        x += long + int(rng.integers(0, 3))

    return row


def smear(wide, tall, frame, seed):
    """A fall in the water under it: whole and bright at the line, wider, thinner and broken as it comes
    nearer, each row sliding a little on its own."""
    room = 8
    out = np.zeros((tall, wide + room * 2, 4))
    for row in range(tall):
        share = row / tall
        rng = np.random.default_rng(seed * 100 + row)
        spread = round(share * room * 0.8)
        shown = dashes(rng, wide + spread * 2, 0.95 - share * 0.72)
        slide = round(np.sin(frame / FRAMES * 2 * np.pi + row * 0.9) * (1 + share * 2))
        tone = SPILL[4 if share < 0.2 else 3 if share < 0.55 else 2]
        for i in np.flatnonzero(shown):
            x = room - spread + i + slide
            if 0 <= x < out.shape[1]:
                out[row, x] = (*tone, round(215 * (1 - share) ** 0.8))

    return picture_of(out)


def is_pier(x, line, hollows):
    """Whether stone stands in the water at a column while the flood's line is on row `line`."""
    if surface(x // 16) >= line:
        return False

    return not any(left <= x < right and 184 - rise < line for left, right, rise in hollows)


HOLLOWS = [(0, 16, 24), (16, 48, 32), (80, 96, 32), (96, 160, 48), (160, 176, 40), (192, 208, 40), (208, 240, 48),
           (240, 256, 40), (464, 480, 16), (480, 496, 24), (496, 544, 32), (544, 560, 24), (560, 576, 16), (800, 864, 40),
           (880, 912, 40)]
DEPTH = 10


def piers(line, frame, seed=5):
    """The dark at every pier's foot and its rust broken on the water under it, 10 rows deep."""
    standing = np.array([is_pier(x, line, HOLLOWS) for x in range(1152)])
    out = np.zeros((DEPTH, 1152, 4))
    for row in range(DEPTH):
        share = row / DEPTH
        rng = np.random.default_rng(seed * 100 + row)
        shown = dashes(rng, 1152, 1.0 if row < 2 else 0.86 - share * 0.62)
        slide = round(np.sin(frame / FRAMES * 2 * np.pi + row * 1.1) * share * 2.4)
        for x in np.flatnonzero(shown & standing):
            at = x + slide
            if 0 <= at < 1152:
                tone = RUST[0] if row < 2 else RUST[1 + int((x // 5 + row) % 4 == 0)]
                out[row, at] = (*tone, round(190 * (1 - share) ** 0.7))

    return picture_of(out)


# a fall's own width on the flood and how far its light comes toward the viewer
SMEARS = {'wide': (54, 30, 3), 'mid': (13, 20, 6), 'thin': (7, 14, 9)}


def mirrors():
    out = {}
    for frame in range(FRAMES):
        for name, (wide, tall, seed) in SMEARS.items():
            out[f'cut-mirror-{name}-{frame}'] = smear(wide, tall, frame, seed)
        out[f'cut-mirror-piers-{frame}'] = piers(176, frame)
        out[f'cut-mirror-camp-{frame}'] = piers(158, frame)

    return out
