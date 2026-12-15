"""A block painting cut into its table of 16 x 16 cells: the lip row over the block (the blades that
stand over the walk line), the block's own rows, and the row under it (roots that hang).

The top course begins where the grass mat closes into a solid band, so the walk line is the mat's
top and the blades above it are the lip. A kit without joints (`joints: False`, the earth, whose
painted cell lines are a grid and not its texture) is cut from inside the lines.
"""
import numpy as np

from at_cells import CELL, despeckled, indexed, palette_of, sampled, spans
from at_source import grid_of, solid_box, source

MAT_SHARE = 0.85
# blades and roots are thin: a game pixel holds one where a third of its painting pixels are paint
LIP_SHARE = 0.34


def mat_top(values, box, low, high):
    # the first row of the block's width that is nearly all paint: the grass mat's top
    left, _, right, _ = box
    low = max(0, int(low))
    solid = values[low:int(high), left:right, 3] > 128
    full = np.where(solid.mean(axis=1) >= MAT_SHARE)[0]

    return low + (full[0] if full.size else 0)


def inside_lines(edges, pitch):
    # spans that leave out a painted line on each inner edge
    line = pitch / CELL * 0.75

    return [(edges[i] + (line if i else 0), edges[i + 1] - (line if i + 1 < len(edges) - 1 else 0))
            for i in range(len(edges) - 1)]


def row_spans(values, box, ys, pitch, joints):
    body = spans(ys, pitch) if joints else inside_lines(ys, pitch)
    first_bottom = body[0][1]
    found = mat_top(values, box, first_bottom - 2 * pitch, first_bottom)
    # a mat a little lower than a full course starts the course there (its stone a touch taller),
    # so the walk line is never a row of loose blade tips
    top = found if first_bottom - pitch < found < first_bottom - 0.75 * pitch else min(found, first_bottom - pitch)
    body[0] = (top, top + pitch) if not joints else (top, first_bottom)

    return [(top - pitch, top), *body, (body[-1][1], body[-1][1] + pitch)]


def cut_block(name, columns, rows, joints=True, calm=False):
    values = source(name)
    box = solid_box(values)
    xs, ys, (pitch_x, pitch_y) = grid_of(values, box, columns, rows)
    # a calmed kit is folded to fewer colours and loses its lone pixels
    palette = palette_of(values, 16 if calm else 28)
    index = indexed(values, palette)
    across = spans(xs, pitch_x) if joints else inside_lines(xs, pitch_x)
    down = row_spans(values, box, ys, pitch_y, joints)
    shares = [LIP_SHARE] + [0.5] * (len(down) - 2) + [LIP_SHARE]
    table = [[sampled(index, (x0, y0, x1, y1), share) for x0, x1 in across]
             for (y0, y1), share in zip(down, shares)]
    if calm:
        table[1:-1] = [[despeckled(cell) for cell in row] for row in table[1:-1]]

    return {'table': table, 'palette': palette, 'pitch': (pitch_x, pitch_y), 'name': name}
