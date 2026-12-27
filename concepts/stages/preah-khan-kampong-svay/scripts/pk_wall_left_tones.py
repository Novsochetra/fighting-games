"""Things of `wall-things-left` in the sandstone of the painted screen."""
import numpy as np

from pk_wall_painted_cut import LEFT_THINGS, LUMA, keyed, solid
from pk_wall_painted_pieces import SANDSTONE, tidied
from pk_wall_painted_sheets import neighbours
from pk_wall_painted_stones import STEPS, moved, parts
from pk_wall_painted_tones import LICHEN, ramped, toned

# the light each next tone of the sandstone begins at on plain blocks. The two tones of a block's own face part at its middle light,
# so that both are seen on every block
BLOCKS, FACE, CALM = (44, 80, 112, 122, 132, 165), 3, (1, 2)
# the carved leaves have finer lines and so a few tones more, dark to light, and where each next one begins
LEAF = ((50, 34, 28), (74, 50, 37), (96, 67, 47), (116, 83, 56), (134, 98, 65), (152, 114, 76), (172, 131, 86), (198, 152, 98), (224, 178, 114))
LEAVES = (46, 62, 78, 92, 106, 120, 138, 172)
# the sheet has a black line round every thing, the stones of the wall have none
LINE = 52
# a stone has so much green beside its red, and with more of it there is lichen on it: a patch of at least so many pixels, no
# lighter than an edge nor darker than a joint
GREEN, PATCH, EDGE, JOINT, GAP = 0.69, 14, 178, 84, 2


def of_the_sheet(box):
    return keyed(LEFT_THINGS, box)


def unlined(piece, deep=2):
    """Without the painted black line where a thing stands in the open: over it and at its sides, but not under it."""
    out = np.pad(piece, ((1, 1), (1, 1), (0, 0)))
    for _ in range(deep):
        air = ~solid(out)
        beside = moved(air, (1, 0)) | moved(air, (0, 1)) | moved(air, (0, -1))
        out[beside & (out[..., :3] @ LUMA < LINE)] = 0

    return out[1:-1, 1:-1]


def sandy(piece, lights, calm):
    return tidied(toned(piece, SANDSTONE['sand'], lights, *calm))


def carved(piece):
    """The leaves of the crown keep every line: no pixel of them is brought to the tone of its neighbours."""
    return tidied(toned(unlined(piece), LEAF, LEAVES, 0))


def wider(mask):
    """By so many pixels up, down and to both sides, its corners round."""
    for _ in range(GAP):
        mask = np.any([mask, *[moved(mask, step) for step in STEPS]], 0)

    return mask


def lichen(art, light):
    """Its patches, whole: a gap of a few pixels in one is closed, or it looks like a letter."""
    share = np.pad(art[..., 1] / np.maximum(art[..., 0], 1), 1, mode='edge')
    found = parts((np.median(neighbours(share, 1), 0)[1:-1, 1:-1] > GREEN) & (light < EDGE) & (light > JOINT))
    names, counts = np.unique(found[found > 0], return_counts=True)
    patches = np.pad(np.isin(found, names[counts >= PATCH]), GAP)

    return ~wider(~wider(patches))[GAP:-GAP, GAP:-GAP]


def sandstone(piece):
    """A plain block, with its lichen."""
    light = piece[..., :3] @ LUMA
    middle = np.median(light[solid(piece)]) + 1
    out = sandy(piece, (*BLOCKS[:FACE], middle, *BLOCKS[FACE + 1:]), CALM)
    old = lichen(piece, light) & solid(out)
    out[old, :3] = ramped(light, LICHEN, 100, 180)[old]

    return out


def evened(piece):
    """No gold on its upper edge: that is for what he walks on."""
    out = piece.copy()
    for tones in SANDSTONE.values():
        out[(np.abs(piece[..., :3] - np.array(tones[-1], float)).max(-1) < 1) & solid(piece), :3] = tones[-2]

    return out
