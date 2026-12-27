"""Saves what is painted on a screen of the Garuda Court, and says which line of the court's dress list lays it."""
import numpy as np

from pk_sheet import OUT as GAME
from pk_sheet import onto, palette_of, picture_of
from pk_wall_painted_cut import solid
from pk_wall_painted_save import written

ROAD = 184


def tinted(piece):
    """The key's magenta, or a purple."""
    red, green, blue = (piece[..., channel] for channel in range(3))

    return solid(piece) & ((red - green > 70) & (blue - green > 20) | (blue > green + 8))


def cropped(on, among, anchor, middle):
    """What is painted on a screen without the empty rows and columns round it, and the column and row it begins at. `middle`:
    the column that is to be its middle, if it is not that of the paint."""
    there = np.any([solid(one) for one in among], 0)
    rows, columns = np.flatnonzero(there.any(1)), np.flatnonzero(there.any(0))
    left, past = columns[0], columns[-1] + 1
    if middle:
        reach = max(middle - left, past - middle)
        left, past = middle - reach, middle + reach
    elif anchor == 'middle':
        past += (past - left) % 2

    return on[rows[0]:rows[-1] + 1, left:past], left, rows[0]


def kept(name, on, colours, among=None, anchor='middle', middle=None, folder='court', path=None, tall=False, first=0):
    """Saves what is painted on a screen, cropped, and says how the court's dress list lays it: its spot, its name and the rise
    of its foot over the road's line. `among`: the pictures it takes turns with; `first`: the column of the court's own
    left side, on a sheet that begins left of it."""
    among = among or [on]
    piece, column, row = cropped(on, among, anchor, middle)
    if tall:
        piece, row = on[:, column:column + piece.shape[1]], 0
    done = onto(piece, palette_of(among, colours))
    if tinted(done).any():
        raise SystemExit(f'{name}: magenta or purple')
    written(picture_of(done), path or GAME / folder / f'{name}.png')
    height, width = done.shape[:2]
    column -= first
    spot = column if anchor == 'left' else column + width // 2
    print(f"[{spot}, '{name}', {ROAD - row - height}],  {width} x {height}, column {column}, row {row}")

    return done
