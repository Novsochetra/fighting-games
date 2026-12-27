"""Small whole stones of `wall-face-2` in the wide joints of a wall that is laid."""
from pk_wall_painted_cut import lay, sheet, solid
from pk_wall_painted_edges import edged
from pk_wall_painted_lay import picked
from pk_wall_painted_pieces import tidied
from pk_wall_painted_stones import grown


def chinked(on, stones):
    """Small whole stones in the wide joints: they lie behind the others, with a dark line round each."""
    for number, column, row, *longer in stones:
        behind = lay(sheet(), picked(number, *longer), column, row)
        behind[grown(solid(on), 1)] = 0
        behind = tidied(behind)
        on[solid(behind)] = edged(behind)[solid(behind)]

    return on
