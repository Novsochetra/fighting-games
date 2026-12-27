"""The galleries' broken ceilings: clusters of the wall's own stones hanging between the corbels, and more of them behind
in the dusk, so the underside has a depth."""
import numpy as np

from pk_gallery_wall import mason
from pk_sheet import clear, solid
from pk_sheet_broken import SHAPES, cluster, in_dusk, plugged
from pk_sheet_runs import CELL, over
from pk_sheet_stones import INK

DUSK = np.array([44.0, 58.0, 62.0])
# a stone so small is nearly all edge: with a wall's shade on it, it would be a dark blob
LIT = {'sun': 0.6, 'shade': 0.26, 'top': 0}


def between(layer, cells, width, deep, turn=0):
    """A cluster in every gap between two corbels, its ends lost behind them. `cells`: where the corbels stand. `turn`:
    which way of narrowing the first one has."""
    out = clear(deep, width)
    for i, (at, following) in enumerate(zip(cells, [*cells[1:], cells[0] + width // CELL])):
        room = (following - at - 1) * CELL + 6
        part = cluster(layer, room, SHAPES[(i + turn) % len(SHAPES)], deep)
        columns = (np.arange(room) + (at + 1) * CELL - 3) % width
        out[:, columns] = over(out[:, columns], part)

    return out


def seated(run, shoulder=7, slit=3, course=10):
    """Every stone up against what it hangs from: dark over its round shoulders and in the slits between two of the first
    course, or the sky shines through there and the stone hangs loose."""
    out = run.copy()
    rock = solid(run)
    first = np.where(rock.any(0), rock.argmax(0), len(run))
    rows = np.arange(len(run))[:, None]
    out[(rows < first) & (first <= shoulder)] = [*INK, 255]
    beside = [np.zeros_like(rock), np.zeros_like(rock)]
    for reach in range(1, slit + 1):
        beside = [beside[0] | np.roll(rock, reach, 1), beside[1] | np.roll(rock, -reach, 1)]
    out[beside[0] & beside[1] & ~rock & (rows < course)] = [*INK, 255]

    return out


def broken(stones, cells, width, deep, seed=27):
    layer = mason(sum(stones, []), seed, pits=0.1)
    layer.lit = LIT
    near = between(layer, cells, width, deep)
    # in the same gaps: a stone right behind a corbel makes a box in a box of it
    far = in_dusk(between(layer, cells, width, deep - 2, turn=1), DUSK, 0.62)

    return plugged(over(np.concatenate([clear(2, width), far]), near))
