"""The raiders' colours: sixteen each, the first the outline."""
import numpy as np

from bc_raider_cut import OUTLINE

DARK = 38
WEIGHTS = np.array([0.55, 0.77, 0.42])

SKIN = [(84, 36, 30), (140, 62, 44), (186, 92, 56), (224, 130, 80), (248, 172, 112)]

SAWYER = [
    OUTLINE, *SKIN,
    # krama
    (168, 40, 36), (224, 76, 56),
    # vest and wraps, light to shade
    (222, 204, 164), (164, 148, 114), (108, 98, 78),
    # trousers
    (80, 72, 60), (52, 46, 44),
    # saw blade
    (232, 236, 240), (142, 146, 160),
    # wood of the handles
    (150, 92, 48),
]

CRATER = [
    OUTLINE, *SKIN,
    (176, 42, 40), (228, 86, 66),
    # vest
    (132, 80, 40), (86, 50, 30),
    # sash, hook steel
    (206, 208, 214), (130, 132, 146),
    # trousers
    (52, 46, 58),
    # crate planks, light to shade, and straw
    (204, 140, 76), (156, 98, 52), (240, 210, 120),
]


class Inks:
    """`colours` are the inks; a painted pixel goes to the nearest. `loud` lets a small ink that
    matters (a blade's light, an eye) win a mixed cell."""

    def __init__(self, table, loud=None):
        self.colours = np.array(table, float)
        self.dark = self.colours @ (0.299, 0.587, 0.114) < DARK
        self.loud = np.ones(len(table))
        for place, weight in (loud or {}).items():
            self.loud[place] = weight

    def of(self, rgb):
        flat = rgb.reshape(-1, 3).astype(float)
        away = ((flat[:, None] - self.colours[None]) * WEIGHTS)

        return (away**2).sum(-1).argmin(-1).reshape(rgb.shape[:-1])
