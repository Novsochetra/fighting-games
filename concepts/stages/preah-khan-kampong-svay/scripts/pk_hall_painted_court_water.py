"""The still water of the flooded court far behind the Fallen Galleries."""
import numpy as np

from pk_hall_painted_open_sky import FAR
from pk_hall_painted_sky import between
from pk_wall_painted_cut import LUMA, painting

# the sun's way on the water in the gap of the pillars: the rows and columns of `gal-far` it is from, turned over, its first
# column here, and how gold its strokes are
PATH, PATH_COLUMNS, PATH_AT, GOLD = (195, 213), (281, 211), 214, (206, 122, 50)
# the water row by row: its own tone at these rows, its strokes, how much of them is left
ROWS, WATER, STROKES = (113, 140, 154), ((106, 69, 54), (102, 66, 53), (99, 65, 52)), (160, 90, 54)
# nearer than that it is darker step by step, as it is in `gal-scene`, down to the tone the near water begins in: from these rows on
STEPS = ((154, (94, 62, 50)), (163, (87, 58, 47)), (172, (80, 53, 43)), (181, (73, 49, 40)), (189, (66, 44, 36)))
STROKE = 0.72


def strokes(art, columns=slice(None)):
    """How far every pixel of the painted water is from the still tone of its row to a stroke of light, and how gold it is."""
    light = art @ LUMA
    dark = np.percentile(light[:, columns], 25, axis=1, keepdims=True)

    gold = np.clip((art[..., 0] - art[..., 2] - 110) / 60, 0, 1)

    return np.stack([np.clip((light - dark) / (105 - dark), -0.1, 1.1), gold], 2)


def water(art, shore, lower=0, stroke=STROKE):
    """The court's water from this row down. The strokes stay where they are painted, on the tones of the water of `gal-scene`;
    in the gap the sun's own. `lower`: so many rows lower the four darker tones begin."""
    share = strokes(art)
    path = strokes(painting(FAR)[slice(*PATH)], slice(*PATH_COLUMNS[::-1]))[:, PATH_COLUMNS[0]:PATH_COLUMNS[1]:-1]
    share[shore:shore + len(path), PATH_AT:PATH_AT + path.shape[1]] = path
    base = np.stack([np.interp(np.arange(len(art)), ROWS, channel) for channel in zip(*WATER)], 1)[:, None]
    for at, (row, tone) in enumerate(STEPS):
        base[row + lower * (at > 0):] = tone

    return (base + (between(STROKES, GOLD, share[..., 1]) - base) * share[..., :1] * stroke)[shore:]
