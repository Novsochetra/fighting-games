"""Cuts whole things out of the two paintings of the Garuda Court, `court-scene` and `court-parts`, and brings them to the tones
of the dusk that the Fallen Galleries have. Nothing here makes a pixel.

A piece is an RGBA array whose alpha is 0 or 255. Columns are those of the locked screen (the camera at 7176, so they are the
zone's offsets too), rows are the screen's.
"""
import numpy as np

from pk_hall_painted_roof_stones import KINDS, off_the_key
from pk_wall_painted_cut import LUMA, painting, solid
from pk_wall_painted_stones import grown, parts
from pk_wall_painted_tones import calmed

SCENE, SHEET = 'court-scene', 'court-parts'
SCREEN = (216, 384, 4)
# so much is round every cut of `off_the_key`
ROUND = 8
# what is carved is honey and lighter than the wall behind it; a hole in it so small is a deep line of the carving
CARVED_LIGHT, CARVED_GREEN, PIT = 75, 0.45, 60
# where one half tone goes into the next, in shares of a stone's middle light, and the half tones from there on
BREAKS = (0.62, 0.8, 0.92, 0.975, 1.025, 1.075, 1.16, 1.32, 1.6)
HALVES = np.array((0, 1, 2, 3, 4, 5, 6, 7, 8, 10))


def screen():
    return np.zeros(SCREEN)


def of_the_scene(box):
    x0, y0, x1, y1 = box
    art = painting(SCENE)[y0:y1, x0:x1]

    return np.dstack([art, np.full(art.shape[:2], 255.0)])


def off_the_sheet(box):
    """A thing of the sheet without its magenta, in its own box."""
    art, there = off_the_key(box, SHEET)

    return np.dstack([art, there * 255.0])[ROUND:-ROUND, ROUND:-ROUND]


def closed_pits(mask):
    """A mask without the small holes in it."""
    out, holes = mask.copy(), parts(~mask)
    names, counts = np.unique(holes[holes > 0], return_counts=True)
    for name in names[counts < PIT]:
        out |= holes == name

    return out


def carved(art, inside, light=CARVED_LIGHT):
    """The one carved figure of a picture, without what is behind it. `inside`: a column and a row of it."""
    there = solid(art) & (art[..., :3] @ LUMA > light) & (art[..., 1] > CARVED_GREEN * art[..., 0])
    there = np.pad(there, 2)
    there |= ~grown(~grown(there, 1), 1)
    found = parts(there)

    return closed_pits(found == found[inside[1] + 2, inside[0] + 2])[2:-2, 2:-2]


def in_kind(piece, there, kind, dimmer=0, most=8, lonely=0):
    """The pixels of a mask in the half tones of one kind of stone, by their own middle light. `dimmer`: so many half tones less
    light, one number or one for each row; `most`: the lightest; `lonely`: how many neighbours of its tone a pixel needs."""
    light, out = piece[..., :3] @ LUMA, piece.copy()
    raw = np.searchsorted(BREAKS, light / np.median(light[there]))
    raw = calmed(raw, there.astype(int), rounds=1, least=lonely) if lonely else raw
    tone = np.clip(np.round(HALVES[raw] - np.reshape(dimmer, (-1, 1))), 0, most).astype(int)
    out[there, :3] = KINDS[kind][np.broadcast_to(tone, there.shape)[there]]

    return out
