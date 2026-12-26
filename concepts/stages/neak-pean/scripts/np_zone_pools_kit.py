"""The tile kit `np-pools` under the road's painted stones (`np_zone_pools_stone`): the same laterite and
the same worn slab, cut into the cells the engine lays, for the half of a tile that a break or a neighbour
shows. `kit-` is the atlas, `mat-` its long runs, `fill-` the wall and `fringe-` what hangs under it.
"""
import numpy as np

from np_art import MISSION, graded, painting, pieces
from np_kit_shade_atlas import CELL, HALF, SCREEN, atlas, clear, mat
from np_layers_temple_kit import canvas, image, pixels
from np_pools_masonry import to_length
from np_pools_paint import art, brickwork, stonework, things


def framed(cell, sides):
    """The dark line round a wall's open sides."""
    out = cell.copy()
    for side, place in (('l', (slice(None), 0)), ('r', (slice(None), -1)), ('t', (0, slice(None))), ('b', (-1, slice(None)))):
        if side in sides:
            out[place] = (44, 30, 26, 255)

    return out


def topped(slab):
    """A top as the atlas asks for it: a clear row of cells to stand in, and the slab under it."""
    return np.concatenate([clear(CELL, slab.shape[1]), slab])


def kit():
    fill = pixels(brickwork(art('o-wall', None, 40, False)))
    slab = things('o-corners-right')[5]
    laid = pixels(stonework(slab))[:CELL]
    middle = pixels(stonework(to_length(things('o-kit')[1], SCREEN - 12), warm=True))[:, 6:-6]
    level = np.flatnonzero((middle[..., 3] == 255).all(axis=1))[0]
    run = np.concatenate([middle[level:level + CELL]] * 2, axis=1)[:, :SCREEN]
    one = pixels(stonework(things('o-corners-right')[6]))[:CELL]
    one = np.concatenate([one[:, :HALF], one[:, -HALF:]], axis=1)
    tops = {'run': run, 'left': laid[:, :CELL], 'right': laid[:, -CELL:], 'one': one}
    wall = fill[:CELL, :CELL]

    return {
        'tops': {name: topped(cells) for name, cells in tops.items()}, 'ledges': tops, 'treads': tops, 'fill': fill,
        'feet': {'run': framed(fill[112:128], 'b'), 'left': framed(wall, 'b'), 'right': framed(wall, 'b')},
        'sides': {'l': framed(fill[:128, :CELL], 'l'), 'r': framed(fill[:128, 40:40 + CELL], 'r')},
        'ends': {'tl': framed(wall, 'l'), 'tr': framed(wall, 'r'), 'bl': framed(clear(), 'l'), 'br': framed(clear(), 'r')},
        'inner': {at: wall for at in ('TL', 'TR', 'BL', 'BR')},
    }


def fringe():
    """The two short bunches of `creepers`, without the stones they were painted on."""
    hung = pieces(painting(str(MISSION / 'chatgpt/creepers.png'), width=400, colours=32), gap=2, smallest=30, rows=True)
    out = canvas(SCREEN).crop((0, 0, SCREEN, 29))
    for x, index in ((12, 0), (70, 5), (133, 0), (176, 5), (247, 5), (300, 0), (342, 5)):
        bunch = hung[index].crop((0, 12, hung[index].width, hung[index].height))
        out.alpha_composite(graded(bunch, multiply=(0.8, 0.78, 0.6), saturation=0.8), (x, 0))

    return out


def layers():
    parts = kit()

    return {'kit-np-pools': image(atlas(parts)), 'top-np-pools': image(mat(parts)), 'fill-np-pools': image(parts['fill']),
            'fringe-np-pools': fringe()}
