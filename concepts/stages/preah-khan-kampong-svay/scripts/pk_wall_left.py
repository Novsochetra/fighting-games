"""The left end of the Outer Wall, a part of `pk_wall_painted.py`, which says what each of these names is."""
import pk_wall_left_gate as gate
import pk_wall_left_ground as ground
import pk_wall_left_load as load
import pk_wall_left_wall as wall
from pk_wall_left_beyond import beyond
from pk_wall_left_plan import DECK_MIDDLE, FLAMES, MASSES, SLEDGE_MIDDLE
from pk_wall_painted_cut import lay, sheet
from pk_wall_painted_save import cropped, line_of, save

__all__ = ['IN_FRONT', 'IN_GALLERIES', 'MAKERS', 'MASSES', 'MIDDLES', 'PICTURES', 'others']

MAKERS, IN_GALLERIES = (wall, gate, ground, load), ()
PICTURES = {
    'painted-long': (('painted_long',), 72),
    'painted-closed': (('painted_closed',), 56),
    'painted-crown': (('painted_crown',), 10),
    'painted-west': (('painted_west',), 48),
    'painted-ledge': (('painted_ledge',), 16),
    'painted-behind': (('painted_behind',), 8),
    'painted-sledge': (('painted_sledge',), 40),
}
IN_FRONT = ('painted-west',)
MIDDLES = {'painted-ledge': DECK_MIDDLE - wall.COLUMN, 'painted-sledge': SLEDGE_MIDDLE - wall.COLUMN}
# the four flames change places: a lamp shows each of them in turn
TURNS = 3


def stood(name, turn, lamps, middle, foot):
    """A lamp's picture, its foot on that row, and its line for the dress list."""
    height, width = lamps.shape[:2]
    piece, column, row = cropped(lay(sheet(), lamps, middle - width // 2, foot - height), middle)
    save(f'{name}-{turn}', piece, 16)

    return line_of(name, piece, column, row)


def others():
    offset, shelf = FLAMES
    for turn in range(TURNS):
        line = stood('painted-lamps', turn, gate.lamps(turn), offset - wall.COLUMN, shelf)
    print(line, beyond(), sep='\n')
