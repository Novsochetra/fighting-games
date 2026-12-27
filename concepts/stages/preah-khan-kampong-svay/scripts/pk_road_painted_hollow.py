"""The hollow under the bridge's left half, as it is painted in `road-bridge`: its closed back wall in warm shade and the stone ledge
with its candles, whose painted flames are taken off, as the game lays living ones there."""
import numpy as np

from pk_road_painted_own import own
from pk_road_painted_stones import toned
from pk_wall_painted_cut import LUMA

SHEET, BOX = 'road-bridge', (0, 143, 106, 212)
# rows of the box that go, so that the ledge is higher over the lower floor
GONE = slice(19, 22)
# the back wall's stones, dark to light, by the light of the painted ones: warm, but so dim that a raider in brown stands before it
SHADE = ((26, 20, 18), (40, 29, 23), (55, 38, 28), (67, 46, 32), (78, 54, 37), (92, 64, 43), (110, 77, 50))
SHADE_AT = (16, 25, 33, 42, 54, 70, 96)
# the ledge after those rows are gone, its first row to past its last and its columns, and its tones
LEDGE, LEDGE_COLUMNS = slice(35, 42), slice(2, 67)
STONE = ((48, 33, 25), (92, 61, 39), (128, 88, 56), (154, 110, 70), (188, 142, 94), (222, 178, 122))
STONE_AT = (36, 58, 76, 92, 116, 150)
# the wax: its rows, so light at the least, and how much more green than a stone it has; its tones by its light
WAX_ROWS, WAX_LIGHT, WAX_GREEN = slice(29, 39), 78, 0.6
WAX, WAX_AT = ((122, 86, 54), (186, 142, 90), (224, 188, 130), (242, 216, 166)), (80, 128, 176, 214)
# the rows of the painted flames, and how far over them their stone is bare
FLAMES, OVER = slice(24, 29), 5
# the painted steps, which the game has further left: the wall goes on there, with its own first course over again, and past that turned
# over, what stands beside them
STEPS, ABOVE = (slice(50, 66), slice(0, 60)), (slice(1, 17), slice(0, 60))
END, BESIDE = (slice(50, None), slice(60, 74)), (slice(50, None), slice(87, 73, -1))


def hollow():
    x0, y0, x1, y1 = BOX
    art = np.delete(own(SHEET)[y0:y1, x0:x1], GONE, 0)
    piece = np.dstack([art, np.full(art.shape[:2], 255.0)])
    out = toned(piece, SHADE, SHADE_AT)
    ledge = np.zeros(art.shape[:2], bool)
    ledge[LEDGE, LEDGE_COLUMNS] = art[LEDGE, LEDGE_COLUMNS] @ LUMA > STONE_AT[0]
    out[ledge] = toned(piece, STONE, STONE_AT)[ledge]

    wax = np.zeros_like(ledge)
    lit = art[WAX_ROWS]
    wax[WAX_ROWS] = (lit @ LUMA > WAX_LIGHT) & (lit[..., 1] > WAX_GREEN * lit[..., 0])
    out[wax] = toned(piece, WAX, WAX_AT)[wax]
    out[FLAMES, LEDGE_COLUMNS] = out[FLAMES.start - OVER:FLAMES.stop - OVER, LEDGE_COLUMNS]
    out[END] = out[BESIDE]
    out[STEPS] = out[ABOVE]

    return out
