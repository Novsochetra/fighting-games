"""The named pieces of one kit, from a block's cell table (`at_block.py`): the block's own nine
parts, the thin pieces made of their halves, the inner corners, the lips and the back wall.

Thin pieces are halves of the block's own cells, never a second painting, so a one-course ledge or
a one-wide pillar has the same stone, outline and light as the block: a ledge is the top half of a
top cell over the bottom half of a bottom cell, a pillar the left half of a left cell beside the
right half of a right cell.
"""
import numpy as np

HALF = 8


def clean_bottoms(parts):
    # a block painted with moss along its foot hangs moss from every underside; its foot is laid
    # again from its own fills and edges (their outline and rounding come with the other edges)
    return {'b': parts['c'][:4], 'bl': parts['l'][0], 'br': parts['r'][0]}


def upper_lower(upper, lower):
    out = lower.copy()
    out[:HALF] = upper[:HALF]

    return out


def left_right(left, right):
    out = right.copy()
    out[:, :HALF] = left[:, :HALF]

    return out


def cycled(cells, count):
    return [cells[i % len(cells)] for i in range(count)]


def block_parts(table):
    body = table[1:-1]
    lips, tops, bottoms = table[0], body[0], body[-1]
    middle = body[1:-1]

    return {
        'lipL': lips[0], 'lip': lips[1:-1], 'lipR': lips[-1],
        'tl': tops[0], 't': tops[1:-1], 'tr': tops[-1],
        'l': [row[0] for row in middle], 'r': [row[-1] for row in middle],
        'c': [cell for row in middle for cell in row[1:-1]],
        'bl': bottoms[0], 'b': bottoms[1:-1], 'br': bottoms[-1],
        'hang': table[-1],
    }


def thin_parts(parts):
    tl, tr, bl, br = parts['tl'], parts['tr'], parts['bl'], parts['br']
    caps = [upper_lower(top, bottom) for top, bottom in zip(cycled(parts['t'], 4), cycled(parts['b'], 4))]

    return {
        'capL': upper_lower(tl, bl), 'capM': caps, 'capR': upper_lower(tr, br),
        'single': left_right(upper_lower(tl, bl), upper_lower(tr, br)),
        'colT': left_right(tl, tr),
        'colM': left_right(parts['l'][0], parts['r'][0]),
        'colB': left_right(bl, br),
        'lipOne': left_right(parts['lipL'], parts['lipR']),
    }


def flattened(cell, shade, amount, contrast):
    # a back-wall stone: the fill pushed toward the kit's shade and pressed flat
    out = cell.astype(np.float64)
    rgb = out[..., :3]
    mean = rgb[cell[..., 3] > 0].mean(axis=0)
    rgb = mean + (rgb - mean) * contrast
    out[..., :3] = rgb * (1 - amount) + np.array(shade) * amount

    return np.clip(np.rint(out), 0, 255).astype(np.uint8)


def back_parts(parts, shade, amount=0.5, contrast=0.55):
    return [flattened(cell, shade, amount, contrast) for cell in cycled(parts['c'], 8)]
