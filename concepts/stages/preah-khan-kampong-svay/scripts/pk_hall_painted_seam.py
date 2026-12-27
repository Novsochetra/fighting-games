"""Joins two paintings of the same evening along the line where they differ least. The line may go any way, also back along a
cloud's own streak, so no streak is cut off square."""
from heapq import heappop, heappush

import numpy as np

from pk_wall_painted_stones import parts

AROUND = [(y, x) for y in (-1, 0, 1) for x in (-1, 0, 1) if x or y]
# what a step costs where both are the same, so that the line stays short; and what a pixel costs the line never crosses
SHORT, NEVER = 6, 1e6


def way(cost, starts, ends):
    """The cheapest line from any pixel of one mask to any of the other, each pixel tied to its eight neighbours, and its
    price."""
    high, wide = cost.shape
    price = np.where(starts, cost, np.inf)
    before, todo = {}, [(float(cost[at]), at) for at in zip(*map(np.ndarray.tolist, np.nonzero(starts)))]
    todo.sort()
    while todo:
        paid, at = heappop(todo)
        if ends[at]:
            break
        if paid > price[at]:
            continue
        for down, across in AROUND:
            y, x = at[0] + down, at[1] + across
            if 0 <= y < high and 0 <= x < wide and paid + cost[y, x] < price[y, x]:
                price[y, x], before[y, x] = paid + cost[y, x], at
                heappush(todo, (float(price[y, x]), (y, x)))

    on = np.zeros(cost.shape, bool)
    while at is not None:
        on[at] = True
        at = before.get(at)

    return on, paid


def differing(one, other):
    return SHORT + np.abs(one[..., :3] - other[..., :3]).sum(-1)


def beside_along(left, right, shared):
    """Side by side, both painted on so many columns, where the line goes down between them; and what it costs."""
    cost = differing(left[:, -shared:], right[:, :shared])
    top, foot = np.zeros(cost.shape, bool), np.zeros(cost.shape, bool)
    top[0], foot[-1] = True, True
    line, paid = way(cost, top, foot)
    sides = parts(~np.pad(line, ((0, 0), (1, 1))))
    rights = (sides == sides[0, -1])[:, 1:-1]
    middle = np.where(rights[..., None], right[:, :shared], left[:, -shared:])

    return np.concatenate([left[:, :-shared], middle, right[:, shared:]], 1), paid


def patched(base, other, hidden):
    """`base` with `other` wherever something hides it, and as far round that as the two agree. What hides it stands on the last
    row, and the line goes round it from there back to there."""
    cost = np.where(hidden, NEVER, differing(base, other))
    foot = np.zeros(hidden.shape, bool)
    foot[-1] = ~hidden[-1]
    first, last = np.flatnonzero(hidden[-1])[[0, -1]]
    columns = np.arange(hidden.shape[1])
    line, paid = way(cost, foot & (columns < first), foot & (columns > last))
    sides = parts(~line)
    taken = np.isin(sides, np.unique(sides[hidden]))

    return np.where(taken[..., None], other, base), paid


def best(tries):
    """Of several joined pictures the one whose line costs the least."""
    return min(tries, key=lambda one: one[1])[0]
