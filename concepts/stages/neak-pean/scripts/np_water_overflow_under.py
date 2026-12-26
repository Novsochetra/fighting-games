"""What the well's overflow (np_water_overflow.py) does in and on the lake it falls into."""
import numpy as np
from PIL import Image

from np_spray import tinted
from np_water_falls import ISLAND, inked, stream
from np_water_join import placed, turned
from np_water_pieces import low_foam

SIZE = (184, 124)
# rows of the picture: the drum's rim and the lake before the arches; its columns: the drum's face
RIM, LAKE = 44, 76
FACE = (8, 136)
# the bundles of a fall that cover it, a little over its two sides
SHEET = [('broad-a', 0, 0), ('broad-b', 31, 21), ('middle-b', 60, 44), ('broad-a', 72, 50, True),
         ('broad-b', 103, 9, True)]
# for each look, how many rows deep the fall is driven under and how much of it is seen
PLUMES = {4: (16, 0.55), 5: (30, 0.6), 6: (34, 0.5), 7: (34, 0.35), 8: (30, 0.24), 9: (24, 0.15)}


def plume(out, look):
    """What the fall drives under the lake: the same water, dim, in tongues that reach down unevenly and
    thin out. It stands before the drum's foot as that closes."""
    deep, alpha = PLUMES[look]
    driven = stream((FACE[1] - FACE[0] + 4, deep), SHEET, look * 14)
    under = placed(inked(driven, ISLAND), SIZE, (FACE[0] - 2, LAKE + 1))
    pixels = np.asarray(tinted(under, (0.42, 0.72, 0.8), alpha=alpha)).copy()

    along = np.arange(SIZE[0])
    reach = deep * (0.66 + 0.2 * np.sin(along * 0.21 + 1) + 0.14 * np.sin(along * 0.67))
    reach *= np.clip(np.minimum(along - FACE[0] + 6, FACE[1] + 6 - along) / 16, 0.12, 1)
    down = np.arange(SIZE[1])[:, None] - LAKE
    left = np.clip(1.25 - down / np.maximum(reach, 1), 0, 1)
    pixels[..., 3] = np.round(pixels[..., 3] * np.round(left * 5) / 5)
    pixels[pixels[..., 3] == 0] = 0

    out.alpha_composite(Image.fromarray(pixels.astype(np.uint8)))


def spread(out, look, alpha):
    """Foam that goes out over the lake from under the fall."""
    low = low_foam()[1]
    for i, piece in enumerate((low, turned(low), low)):
        left = 46 + (i - 1) * (30 + look * 3) - 30
        foam = tinted(inked(piece, ISLAND), alpha=alpha)
        out.alpha_composite(placed(foam, SIZE, (left, LAKE + 2 + i * 4 % 9 - foam.height // 2)))
