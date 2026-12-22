"""The strips along the flood's back edge (see pd_water_strips.py), and the far water behind it."""
import numpy as np

from pd_fx_tools import long_runs, wavy
from pd_water_looks import SHORE
from pd_water_strips import OVER, WIDTH, clear, painted, strokes, tones_at


def swells(frame, frames, seed, across):
    """How far the edge stands over the line at each column: low, long, each in its own time."""
    when = 5 * wavy((1, WIDTH), across * 2, 1, seed)[0]
    lie = wavy((1, WIDTH), across, 1, seed + 1)[0]

    return lie + 0.55 * np.cos(2 * np.pi * frame / frames + when)


def crest(look, frame, frames=4, rows=6):
    """The wet edge: its top heaves a pixel, and only the backs of its swells take the light."""
    out = clear(rows)
    lie = swells(frame, frames, 401, 26)
    up = np.where(lie > 0.62, 1, 0)
    lit = long_runs((lie > 0.34)[None], 4)[0] & (wavy((1, WIDTH), 38, 1, 405)[0] > -0.1)
    low = long_runs((lie < -0.5)[None], 4)[0]
    for x in range(WIDTH):
        top = OVER - up[x]
        out[top : OVER + 1, x] = (*look['ramp'][6], 255)
        if lit[x]:
            out[top, x] = (*look['light'][2 if lie[x] > 0.75 else 1], 255)
        elif low[x]:
            out[OVER, x] = (*look['ramp'][4], 255)

    return out


# (how long, how tall) of the small waves that run along the edge, and the gaps between them
WAVES = [(13, 2), (8, 1), (19, 2), (10, 1), (15, 2), (7, 1), (11, 1)]
GAPS = [41, 83, 58, 27, 96, 49, 67]


def wavelet(look, rows=6):
    """Each a steep lit front at its left, a long back at its right, a dark hollow before it."""
    out = clear(rows)
    x = 9
    for (long, tall), gap in zip(WAVES, GAPS):
        for step in range(long):
            share = step / (long - 1)
            up = round(tall * (1 - share) ** 1.3) if step else max(tall - 1, 0)
            column = (x + step) % WIDTH
            out[OVER - up : OVER + 1, column] = (*look['ramp'][5], 255)
            if share < 0.62:
                out[OVER - up, column] = (*(look['light'][3] if step < 3 else look['light'][2 if share < 0.35 else 1]), 255)

        out[OVER + 1, np.arange(x - 3, x + long // 2) % WIDTH] = (*look['ramp'][3], 255)
        x += long + gap

    return out


def froth(look, frame, frames=4, rows=6):
    """Foam against a wall: short heaps two pixels tall at most, thin tails, bare wall between."""
    out = clear(rows)
    when = 2 * np.pi * frame / frames
    lie = wavy((1, WIDTH), 11, 1, 421)[0] + 0.45 * wavy((1, WIDTH), 70, 1, 422)[0]
    lie = lie + 0.16 * np.sin(when + 4 * wavy((1, WIDTH), 50, 1, 423)[0])
    bar = np.quantile(lie, 0.74 - 0.1 * (look['lace'] > 0))
    for x in np.flatnonzero(long_runs((lie > bar)[None], 3)[0]):
        high = lie[x] - bar
        up = 1 if high > 0.5 else 0
        out[OVER - up : OVER + 1, x] = (*look['light'][2 if high < 0.14 else 3], 255)
        if high > 0.3:
            out[OVER - up, x] = (*look['foam'], 255)
            out[OVER + 1, x] = (*look['light'][1], 255)

    return out


def back(look, frame, frames=4, rows=30):
    """The far water: it comes in stroke by stroke over the scene's own and runs into the next."""
    start, long, bar = look.get('shore', SHORE)
    down = np.arange(rows)[:, None]
    ramp = [np.array(look['far'], float) + (np.array(tone, float) - look['far']) * share
            for tone, share in ((look['light'][2], 0.7), (look['light'][1], 0.45), (look['ramp'][6], 0.3),
                                (look['ramp'][6], 0.8), (look['ramp'][5], 0.6))]
    index = np.clip(tones_at(rows, 431, [(0, 2), (12, 2), (19, 3), (30, 4)]), 2, 4)
    index = index + (strokes((rows, WIDTH), 432, (0.55,)) > 0)
    when = 2 * np.pi * frame / frames
    lie = wavy((rows, WIDTH), 46, 0.8, 434) + 0.2 * np.sin(when + 4 * wavy((rows, WIDTH), 70, 3, 435))
    index[long_runs(lie > 0.7, 5)] = 1
    index[long_runs(lie > 1.15, 4)] = 0
    out = painted(ramp, np.clip(index, 0, 4))
    laid = wavy((rows, WIDTH), 52, 0.8, 437) + 0.12 * np.sin(when + 4 * wavy((rows, WIDTH), 70, 3, 438))
    out[~long_runs(laid > np.interp(down - start, [0, long], [bar, -1.8]), 6)] = 0

    return out
