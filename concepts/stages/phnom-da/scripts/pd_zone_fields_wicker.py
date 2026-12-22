"""Split-cane baskets of the fields: a rim lashed round, a body of slanting weave, seen from the side."""
import numpy as np

from pd_kit_matter import noise, ramp
from pd_zone_fields_tools import INK, blank

CANE = ramp('#33291e', '#574530', '#7a6242', '#a08556', '#c4a86f', '#e2cb93')


def basket(width, height, waist=0.0, seed=5, pale=0.0):
    """A basket `width` across its rim, drawn in by `waist` of that at its foot, ink round it."""
    out = blank(width, height)
    wear = noise((32, 32), (4, 4), seed)
    for row in range(height):
        share = row / (height - 1)
        inset = round(width * waist / 2 * share ** 1.4) + (row > height - 2)
        for column in range(inset, width - inset):
            across = (column - inset) / max(1, width - 1 - 2 * inset)
            tone = 3.9 + pale - across * 2.2 + wear[row % 32, column % 32] * 0.5
            if row < 3:
                tone += (1.1, 0.3, -1.6)[row] - (column % 5 == 2) * 0.9
            else:
                tone += (0.7, -0.2, -1.1)[(column + (row // 2) * 2) % 3] - (row % 2) * 0.35
            edge = column in (inset, width - 1 - inset) or row == height - 1
            out[row, column] = (*(INK if edge else CANE[int(np.clip(round(tone), 0, 5))].astype(int)), 255)

    return out
