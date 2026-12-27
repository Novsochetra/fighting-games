"""How water is flung up on this road, for `pk_fx_splash.py`, a pixel to a world pixel: a jet is the arc of all that left one spot
at one speed, thick where it leaves and coming apart into drops at its head, so a crown of them is never twice the same.
"""
from dataclasses import dataclass

import numpy as np

from pk_fx_lib import inks, picture

WATER = inks('35595a', '6f9488', 'a9c2ad', 'f6e2c0')
BODY, PALE, FOAM = 1, 2, 3
FALLS = 1.05


@dataclass(frozen=True)
class Jet:
    """Where it leaves the water, its speed across and up, when it starts, for how long it is fed, and how thick it is."""
    x: float
    across: float
    up: float
    starts: float = 0
    lasts: float = 3
    thick: float = 3
    y: float = 0


class Water:
    """A cell of water, -1 where there is none, over a surface."""

    def __init__(self, size, surface):
        self.cell, self.surface = np.full((size[1], size[0]), -1), surface

    def dot(self, x, y, tone):
        row, column = int(round(y)), int(round(x))
        if 0 <= row <= self.surface + 4 and 0 <= column < self.cell.shape[1] and tone > self.cell[row, column]:
            self.cell[row, column] = tone

    def jet(self, jet, time):
        """Everything that left it since it began and has not come down: a tongue rooted in the water, drops at its head."""
        oldest, newest = time - jet.starts, max(0, time - jet.starts - jet.lasts)
        for since in np.arange(newest, max(newest, oldest), 0.06):
            high = jet.up * since - FALLS * since ** 2 / 2
            if high < 0:
                break

            head = (since - newest) / max(oldest - newest, 0.5)
            thick = jet.thick * (1 - head) if newest == 0 else 0
            x, y = jet.x + jet.across * since, self.surface + jet.y - high
            if thick < 0.8:
                # its head has come apart
                if int(since * 9 + jet.x) % 5 < 2:
                    self.dot(x, y, FOAM if head > 0.3 else PALE)
                continue

            for aside in range(round(thick + 0.3)):
                self.dot(x - aside, y, FOAM if aside == 0 else PALE if aside == 1 else BODY)

    def picture(self):
        return picture(WATER[np.maximum(self.cell, 0)], (self.cell >= 0) * 255)
