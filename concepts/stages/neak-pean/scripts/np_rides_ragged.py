"""The ragged foot of the hoist's shaft where it hangs into the Conduit: the broken underside of the drain's own
laterite, with its hair roots, off ChatGPT's `rework/d-kit`, under the wall's last stones and in their light."""
import numpy as np

from np_art import painting
from np_rides_edges import ends_under
from np_rides_paint import GREY, REWORK

KIT_WIDE = 384
# the broken course in that painting: from the row under its lip to its last thread
BROKEN = slice(158, 188)
# how much of its colour it keeps down there, and the light of the hall on what hangs lowest
DULL, LOWEST, GLOW = 0.55, 14, np.array((0.82, 1.1, 1.08))
# the wall's stones reach down over it by so much, stretch by stretch
OVER = (3, 9, 5, 11, 2, 7, 10, 4, 8)


def broken(first, wide, wall):
    """`wide` columns of it from the painting's column `first` on, as light as the `wall` over it."""
    kit = painting(str(REWORK / 'd-kit.png'), width=KIT_WIDE)
    piece = np.asarray(kit)[BROKEN, first:first + wide].astype(float)
    solid = piece[..., 3] > 0
    grey = (piece[..., :3] @ GREY)[..., None]
    piece[..., :3] = grey + (piece[..., :3] - grey) * DULL
    piece[..., :3] *= wall.reshape(-1, 3).mean(0) / piece[solid][:, :3].mean(0)
    rows = np.arange(len(piece))[:, None, None]
    piece[..., :3] *= 1 + (GLOW - 1) * np.clip((rows - LOWEST) / 10, 0, 1)

    return piece


def hung(part, piece):
    """`piece` under the wall's own `part`: its colours, and what of them is there. The wall goes on a few rows over
    it along its dark joints."""
    rows = len(piece)
    kept = np.zeros(part.shape[:2], bool)
    kept[:rows] = piece[..., 3] > 0
    wall = np.zeros_like(kept)
    wall[:14] = ends_under(part[:14], OVER, pull=1.2)
    out = part.copy()
    ours = kept[:rows] & ~wall[:rows]
    out[:rows][ours] = piece[ours][:, :3]

    return out, kept | wall
