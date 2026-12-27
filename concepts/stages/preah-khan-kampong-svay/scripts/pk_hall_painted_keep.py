"""Saves the pieces of the Fallen Galleries that are laid on a screen of their own, each cropped to itself, and says which line of
the zone's dress lists lays it."""
import numpy as np

from pk_sheet import OUT as GAME
from pk_sheet import onto, palette_of, picture_of
from pk_wall_painted_cut import solid
from pk_wall_painted_save import written

SCREEN = (216, 384, 4)
FOLDER = 'gallery'
# the zone's offset of the first column of the split tower's screen
CAMERA = 283
# the road from the jamb to the moat's near quay: from which offset of the zone on, and the row the feet stand on
ROAD = ((-300, -32), (16, 120), (112, 136), (128, 152), (240, 176), (272, 200), (320, 176), (336, 144), (384, 192), (512, 200),
        (544, 192), (656, 168), (688, 152), (704, 144), (832, 136), (896, 152), (912, 168), (928, 176), (944, 184), (1056, 176),
        (1072, 168), (1088, 160), (1216, 168), (1232, 176), (1248, 184))
# the moat's own list counts from here
MOAT = 1260


def floor_at(offset):
    return [row for start, row in ROAD if start <= offset][-1]


def tinted(piece):
    """The key's magenta, or a purple."""
    red, green, blue = (piece[..., channel] for channel in range(3))

    return solid(piece) & ((red - green > 70) & (blue - green > 20) | (blue > green + 8))


def cropped(on, among, even=True):
    """To the box of all the pictures it takes turns with; an even number of columns wide it stands to the pixel on a whole
    offset."""
    there = np.any([solid(one) for one in among], 0)
    rows, columns = np.flatnonzero(there.any(1)), np.flatnonzero(there.any(0))
    left, past = columns[0], columns[-1] + 1

    return on[rows[0]:rows[-1] + 1, left:past + (past - left) % 2 * even], left, rows[0]


def line_of(name, size, first, row, anchor='middle', behind=True, sink=0, zone=0):
    """`first`: the offset of its first column, `row`: the screen's row of its first. `anchor`, `sink`: as its entry in the
    pieces has them. `zone`: where the list it goes into counts from."""
    height, width = size
    offset = first if anchor == 'left' else first + width // 2
    lift = floor_at(offset) - row - height + sink
    where, raised = ", 'behind'" if behind else '', f', {lift}' if lift else ''

    return f"[{offset - zone}, '{name}'{where}{raised}],  {width} x {height}, offset {first}, row {row}"


def kept(name, on, colours, among=None, camera=CAMERA, top=0, folder=FOLDER, **stands):
    """`among`: the pictures it takes turns with, itself too, whose colours and box it shares. `camera` and `top`: the offset of
    the first column of `on`, and the screen's row of its first row. `stands`: how it is laid, as `line_of` takes it."""
    among = among or [on]
    piece, column, row = cropped(on, among, stands.get('anchor') != 'left')
    done = onto(piece, palette_of(among, colours))
    if tinted(done).any():
        raise SystemExit(f'{name}: magenta or purple')
    written(picture_of(done), GAME / folder / f'{name}.png')
    print(line_of(name, done.shape[:2], camera + column, top + row, **stands))

    return done
