"""The bund on the land side, that the cart has come to a stand on: a low bank behind the road, wet turf hanging
over both its ends (`rework/edge-turf`) and the dyke's own wall between them."""
import numpy as np
from PIL import Image

import np_zone_edge_turf as turf
from np_zone_edge_wall import at_world, wall

WIDE, TALL = 130, 38
# the row of the picture its turf lies on, and the wall's own row there
BACK, SOURCE = 19, 176


def bund():
    out = np.zeros((TALL, WIDE, 4), np.uint8)
    x = at_world(-154)
    out[BACK + 4:, 6:-6] = wall()[SOURCE:SOURCE + TALL - BACK - 4, x + 6:x + WIDE - 6]
    grass = turf.strip(turf.GREEN)[:, 40:40 + WIDE - 2 * turf.KEEP]
    turf.over(out, grass, turf.KEEP, BACK - turf.mat(grass, 0.95))
    for side, which, left in (('l', 3, 0), ('r', 5, None)):
        lock = turf.locks(side)[which]
        turf.over(out, lock, WIDE - lock.shape[1] if left is None else left, BACK - turf.mat(lock, 0.85))

    return Image.fromarray(out)


PICTURES = {'dress/ed-bund': bund}
