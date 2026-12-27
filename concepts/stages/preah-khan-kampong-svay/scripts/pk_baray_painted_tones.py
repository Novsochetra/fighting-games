"""Brings the paintings of the Dry Baray to one hour and to few colours: a grade by the colours it is to go through, and a palette
in which no pixel stands alone. No new pixel: only the colour of a painted one changes."""
import numpy as np

from pk_sheet import OUT, onto, palette_of, picture_of
from pk_wall_painted_cut import solid
from pk_wall_painted_save import written
from pk_wall_painted_tones import calmed

# how fast a pair of a grade loses its hold on colours unlike it
HOLD = 3


def ink(code):
    return np.array([int(code[i:i + 2], 16) for i in (1, 3, 5)], float)


def graded(piece, pairs, own=0.0):
    """`pairs`: the colour painted, the colour it is to have; what lies between two goes with both, by how near it is. So much
    of its `own` colour it keeps."""
    source = np.array([ink(painted) for painted, _ in pairs])
    change = np.array([ink(wanted) for _, wanted in pairs]) - source
    away = np.sqrt(((piece[..., None, :3] - source) ** 2).sum(-1)) + 4
    share = 1 / away ** HOLD
    out = piece.copy()
    out[..., :3] += (1 - own) * (share[..., None] * change).sum(-2) / share.sum(-1)[..., None]
    out[..., :3] = np.clip(out[..., :3], 0, 255) * solid(piece)[..., None]

    return out


def in_few(piece, colours, rounds=1, least=2):
    """In so many colours, and none with fewer than so many neighbours of its own."""
    on = solid(piece)
    ramp = palette_of([piece], colours)
    out = onto(piece, ramp)
    number = (out[..., None, :3] == ramp).all(-1).argmax(-1)
    if rounds:
        out[on, :3] = ramp[calmed(number, on, rounds, least)][on]

    return out


def whole(art):
    """A picture without holes."""
    return np.dstack([art[..., :3], np.full(art.shape[:2], 255.0)])


def kept(name, piece, colours=0, folder='baray', **how):
    """Saved to the game; it says where the solid part of it lies."""
    done = in_few(piece, colours, **how) if colours else piece
    red, green, blue = (done[..., channel] for channel in range(3))
    if (solid(done) & (red - green > 40) & (blue - green > 12)).any():
        raise SystemExit(f'{name}: magenta')

    done = done * solid(done)[..., None]
    written(picture_of(done), OUT / folder / f'{name}.png')
    rows, columns = np.flatnonzero(solid(done).any(1)), np.flatnonzero(solid(done).any(0))
    print(f'{folder}/{name}: {done.shape[1]} x {done.shape[0]}, rows {rows[0]} to {rows[-1] + 1}, columns {columns[0]} to {columns[-1] + 1}')

    return done
