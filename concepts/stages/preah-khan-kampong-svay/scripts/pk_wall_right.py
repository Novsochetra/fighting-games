"""The right end of the Outer Wall, a part of `pk_wall_painted.py`, which says what each of these names is."""
import pk_wall_right_door
import pk_wall_right_fall
import pk_wall_right_frame
import pk_wall_right_hall
import pk_wall_right_raiders
import pk_wall_right_view
import pk_wall_right_walls
from pk_sheet import OUT, picture_of
from pk_wall_painted_save import save, written
from pk_wall_right_life import tufts
from pk_wall_right_plan import MASSES

__all__ = ['IN_FRONT', 'IN_GALLERIES', 'MAKERS', 'MASSES', 'MIDDLES', 'PICTURES', 'others']

MAKERS = (pk_wall_right_door, pk_wall_right_frame, pk_wall_right_hall, pk_wall_right_view, pk_wall_right_walls)
PICTURES = {
    'painted-tower': (('tower',), 72),
    'painted-hall': (('hall',), 96),
    'painted-end': (('end',), 72),
    'painted-gate': (('face', 'passage', 'frame'), 160),
}
IN_FRONT, IN_GALLERIES, MIDDLES = ('painted-gate',), ('painted-hall', 'painted-end'), {}


def others():
    """What moves, and what is far off."""
    save('painted-evening', pk_wall_right_view.evening(), 48)
    for name, piece in tufts():
        written(picture_of(piece), OUT / 'wall' / f'{name}.png')
    pk_wall_right_raiders.saves()
    pk_wall_right_fall.saves()
