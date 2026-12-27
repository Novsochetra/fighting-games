"""The red earth of the road's west (`road/painted-way`, `road/painted-low-way`), made as that before the statue: painted earth of the
walls' scenes in depths, no stretch of it twice in sight, under the same trodden crust.

    ~/flux3-env/bin/python pk_road_painted_ground.py
"""
import numpy as np

from pk_road_painted_earth import CRUST, HOLLOW, LUMP, NEAR, SOFT, SOFT_AT, THROUGH, UNDER, depth
from pk_road_painted_stones import toned
from pk_wall_painted_cut import LUMA, cut, flip, lay_on, solid
from pk_wall_painted_edges import edged
from pk_wall_painted_save import save
from pk_wall_painted_sky import joined
from pk_wall_painted_stones import grown
from pk_wall_painted_tones import stone
from pk_wall_painted_walls import EARTH

# each: its depths, the upper first, as in `pk_road_painted_earth`, and how many rows two of them share; its stones: the number,
# the column, the row and the shade it lies in; the first column of its crust in the painted one, and how many rows it has
WAYS = {
    'painted-way': ((('gate-scene', 20, 194, 330, 212, False), ('wall-scene-left', 58, 199, 368, 216, True)), 3,
                    ((20, 62, 14, 0.84), (65, 141, 21, 0.8), (38, 203, 12, 0.92), (67, 252, 22, 0.84)), 40, 32),
    'painted-low-way': ((('wall-scene-d', 214, 194, 366, 208, True), ('gate-scene', 200, 199, 352, 213, True)), 3,
                        ((46, 21, 12, 0.9), (52, 106, 14, 0.84)), 0, 24),
}
WIDTHS = {'painted-way': 306, 'painted-low-way': 150}


def crust(first, wide):
    left, _, past, _ = CRUST
    piece = toned(cut('road-temple', CRUST), SOFT, SOFT_AT)
    there_and_back = np.concatenate([piece, flip(piece)], 1)

    return there_and_back[:, (first + np.arange(wide)) % (2 * (past - left))]


def with_stones(on, stones):
    """Each stone lies in the dark of its own hollow."""
    for number, column, row, shade in stones:
        piece = np.pad(edged(stone(number)), ((1, 1), (1, 1), (0, 0)))
        piece[..., :3] *= shade
        piece[grown(solid(piece), 1) & ~solid(piece)] = (*EARTH[0], 255)
        lay_on(on, piece, column - 1, row - 1)

    return on


def way(name):
    depths, shared, stones, first, high = WAYS[name]
    on, *others = (depth(*one) for one in depths)
    for lower in others:
        on = joined(on.swapaxes(0, 1), lower.swapaxes(0, 1), shared).swapaxes(0, 1)
    on = with_stones(on[:high, :WIDTHS[name]], stones)
    on[..., :3] *= UNDER
    on[:len(NEAR), :, :3] *= np.array(NEAR)[:, None, None]

    trodden = crust(first, on.shape[1])
    light = on[THROUGH, :, :3] @ LUMA
    broken = (light < HOLLOW) | (light > LUMP)
    trodden[0] = np.where(broken[:, None], trodden[1], trodden[0])
    on[:len(trodden)] = trodden
    on[THROUGH, :, :3] *= np.minimum(1, LUMP / np.maximum(light, 1))[:, None]

    return on


if __name__ == '__main__':
    for name in WAYS:
        save(name, way(name), 40, 'road')
