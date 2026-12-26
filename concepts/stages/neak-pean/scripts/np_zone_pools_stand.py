"""The Four Pools at the road's own depth, column for column (`PAD` more than the zone's offsets): the
giant, the first chapel, and the sanctuary and the horse in the central pool. The leaves over them are
`np_zone_pools_leaves`.
"""
import numpy as np

from np_layers_temple_kit import canvas, flipped, hazed, image, pixels, put
from np_settle import settled
from np_zone_pools_leaves import boughs
from np_zone_pools_stones import chapel, horse, temple
from np_zone_pools_trees_near import giant

PAD = 240
WIDE = 1152 + PAD + 40
# the first column of the chapel, clear of the giant's root on its left and of the silt on its right
CHAPEL = 84
# the offset of the sanctuary's door
TEMPLE = 836
# the column of its door in its picture, and the row its foot stands on, under the pool's own line
DOOR_IN, SHORE = 106, 150
AIR = (214, 208, 160)
# the camp's kerb is 64 wide from the offset 944 on, and the horse's plinth stands whole on it, side on, its
# head turned to the sanctuary; so much air is before it, and the shade it stands in, row by row from its foot
HORSE, HORSE_AIR, SHADE = 945, 0.12, (0.62, 0.8)


def seated(statue):
    """The statue with its weight on the kerb: the last rows of its plinth in their own shade."""
    values = pixels(statue).astype(float)
    for up, light in enumerate(SHADE, 1):
        values[-up, :, :3] *= light

    return image(values)


def across_the_water(shrine):
    """The sanctuary a few steps back, its lowest steps deepest in the pool's own mist."""
    values = pixels(settled(hazed(shrine, AIR, 0.21), 0.022)).astype(float)
    mist = np.clip((np.arange(len(values)) - len(values) + 26) / 26, 0, 1)[:, None, None] * 0.16
    values[..., :3] = values[..., :3] * (1 - mist) + np.array(AIR) * mist

    return image(values)


def layers():
    out = canvas(WIDE)
    boughs(out, PAD)
    put(out, giant(), PAD - 72, 162)
    put(out, settled(chapel()), PAD + CHAPEL, 122)
    shrine = across_the_water(temple())
    put(out, shrine, PAD + TEMPLE - DOOR_IN, SHORE)
    put(out, seated(settled(hazed(flipped(horse()), AIR, HORSE_AIR))), PAD + HORSE, 112)

    return {'pool-stand': out}
