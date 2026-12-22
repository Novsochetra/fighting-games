"""Two sugar palms on the far side of the old moat, leaning away from each other, one half as tall again as the other, so the
bank's group is not the islet's three over again. Each is put together from the painted group: the sunlit half of
one crown and the shaded half of another. Called by sp_layers_west_raft.py.
"""
import numpy as np
from PIL import Image

from sp_layers_west_kit import image, rgba

# in the painted group: the left palm's middle and the right one's, the row of their crowns' hearts and of their feet
LIT, SHADED, FOOT = (20, 40), (56, 38), 110
HALF, OVER = 20, 17


def lone(group):
    """one palm by itself, its middle on column HALF"""
    values = rgba(group)
    tall = FOOT - LIT[1] + OVER
    out = np.zeros((tall, HALF * 2, 4))
    left = values[LIT[1] - OVER:FOOT, :LIT[0] + 1]
    out[:left.shape[0], HALF - LIT[0]:HALF + 1] = left

    right = values[SHADED[1] - OVER:FOOT, SHADED[0] + 1:SHADED[0] + HALF]
    crown = OVER + 27
    out[:crown, HALF + 1:HALF + 1 + right.shape[1]] = right[:crown]
    # its trunk is all of the left one's
    out[crown:, HALF + 1:HALF + 4] = values[LIT[1] - OVER + crown:FOOT, LIT[0] + 1:LIT[0] + 4]
    # what the next palm's crown left beside its trunk
    out[crown:, :HALF - 4] = 0

    # nor any of its leaves over the crown's own round
    rows, columns = np.mgrid[0:OVER, 0:HALF * 2]
    edge = 1 + 0.13 * np.sin(np.arctan2(OVER - rows, columns - HALF) * 11)
    out[:OVER][np.hypot((columns - HALF) / 17, (rows - OVER) / 16) > edge] = 0

    return out


def grown(palm, rows, lean):
    """as tall as `rows`, its trunk cut or drawn out, its head `lean` columns over its foot"""
    crown = OVER + 27
    trunk = palm[crown:]
    picks = np.linspace(0, len(trunk) - 1, rows - crown).astype(int)
    whole = np.concatenate([palm[:crown], trunk[picks]])
    wide = whole.shape[1] + abs(lean)
    out = np.zeros((rows, wide, 4))
    for y in range(rows):
        up = max(0, rows - max(y, crown - 6)) / rows
        shift = round(lean * up ** 1.6) + max(0, -lean)
        out[y, shift:shift + whole.shape[1]] = whole[y]

    return image(out)


def pair(group):
    palm = lone(group)
    tall, short = grown(palm, 112, -9), grown(palm, 76, 8)
    out = Image.new('RGBA', (76, 112))
    out.alpha_composite(short, (28, 112 - short.height))
    out.alpha_composite(tall, (0, 0))

    return out
