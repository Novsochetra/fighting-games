"""What of the court stands clear of the high water, in the one dark tone of the Yeak's last move: the
game lays it over the road at half that move's dimming, so the tower does not stay in full light under
a sky gone dark (`roadDusk` in the zone's scene). Two pixels to a pixel of the scene, as the tower."""
import numpy as np
from PIL import Image

from pd_art import BACKDROPS, GAME

# the Yeak's `dim` in src/art/boss-colors.js
DIM = (26, 19, 10)
WIDTH, HEIGHT = 768, 300
# [picture, the court's offset of its left, the screen's row of its top]
PIECES = (('dress/court-shears-0', -4, 48), ('ride/stage', 7, 92), ('dress/court-kerb-head', 108, 120), ('dress/court-kerb-step', 92, 136))
# where the ground is over that water: from, to, the row it is walked on
GROUND = ((92, 108, 136), (108, 140, 120), (268, 284, 144), (284, 384, 136))
DOOR, DOOR_AT = GAME / 'sprites/props/doors/phnom-da.png', (536, 44)


def solid(picture):
    return np.asarray(picture.convert('RGBA'))[..., 3] > 127


def laid(mask, shape, at):
    left, top = at
    rows, columns = np.nonzero(shape)
    rows, columns = rows + top, columns + left
    seen = (rows >= 0) & (rows < HEIGHT) & (columns >= 0) & (columns < WIDTH)
    mask[rows[seen], columns[seen]] = True


def road_dusk():
    mask = np.zeros((HEIGHT, WIDTH), bool)
    laid(mask, solid(Image.open(DOOR)), DOOR_AT)
    for name, x, y in PIECES:
        shape = solid(Image.open(BACKDROPS / f'{name}.png'))
        laid(mask, shape.repeat(2, axis=0).repeat(2, axis=1), (x * 2, y * 2))
    for left, right, row in GROUND:
        mask[row * 2:, left * 2:right * 2] = True

    out = np.zeros((HEIGHT, WIDTH, 4), np.uint8)
    out[mask] = (*DIM, 255)

    return Image.fromarray(out)
