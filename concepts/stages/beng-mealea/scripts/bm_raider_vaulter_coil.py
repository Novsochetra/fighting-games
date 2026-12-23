"""The coil of rope on the Pole Vaulter's back, seen from its edge: three turns side by side, each with its twist."""
import numpy as np

from bm_raider_inks import CLEAR
from bm_raider_vaulter_stage import STAGE

# from its outer turn in: what each pixel across it is, the dark between two turns with them
TURNS = ('straw', 'cloth', 'cloth_dark', 'cloth', 'cloth_shade', 'cloth_dark', 'cloth_shade')
WIDE = 6


def coil(*bend):
    """Through the places of `bend`, its outer side on the left as one goes along it."""
    x, y = STAGE.spots()
    near, off, along, gone = (np.full(x.shape, start) for start in (np.inf, 0.0, 0.0, 0.0))
    for start, end in zip(bend, bend[1:]):
        way = np.subtract(end, start)
        long = np.hypot(*way)
        part = np.clip(((x - start[0]) * way[0] + (y - start[1]) * way[1]) / long**2, 0, 1)
        away = np.hypot(x - start[0] - part * way[0], y - start[1] - part * way[1])
        side = np.sign(way[0] * (y - start[1]) - way[1] * (x - start[0]))
        closer = away < near
        near, off, along = np.where(closer, away, near), np.where(closer, away * side, off), np.where(closer, gone + part * long, along)
        gone = gone + long

    # each turn is wound under the next at both ends, so the coil narrows there
    ends = np.minimum(along, gone - along)
    turn = np.clip(np.floor(WIDE / 2 - off), 0, len(TURNS) - 1).astype(int)
    solid = (near <= WIDE / 2) & (off <= np.minimum(ends + 1.2, WIDE / 2)) & (near <= ends + 2)
    inks = np.array([STAGE.inks.at[name] for name in TURNS])
    twist = (np.floor(along + turn) % 4 == 0) & np.isin(turn, (0, 1, 3))
    out = np.where(twist, STAGE.inks.at['cloth_shade'], inks[turn])

    return np.where(solid, out, CLEAR)
