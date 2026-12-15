"""A kit's block parts given their edges (`at_edges.py`), and the pieces for 8 px steps:

- `riserL` / `riserR`: the first course of a column 8 px higher than its neighbour: the rounded,
  grass-wrapped corner and the outlined side in its upper 8 rows, plain top course below;
- `halfL` / `halfM` / `halfR` / `halfOne`: a free tread or ledge 8 px tall, painted in the cell's
  upper 8 rows, rounded at both ends.
"""
import numpy as np

from at_edges import CELL, bottom_corner, filleted, footed, sided, top_corner
from at_pieces import cycled

HALF = CELL // 2
# the drips' extra length under the mat on a full corner, and on an 8 px riser (they end in it)
DRIPS = (4, 6)


def grass_of(tops, mat):
    pixels = np.concatenate([top[:mat].reshape(-1, 4) for top in tops])
    pixels = pixels[pixels[:, 3] > 0]
    order = np.argsort(pixels[:, :3].astype(int).sum(axis=1))

    return tuple(pixels[order[int(len(order) * share)]].copy() for share in (0.08, 0.5, 0.88))


def look_of(parts, outline, mat, edge=None):
    # a kit's own edge may darken its outline further (`outline` of the edge, a factor)
    if edge and 'outline' in edge:
        outline = outline.copy()
        outline[:3] = np.clip(outline[:3] * edge['outline'], 0, 255).astype(np.uint8)

    return {'outline': outline, 'grass': grass_of(parts['t'], mat), 'mat': mat, 'edge': edge}


def riser_drips(look):
    # an 8 px riser keeps at least 2 rows of outlined, rimmed face under its grass
    longest = max(0, HALF - 3 - look['mat'])

    return (0, longest)


def edged(parts, look):
    out = dict(parts)
    out['tl'] = top_corner(parts['tl'], 'left', look, DRIPS)
    out['tr'] = top_corner(parts['tr'], 'right', look, DRIPS)
    out['l'] = [sided(cell, 'left', look) for cell in parts['l']]
    out['r'] = [sided(cell, 'right', look) for cell in parts['r']]
    out['b'] = [footed(cell, look['outline']) for cell in parts['b']]
    out['bl'] = bottom_corner(parts['bl'], 'left', look)
    out['br'] = bottom_corner(parts['br'], 'right', look)
    trim = (look.get('edge') or {}).get('trim', 2)
    out['lipL'] = trimmed(parts['lipL'], 'left', trim)
    out['lipR'] = trimmed(parts['lipR'], 'right', trim)

    return out


def trimmed(lip, side, width):
    # the blades over a rounded corner start where its round does (a kit with big tufts, further in)
    out = lip.copy()
    columns = slice(0, width) if side == 'left' else slice(CELL - width, CELL)
    out[:, columns] = 0

    return out


def risers(parts, look):
    drips = None if (look.get('edge') or {}).get('bare_risers') else riser_drips(look)
    tops = cycled(parts['t'], 4)
    left = [top_corner(top, 'left', look, drips, seed) for seed, top in enumerate(tops[:2])]
    right = [top_corner(top, 'right', look, drips, seed) for seed, top in enumerate(tops[2:])]

    return {
        'riserL': [stacked(corner, top) for corner, top in zip(left, tops)],
        'riserR': [stacked(corner, top) for corner, top in zip(right, tops[2:])],
    }


def stacked(upper, lower):
    out = lower.copy()
    out[:HALF] = upper[:HALF]

    return out


def tread(upper, lower, rows):
    # an 8 px tread: the top's first `rows` rows over the foot's last 8 - rows, then nothing
    out = np.zeros_like(upper)
    out[:rows] = upper[:rows]
    out[rows:HALF] = lower[CELL - (HALF - rows):]

    return out


def treads(parts, look):
    rows = min(look['mat'], HALF - 3)
    tops, bottoms = cycled(parts['t'], 4), cycled(parts['b'], 4)
    drips = (0, 0)
    left = tread(top_corner(tops[0], 'left', look, drips), bottom_corner(bottoms[0], 'left', look), rows)
    right = tread(top_corner(tops[1], 'right', look, drips), bottom_corner(bottoms[1], 'right', look), rows)
    middles = [tread(top, bottom, rows) for top, bottom in zip(tops, bottoms)]
    one = left.copy()
    one[:, HALF:] = right[:, HALF:]

    return {'halfL': left, 'halfM': middles, 'halfR': right, 'halfOne': one}


def inner_filleted(parts, outline):
    corners = {'innerTL': (True, 'left'), 'innerTR': (True, 'right'), 'innerBL': (False, 'left'),
               'innerBR': (False, 'right')}

    return {name: filleted(parts[name], corner, outline) for name, corner in corners.items()}
