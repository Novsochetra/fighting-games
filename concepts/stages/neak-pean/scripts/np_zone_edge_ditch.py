"""What stands before the land's end and the first of the lake: one fern on its lump of laterite."""
from np_zone_edge_front import thing
from np_zone_edge_kit import blank, lay

# its left edge, a column of the layer, and how many rows of it show over the screen's foot
FERN, SHOWN = 260, 37


def ditch(width=1500):
    """The layer that moves as good as with the road, over its foot."""
    return lay(blank(width), thing('fern'), FERN, 216 - SHOWN + thing('fern').height)
