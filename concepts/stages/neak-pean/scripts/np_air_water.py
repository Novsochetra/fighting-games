"""The ring a leaping fish leaves on Neak Pean's water. What falls and splashes there is painted
(np_water_pieces.py)."""
import numpy as np

from np_air_tools import picture

WHITE = (246, 253, 246)
PALE = (198, 238, 228)


def ring(frame):
    """A ring opening on the water, seen nearly edge on."""
    out = np.zeros((5, 29, 4))
    reach, fade = 4 + frame * 3.2, 235 - frame * 50
    for i in range(96):
        turn = i / 96 * 2 * np.pi
        x, y = int(round(14 + reach * np.cos(turn))), int(round(2 + min(2, 1 + frame) * np.sin(turn)))
        out[y, x] = (*(WHITE if y >= 2 else PALE), fade if y >= 2 else fade * 0.6)

    return picture(out[..., :3], out[..., 3].astype(float))


def build():
    return {f'air-ring-{frame}': ring(frame) for frame in range(4)}
