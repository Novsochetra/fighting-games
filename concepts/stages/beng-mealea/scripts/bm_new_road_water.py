"""Dark water at a road's foot, off finished screens with what they have in it upside down: three frames that go a
little along the ripple. Used by the zones' own scripts."""
import numpy as np

from bm_new_lake import RAGGED
from bm_new_sheet import picture, saved
from bm_new_water import RIPPLE

GAME = 'apps/web/games/steel-and-dust-2/assets/backdrops/beng-mealea'
ROWS, FRAMES = 12, 3


def still(lengths, end):
    water = np.zeros((ROWS, end - lengths[0][2], 3), int)
    for i, (screen, row, start, column) in enumerate(lengths):
        painted = picture(screen)[row:][:ROWS]
        stop = lengths[i + 1][2] if i + 1 < len(lengths) else end
        for y in range(ROWS):
            # one length runs into the one before it in streaks
            over = min(RAGGED[y % len(RAGGED)], column) if i else 0
            first, last = start - over, min(stop, start + painted.shape[1] - column)
            water[y, first - lengths[0][2] : last - lengths[0][2]] = painted[y, column - over : column + last - start]

    return water


def save_water(name, lengths, end):
    """[(finished screen, its first row of water, from this pixel of the zone on, the painted column there), ...]"""
    water = still(lengths, end)
    across = np.arange(water.shape[1])
    for index in range(FRAMES):
        frame = np.stack(
            [row[np.clip(across - RIPPLE[(y + 2 * index) % 7], 0, len(across) - 1)] for y, row in enumerate(water)]
        )
        saved(np.dstack([frame, np.full(frame.shape[:2], 255)]), f'{GAME}/fx/{name}-{index}.png')
