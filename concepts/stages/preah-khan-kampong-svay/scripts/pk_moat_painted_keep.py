"""Saves the painted pictures of the Lily Moat to the game, or, for a trial, to the folder that `MOAT_OUT` names."""
import os
from pathlib import Path

import numpy as np

from pk_hall_painted_keep import tinted
from pk_sheet import OUT as GAME
from pk_sheet import onto, palette_of, picture_of
from pk_wall_painted_cut import solid
from pk_wall_painted_save import written

ASSETS = GAME.parent.parent
MOAT, BARE = GAME / 'moat', GAME
# so many rows of a band of water lie under the next one, so that no line opens between them when a hard blow shakes the picture
LAP = 2


def reduced(piece, colours, like=None):
    return onto(piece, palette_of([piece if like is None else like], colours))


def lapped(piece):
    return np.concatenate([piece, *[piece[-1:]] * LAP])


def kept(name, piece, colours=None, folder=MOAT, like=None):
    """`colours`: brought down to so many first; without it the piece has few enough of its own. `like`: what they are taken from, if
    not from the piece, so that it keeps those that the owner has seen."""
    done = reduced(piece, colours, like) if colours else piece
    done = done * solid(done)[..., None]
    if tinted(done).any():
        raise SystemExit(f'{name}: magenta or purple')

    trial = os.environ.get('MOAT_OUT')
    place = Path(trial) / Path(folder).relative_to(ASSETS) if trial else Path(folder)
    place.mkdir(parents=True, exist_ok=True)
    written(picture_of(done), place / f'{name}.png')
    print(f'{name}: {done.shape[1]} x {done.shape[0]}')

    return done
