"""The outer wall's edge at the left of the landing, `gallery/jamb`: it goes on under that of the way down (`_fall_sides`), out of
the left edge of `gal-landing-2`, and from the landing on out of whole wider stones, as nothing there may be made wider: its rows
would be smeared level. It is nearer than the wall behind it, stands in no light, and the wall is dark beside it."""
from pk_hall_painted_west_find import lifted
from pk_hall_painted_west_light import wetted
from pk_hall_painted_west_stones import SOURCES, joined, laid, painted, up_to_their_ends

WIDE, HIGH = 34, 216
# from above down, the one beside the ledge no wider than up to its first slab, or his feet stand on nothing there:
# (its painting, column and row in it, kind, columns wider, rows higher), how light, past its last column, first row
STONES = (
    (('b', 13, 8, 'umber', 3), 23, 17, -4), (('b', 8, 27, 'brown', 6), 22, 19, 17), (('b', 10, 41, 'umber', 4), 23, 28, 32),
    (('b', 14, 58, 'umber', 5), 22, 19, 45), (('a', 28, 23, 'brown', 6), 23, 29, 65), (('a', 33, 68, 'rust', -10, 2), 21, 20, 89),
    (('a', 36, 161, 'umber'), 23, 17, 112), (('f', 370, 89, 'brown'), 22, 24, 133), (('a', 165, 178, 'umber'), 23, 23, 159),
    (('w', 30, 95, 'grey'), 22, 23, 176), (('b', 14, 206, 'umber', 13), 22, 26, 198),
)
# so many columns of the wall beside it are dark
DARK = 2
WET = ((191, 0.76),)


def jamb():
    stones = [(how, light, past - width_of(how), row) for how, light, past, row in STONES]
    layer = laid((WIDE, HIGH), stones)

    return painted(wetted(joined(layer, up_to_their_ends(layer, DARK)), WET))


def width_of(how):
    letter, x, y, _kind, *more = how

    return lifted(SOURCES[letter], (x, y), *more).shape[1]
