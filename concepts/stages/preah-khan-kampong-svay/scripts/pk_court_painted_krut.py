"""Krut as stone (`fx/krutStonePainted`), out of the sheet `court-parts`: he stands in the hole of the wall when he has lost, and
closes it whole.

    ~/flux3-env/bin/python pk_court_painted_krut.py
"""
import numpy as np

from pk_court_painted_cut import carved, in_kind, off_the_sheet, screen
from pk_court_painted_hole import KRUT, KRUT_AT, hole
from pk_court_painted_save import kept
from pk_sheet import OUT as GAME
from pk_wall_painted_cut import lay_on, solid
from pk_wall_painted_stones import grown

# a column and a row of him; the stones behind him are those of the wall, and darker, so he stands out of them
BODY, BACK, DARKER = (36, 40), 'brown', 2
PATH = GAME.parents[1] / 'sprites/fx/krutStonePainted.png'


def stone():
    piece = off_the_sheet(KRUT)
    him = carved(piece, BODY)
    out = in_kind(piece, solid(piece) & ~him, BACK, DARKER)

    return in_kind(out, him, 'sand', most=10)


def picture():
    """Of the stones behind him only what the hole needs, and a pixel more: past that the wall itself is seen."""
    on, him = lay_on(screen(), stone(), *KRUT_AT), screen()
    lay_on(him, np.where(carved(off_the_sheet(KRUT), BODY)[..., None], stone(), 0), *KRUT_AT)
    on[~(solid(him) | grown(hole(), 1))] = 0
    if (hole() & ~solid(on)).any():
        raise SystemExit('the stone one leaves light in the hole')

    return on


if __name__ == '__main__':
    kept('krutStonePainted', picture(), 40, path=PATH)
