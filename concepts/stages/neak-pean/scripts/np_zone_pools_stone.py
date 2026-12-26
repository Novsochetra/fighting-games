"""The road of the Four Pools as whole painted stones, one picture laid over its tiles: laterite in the
zone's own rows, worn sandstone kerbs, corner stacks at every wall that ends in a pool, slabs on the
steps and rough footings under the beds. Rises and offsets are the ground's own (specs, `pools-ground`).
"""
import numpy as np

from np_fit import folded
from np_layers_temple_kit import canvas, image, pixels
from np_pools_masonry import LEFT, WIDE, ending_at, field, row_of, set_at, to_length
from np_pools_paint import art, brickwork, settled, stonework, things
from np_zone_pools_trees_near import fig


def left_stack(index):
    return stonework(things('o-corners')[index])


def right_stack(index):
    return stonework(things('o-corners-right')[index])


def broken(index, first):
    """A ruined length of wall from its row `first` down: its own coping is left out."""
    piece = left_stack(index)

    return piece.crop((0, first, piece.width, piece.height))


def sound_part(stack, first, last):
    """The part of a stack that still stands, without the stones that fell off it."""
    return stack.crop((first, 0, last, stack.height))


def kerb(index):
    return stonework(things('o-kit')[index], warm=True)


def thin_kerb(index, first, wide):
    """A length of one of the four low kerbs, from its column `first` on."""
    piece = stonework(things('o-kerb')[index], warm=True)

    return piece.crop((first, 0, first + wide, piece.height))


def slab(wide=30):
    return right_stack(6 if wide <= 30 else 5)


def wall(name):
    return brickwork(art(name, None, 40, False))


# the rows of the slot in the weir's picture, each row's ends, its dark, and what the water leaves of the stones' light
SLOT, SLOT_ENDS, IN_THE_SLOT, WET = slice(8, 12), ((4, 24), (3, 25), (3, 24), (5, 23)), (26, 22, 18), (0.56, 0.66, 0.62)
# how far the road's stones are quieted, and how much of the shade's air lies on the wall behind the crew's
# fight, between these offsets; the fig's roots take it from this row of its picture down
QUIET = 0.18
BEHIND_THE_FIGHT, HAZE, HAZY, FIG_ROOTS = (356, 450), (116, 112, 86), 0.42, 92
# the garden's own corner stands before the causeway's paler wall, and over the seam of the two zones,
# past which each lays its own pieces: the part before the seam goes with the causeway's end
CORNER = -164


# the row of its picture the lake stands at, and the water's own dark over what is under it
DROWNED, LAKE_DARK, SUNK = 36, (38, 70, 68), 0.66


def corner():
    return left_stack(2)


def way_corner():
    """The part before the seam, its foot as deep in the lake as the stones of the causeway beside it."""
    values = pixels(settled(corner(), QUIET).crop((0, 0, LEFT - CORNER, 80)))
    share = np.clip((np.arange(len(values)) - DROWNED + 2) / 3, 0, 1)[:, None, None] * SUNK
    values[..., :3] = values[..., :3] * (1 - share) + np.array(LAKE_DARK) * share

    return folded(image(values), 32)


def lane(out):
    """Down from the causeway into the giant's hollow, up again to the first chapel and the first pool."""
    field(out, wall('o-wall'), [(-152, -128, 48), (-128, -112, 40), (-112, -96, 32), (-96, -32, 24), (-32, -16, 32), (-16, 0, 40), (0, 48, 48), (48, 64, 56),
                                (64, 192, 64), (192, 208, 40)], (128, 30))
    set_at(out, thin_kerb(2, 60, 66), -97, row_of(24))
    ending_at(out, slab(), -96, row_of(32))
    ending_at(out, slab(), -112, row_of(40))
    set_at(out, corner(), CORNER, row_of(48))
    set_at(out, broken(8, 11), -92, 168)
    for offset, rise in ((-32, 32), (-16, 40)):
        set_at(out, slab(), offset, row_of(rise))

    set_at(out, slab(56), 0, row_of(48))
    set_at(out, slab(), 48, row_of(56))
    ending_at(out, right_stack(1), 208, row_of(40))
    set_at(out, thin_kerb(0, 0, 108), 64, row_of(64))
    ending_at(out, right_stack(2), 192, row_of(64))


