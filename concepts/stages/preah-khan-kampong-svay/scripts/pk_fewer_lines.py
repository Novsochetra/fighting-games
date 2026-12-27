"""A small painted figure in fewer columns or rows: single lines are left out, those most like the one beside them and never two side by side,
so that nothing is blended and no pixel is new."""
import numpy as np

NEVER = 1e9
# what stands round it counts as this brown, or an outline would weigh more than an eye
ROUND = (104, 80, 58, 0)


def losses(piece):
    """What goes with each row: how far it is from the nearer of its two neighbours. The first and the last stay."""
    seen = np.where(piece[..., 3:] > 0, piece, ROUND)
    apart = np.abs(np.diff(seen, axis=0)).sum((1, 2))

    return np.concatenate([[NEVER], np.minimum(apart[:-1], apart[1:]), [NEVER]])


def cheapest(loss, many):
    """The `many` lines that cost least together, no two side by side."""
    count = len(loss)
    cost, last = np.full((many + 1, count + 2), np.inf), np.zeros((many + 1, count + 2), int)
    cost[0] = 0
    for taken in range(1, many + 1):
        for line in range(count):
            here = cost[taken - 1, max(line - 1, 0)] + loss[line] if taken == 1 or line else np.inf
            cost[taken, line + 1], last[taken, line + 1] = min((cost[taken, line], last[taken, line]), (here, line))

    gone, end = [], count
    for taken in range(many, 0, -1):
        gone.append(last[taken, end])
        end = max(gone[-1] - 1, 0)

    return gone


def fewer_rows(piece, many, keep=()):
    loss = losses(piece)
    loss[list(keep)] = NEVER

    return np.delete(piece, cheapest(loss, many), 0)


def fewer(piece, columns, rows, keep_columns=(), keep_rows=()):
    """So many columns and rows fewer. `keep_*`: lines of the painted piece with an eye or a beak on them (rows: once the columns are gone)."""
    narrower = fewer_rows(piece.swapaxes(0, 1), columns, keep_columns).swapaxes(0, 1)

    return fewer_rows(narrower, rows, keep_rows)
