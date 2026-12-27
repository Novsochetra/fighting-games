"""Single pieces off the magenta: the copings of `wall-edges-3`, the door frame, the blocks, the heap, the carved stone, the
grass and the ferns of `wall-things-2`, in the sand and the warm grey the lit scene has."""
import numpy as np

from pk_wall_painted_cut import EDGES, FACE, LUMA, THINGS, flip, keyed, lay, painting, solid, under
from pk_wall_painted_edges import edged
from pk_wall_painted_fitted import fitted
from pk_wall_painted_stones import is_moss
from pk_wall_painted_tones import BREAKS, JOINTS, MOSS, RAMPS, ramped, toned

# the copings: each stone's own box, without the joint beside it
COPINGS = {
    'a': (173, 75, 201, 89), 'b': (203, 75, 240, 89), 'c': (242, 75, 285, 89), 'd': (287, 75, 331, 89),
    'e': (332, 75, 368, 89), 'f': (173, 103, 207, 116), 'g': (209, 103, 241, 116), 'h': (242, 103, 280, 116),
    'i': (282, 103, 337, 116), 'j': (173, 129, 214, 142), 'k': (215, 129, 257, 142), 'l': (258, 129, 293, 142),
    'm': (294, 129, 332, 142), 'n': (333, 129, 370, 142), 'o': (173, 172, 206, 185), 'p': (208, 172, 236, 185),
    'q': (237, 172, 266, 185), 'r': (267, 172, 296, 185), 's': (297, 172, 335, 185), 't': (336, 172, 370, 185),
    # the short ones on the steps of the broken wall
    'u': (229, 21, 247, 32), 'v': (248, 21, 263, 32), 'w': (263, 32, 279, 43), 'x': (280, 32, 299, 43),
    'y': (298, 43, 315, 53), 'z': (316, 43, 329, 53),
    # one of the torn end's, with both its own ends
    'cap': (27, 49, 50, 61),
}
# a cracked block of the broken wall, and how dark its crack is beside its middle light
CRACKED, CRACK = (195, 45, 224, 62), 0.6
SANDSTONE = {
    'sand': ((50, 34, 28), (90, 62, 44), (120, 86, 58), (143, 105, 70), (164, 124, 82), (216, 166, 104), (250, 208, 134)),
    'grey': ((46, 37, 33), (82, 67, 55), (108, 90, 73), (128, 109, 88), (148, 128, 102), (200, 168, 124), (242, 210, 150)),
    'rust': ((52, 29, 24), (92, 48, 34), (118, 62, 42), (138, 78, 52), (156, 90, 58), (176, 106, 68), (196, 124, 78)),
}
LIGHTS = (44, 76, 99, 118, 140, 188)
# a coping's corner is round where nothing stands beside it: so many rows of it, and nothing darker than this
ROUND, CORNER = 4, 66
# the frame of the door is painted lighter. Its panel of scrolls goes, which looked like letters at the game's size: its rows
# and columns
DOOR_LIGHTS, JAMB_FROM, PANEL = (46, 78, 102, 128, 168, 255), 44, (slice(8, 28), slice(16, 41))
THINGS_BOXES = {
    'door': (10, 39, 70, 111), 'low': (161, 88, 187, 104), 'pale': (196, 81, 226, 104),
    'carved': (270, 67, 299, 96),
    # the long stone that lies aslant on the painted heap
    'slant': (100, 76, 131, 95),
    'grass': (57, 152, 82, 175), 'tuft': (134, 154, 160, 175), 'fern': (222, 152, 252, 175), 'frond': (302, 149, 336, 175),
    'lamp': (349, 60, 378, 95),
}
# the stone that shows under the long one, at its left
BENEATH = {'slant': (slice(13, None), slice(0, 13))}
MOSSES = {'long': (63, 58, 88, 78), 'wide': (324, 59, 353, 74), 'short': (175, 138, 193, 151), 'low': (339, 154, 363, 165)}
GRASS = ((64, 42, 28), (98, 65, 38), (134, 92, 50), (172, 124, 66), (208, 158, 88))
FERN = ((42, 42, 25), (66, 62, 30), (94, 86, 38), (126, 112, 48), (164, 142, 66))


