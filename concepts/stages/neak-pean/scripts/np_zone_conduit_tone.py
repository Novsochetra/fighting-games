"""How much of the day reaches the Conduit's stone, and what that makes of the painter's colours: the
laterite keeps its own reds where a beam or a flame falls, and is cooled and dimmed, never recoloured,
in the drain's jade shade. The light lies in hard steps, as it does in chatgpt/drain-wall.
"""
import numpy as np

from np_layers_temple_kit import noise
from np_zone_conduit_ground import FROM, TALL, TO

LEAN = 0.3
# where day comes in, (left and right at the screen's top, strength); all lean the same way. The stone is only
# paler there: the beams themselves are laid over it as light (np_zone_conduit_day.py)
SHAFTS = [((22, 98), 0.7), ((356, 404), 0.55), ((612, 686), 0.6), ((1034, 1096), 0.7)]
# flames: (offset, row, reach, strength), the lamp far in the drain under the landing last
FLAMES = [(158, 90, 84, 0.8), (966, 84, 60, 0.75), (74, 174, 24, 1.0)]
STEPS = 8
# (row of the scale, multiply, how much of its own colour it keeps)
SCALE = np.array([0, 0.3, 0.6, 1])
MULTIPLY = np.array([(0.42, 0.62, 0.68), (0.62, 0.8, 0.8), (0.86, 0.94, 0.86), (1.22, 1.24, 1.1)])
KEPT = np.array([0.42, 0.6, 0.8, 0.86])
# what light there is in the deepest joint
GLOOM = np.array((9, 34, 40), float)


def day():
    """0 to about 1, (row, offset - FROM): the beams' hard bands with a little thrown back, the flames."""
    rows, columns = np.mgrid[0:TALL, FROM:TO]
    out = np.zeros(rows.shape)
    for (left, right), strong in SHAFTS:
        at = columns - LEAN * rows
        spill = np.clip(1 - np.maximum(left - at, at - right) / 26, 0, 1) * 0.42
        out = np.maximum(out, strong * np.where((at >= left) & (at <= right), 1, spill))

    for x, y, reach, strong in FLAMES:
        ragged = noise(TO - FROM, 7, int(x)) * 0.2
        away = np.hypot(columns - x, (rows - y) * 1.15) / reach + ragged[None]
        out = np.maximum(out, strong * np.clip(1.15 - away, 0, 0.9))

    return out


def toned(pixels, light):
    """The painting in as much light as `light` says, a number or one for every pixel, 0 to 1."""
    share = np.clip(np.round(np.broadcast_to(light, pixels.shape[:2]) * STEPS) / STEPS, 0, 1)
    colour = pixels[..., :3].astype(float)
    grey = (colour @ (0.3, 0.59, 0.11))[..., None]
    kept = np.interp(share, SCALE, KEPT)[..., None]
    multiply = np.dstack([np.interp(share, SCALE, MULTIPLY[:, i]) for i in range(3)])
    colour = (grey + (colour - grey) * kept) * multiply
    colour += GLOOM * (1 - np.clip(colour / 120, 0, 1))
    out = np.dstack([np.clip(colour, 0, 255), pixels[..., 3]]).round().astype(np.uint8)
    out[pixels[..., 3] == 0] = 0

    return out
