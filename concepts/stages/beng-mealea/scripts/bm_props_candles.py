"""Candles left burning for the spirits: a bunch on a stone in the open, and a smaller one on a step of the
dark galleries. Each its own height, its wax run down and over the stone's edge."""
import numpy as np

from bm_props_lamps import WICKS, flame
from bm_props_matter import blank, lay, put
from bm_props_shapes import stone
from bm_props_worn import chipped, shouldered, stained, sunlit

WAX = 'lotus'
# (left, top, how thick, how far its top leans, whether it burns), the ones behind first
OPEN = ((13, 7, 4, 0, True), (17, 4, 4, 0, True), (6, 10, 4, -2, True), (22, 12, 5, 0, True), (10, 14, 5, 0, True), (27, 9, 3, 1, False),
        (3, 16, 4, 0, False))
DARK = ((7, 5, 4, 0, True), (12, 9, 5, 0, True), (18, 13, 4, 0, True), (23, 11, 3, 2, False), (3, 14, 4, 0, False))
# where the wax runs over the stone's edge: (column, how long)
RUNS = ((5, 3), (12, 6), (15, 4), (20, 7), (25, 3))
FOOT = 18


def candle(out, left, top, thick, lean, burns):
    """One candle down to the stone: its rim melted low on one side, a run of wax on its lit side."""
    tall = FOOT - top
    for row in range(tall):
        x = left + round(lean * (1 - row / tall))
        shade = np.linspace(0.94, 0.5, thick - 1)
        out.light[top + row, x:x + thick - 1], out.ink[top + row, x:x + thick - 1] = shade, WAX
        out.light[top + row, x + thick - 1], out.ink[top + row, x + thick - 1] = 0.1, WAX
        if burns and row < 3:
            out.light[top + row, x:x + thick - 1], out.ink[top + row, x:x + thick - 1] = shade * 0.9, 'lamp'

    if top + 5 < FOOT:
        out.light[top + 1:top + 5, left + round(lean * 0.8) - 1], out.ink[top + 1:top + 5, left + round(lean * 0.8) - 1] = (0.7, 0.86, 0.94, 0.3), WAX

    return out


def wax_over(out, wide, runs):
    """The pool they stand in and its drips down the face of the stone."""
    pool = 0.72 + 0.2 * (np.arange(wide) % 5 < 3)
    out.light[FOOT, 3:3 + wide], out.ink[FOOT, 3:3 + wide] = pool, WAX
    for x, long in runs:
        for step in range(long):
            for column, light in ((x, 0.92), (x + 1, 0.56)):
                out.light[FOOT + step, column], out.ink[FOOT + step, column] = light if step < long - 1 else 0.7, WAX

        out.light[FOOT + long, x:x + 2] = np.maximum(0.14, out.light[FOOT + long, x:x + 2] - 0.3)

    return out


def glowing_edge(out, lit, reach=5):
    """The stone's top in the flames' amber, brightest under them, and nothing else of it."""
    x = np.arange(out.width)
    near = np.min([np.abs(x - spot) for spot, _ in lit], axis=0)
    for row, share in ((FOOT + 1, 1), (FOOT + 2, 0.7), (FOOT + 3, 0.4)):
        mine = (near < reach * share) & np.isin(out.ink[row], ('stone', 'moss')) & (out.light[row] > 0.1)
        out.ink[row, mine], out.light[row, mine] = 'lamplit', 0.86 - 0.12 * (row - FOOT)

    return out


def smoke_of(out, x, top, beat):
    for step in range(5):
        column = x + (0, 1, 1, 0, -1, -1)[(step + beat) % 6]
        if (step + beat) % 4 and top - 1 - step >= 0:
            out.light[top - 1 - step, column], out.ink[top - 1 - step, column] = 0.9 - 0.13 * step, 'iron'

    return out


def candles(group=OPEN, wide=34, runs=RUNS, seed=5):
    """Four frames of them burning, a thread of smoke on the one that has just gone out."""
    base = blank(wide, 27)
    put(base, stone(wide, 9, seed, base=0.54, wear=2), 'stone', 0, FOOT)
    chipped(base, (wide - 1, FOOT, 3), (0, 26, 2), seed=seed)
    sunlit(stained(base, 9, FOOT + 1, 7, seed), seed, 0.4)
    shouldered(base, wide - 9, 7, seed, deep=2, tufts=False)
    for each in group:
        candle(base, *each)

    wax_over(base, wide - 7, runs)
    lit = [(left + lean + thick // 2 - 1, top) for left, top, thick, lean, burns in group if burns]
    glowing_edge(base, lit)
    out_now = next((left + lean + 1, top) for left, top, _, lean, burns in group if not burns)

    return [burning(base, lit, out_now, beat) for beat in range(4)]


def burning(base, lit, out_now, beat):
    out = smoke_of(lay(blank(base.width, base.height), base), *out_now, beat)
    for i, (x, top) in enumerate(lit):
        lay(out, flame(WICKS[(beat + i) % 4]), x - 1, top - 5)

    return out


def step_candles():
    return candles(DARK, 30, ((4, 5), (9, 3), (14, 7), (20, 4)), 11)