def dividing_wall(out):
    field(out, wall('o-wall'), [(352, 368, 24), (368, 400, 72), (400, 448, 96)], (60, 120))
    set_at(out, left_stack(0), 352, row_of(24))
    set_at(out, left_stack(3), 368, row_of(72))
    ending_at(out, right_stack(3), 448, row_of(96))


def chapel_wall(out):
    field(out, wall('o-wall'), [(608, 640, 16), (640, 656, 40), (656, 720, 64), (720, 736, 32)], (20, 70))
    # its worn end stands a few columns out, so that the emptied pool's water ends against stone
    set_at(out, slab(56), 604, row_of(16))
    # no two steps of one stair with the same stones
    ending_at(out, sound_part(right_stack(4), 51, 73), 736, row_of(32))
    set_at(out, sound_part(left_stack(7), 0, 20), 640, row_of(40))
    ending_at(out, right_stack(2), 720, row_of(64))
    set_at(out, left_stack(2), 656, row_of(64))
    set_at(out, broken(6, 32), 647, 170)


def camp(out):
    field(out, wall('o-wall-b'), [(912, 928, 32), (928, 944, 56), (944, 1008, 72), (1008, 1152, 64)], (0, 10))
    set_at(out, to_length(kerb(0), 200), 1000, row_of(64))
    set_at(out, sound_part(kerb(4), 0, 40), 912, row_of(32))
    set_at(out, left_stack(4), 928, row_of(56))

    ending_at(out, right_stack(2), 1008, row_of(72))
    set_at(out, left_stack(3), 944, row_of(72))


def footings(out):
    """Rough foundation stones under the three beds, a hand's breadth of them over the bed's line."""
    rocks = stonework(things('o-full')[1])
    for offset, wide, first in ((204, 152, 0), (444, 168, 150), (732, 184, 60)):
        whole = rocks.crop((first, 0, rocks.width, rocks.height)) if first else rocks
        set_at(out, to_length(whole, wide), offset, 181)


def hazed(picture, share):
    """A wall raiders of its own colours fight before: so much of the shade's air over it, row by row."""
    values = pixels(picture)
    values[..., :3] = values[..., :3] * (1 - share[..., None]) + np.array(HAZE) * share[..., None]

    return image(values)


def quiet_ground(out):
    """The dividing wall under the fig, from its upper courses down, softer than the road to both sides."""
    rows, columns = np.indices((out.height, out.width))
    (first, last), top = BEHIND_THE_FIGHT, 84
    beside = np.minimum(columns + LEFT - first, last - columns - LEFT) / 14

    return hazed(out, np.clip(beside, 0, 1) * np.clip((rows - top) / 16, 0, 1) * HAZY)


def roots():
    """The fig whole and sharp, its lowest roots on that wall a little softer."""
    whole = fig()
    rows = np.indices((whole.height, whole.width))[0]

    return hazed(whole, np.clip((rows - FIG_ROOTS) / 40, 0, 1) * HAZY * 0.6)


def weir():
    """The way in's weir: a slot under its cap stone that the water comes out of, and the stones it runs over
    wet and dark, the wettest beside the water."""
    values = pixels(settled(left_stack(9), QUIET))
    rows, columns = np.indices(values.shape[:2])
    wet = np.clip((rows - SLOT.stop + 1) / 3, 0, 1) * np.clip((15 - np.abs(columns - 14)) / 5, 0, 1)
    values[..., :3] = values[..., :3] * (1 - wet[..., None] * (1 - np.array(WET)))
    for depth, (left, right) in enumerate(SLOT_ENDS):
        part = values[SLOT.start + depth, left:right]
        part[:, :3] = part[:, :3] * 0.12 + np.array(IN_THE_SLOT) * (0.8 + depth * 0.1)

    return image(values)


def layers():
    out = canvas(WIDE)
    footings(out)
    for part in (lane, dividing_wall, chapel_wall, camp):
        part(out)

    out = quiet_ground(out)

    return {'dress/pool-stone': settled(out, QUIET, 96), 'dress/pool-fig': settled(roots(), 0.16, 24), 'dress/pool-weir': weir(),
            'dress/pool-way-corner': way_corner()}