def rounded(piece):
    """The dark of a joint goes from a stone's upper corners: what stands free has the sky there."""
    out = piece.copy()
    for side in (out[:ROUND], out[:ROUND, ::-1]):
        dark = ~solid(side) | (side[..., :3] @ LUMA < CORNER)
        side[np.logical_and.accumulate(dark, 1)] = 0

    return out


def coping(name, kind='sand', wider=0):
    """`-` before the name: turned over; and so many columns wider than painted, or fewer. Its two last rows are one dark edge: the painting has a line of the
    key's own light in them."""
    piece = toned(keyed(EDGES, COPINGS[name.lstrip('-')]), SANDSTONE[kind], LIGHTS)
    piece[-2:][solid(piece[-2:]), :3] = SANDSTONE[kind][0]
    piece = rounded(tidied(fitted(piece, wider)))

    return flip(piece) if name[0] == '-' else piece


def tidied(piece):
    """Without the single pixels the key's rim has left standing out of a stone's side."""
    out, on = piece.copy(), np.pad(solid(piece), 1)
    beside = sum(np.roll(on, step, axis).astype(int) for step, axis in ((1, 0), (-1, 0), (1, 1), (-1, 1)))
    out[solid(piece) & (beside[1:-1, 1:-1] < 2)] = 0

    return out


def trimmed(piece):
    rows, columns = np.flatnonzero(solid(piece).any(1)), np.flatnonzero(solid(piece).any(0))

    return piece[rows[0]:rows[-1] + 1, columns[0]:columns[-1] + 1]


def thing(name, kind='sand', mirrored=False, lights=LIGHTS):
    piece = toned(keyed(THINGS, THINGS_BOXES[name]), SANDSTONE[kind], lights)
    if name in BENEATH:
        piece[BENEATH[name]] = 0
    piece = trimmed(tidied(piece))

    return flip(piece) if mirrored else piece


def door(rows):
    """The frame with its plain lintel, its jambs shorter than painted, so that it is so many rows high."""
    whole = thing('door', lights=DOOR_LIGHTS)
    whole[PANEL] = 0

    return under(whole[:JAMB_FROM], whole[JAMB_FROM + len(whole) - rows:])


def cracked():
    """The rust block with a crack in it: its tones are those of the plain wall's stones, and the dark in its corners goes."""
    raw = keyed(EDGES, CRACKED)
    light = raw[..., :3] @ LUMA
    middle = np.median(light)
    piece = toned(raw, RAMPS['rust'], [share * middle for share in BREAKS])
    dark = light < CRACK * middle
    piece[dark, :3] = JOINTS[1]
    outside = np.any([np.logical_and.accumulate(dark[::way], 0)[::way] for way in (1, -1)]
                     + [np.logical_and.accumulate(dark[:, ::way], 1)[:, ::way] for way in (1, -1)], 0)
    piece[outside] = 0

    return edged(tidied(piece))


def plant(name, mirrored=False):
    piece = trimmed(keyed(THINGS, THINGS_BOXES[name]))
    ramp, lights = (GRASS, (70, 100, 130, 165)) if name in ('grass', 'tuft') else (FERN, (46, 66, 90, 116))
    piece = toned(piece, ramp, lights, 0)

    return flip(piece) if mirrored else piece


def moss(name, mirrored=False):
    """What hangs in the joints of the plain wall."""
    x0, y0, x1, y1 = MOSSES[name]
    art = painting(FACE)[y0:y1, x0:x1]
    piece = np.dstack([ramped(art @ LUMA, MOSS, 40, 110), is_moss(art) * 255.0])

    return flip(piece) if mirrored else piece


def overgrown(on, mosses=(), plants=(), light=1.0):
    """`mosses`: (name, mirrored, column, row), `plants`: (name, mirrored, column of its left, row of its foot)."""
    for name, mirrored, column, row in mosses:
        lay(on, moss(name, mirrored), column, row)
    for name, mirrored, column, foot in plants:
        piece = plant(name, mirrored)
        piece[..., :3] *= light
        lay(on, piece, column, foot - len(piece))

    return on
