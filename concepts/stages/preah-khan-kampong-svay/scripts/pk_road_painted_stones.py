"""Whole stones for the Laterite Road at noon: those of the dike in `road-temple`, cut out along their own joints, and those of the
plain wall `wall-face-2`, all in the tones of the approved wall under a higher, paler sun."""
import numpy as np

from pk_hall_painted_roof_stones import halves_of, in_halves, own_of
from pk_wall_painted_cut import LUMA, flip, keyed, painting, solid
from pk_wall_painted_edges import toned_as
from pk_wall_painted_fitted import fitted
from pk_wall_painted_stones import outline, stones, wall

SCENE = 'road-temple'
# dark to light: a stone's lower edge, its shade, its own colour, a light, its upper corner, the sun on its upper edge
NOON = {
    'sand': ((80, 55, 36), (130, 94, 59), (157, 118, 74), (176, 136, 88), (207, 168, 113), (242, 211, 152)),
    'rust': ((60, 34, 24), (103, 58, 36), (126, 71, 43), (143, 84, 51), (176, 111, 68), (222, 165, 104)),
    'brown': ((54, 36, 27), (91, 61, 41), (115, 79, 52), (132, 94, 62), (164, 122, 80), (215, 171, 113)),
    'umber': ((56, 34, 25), (94, 57, 38), (115, 72, 46), (132, 86, 55), (164, 111, 70), (215, 160, 103)),
    'wine': ((46, 27, 23), (82, 44, 34), (101, 54, 41), (115, 64, 48), (146, 87, 62), (202, 139, 92)),
}
KINDS = {kind: in_halves(ramp) for kind, ramp in NOON.items()}
JOINT = ((40, 29, 25), (52, 37, 29))
# as much green to red is lichen on the plain wall: the light of its own stone, no lighter than this half tone
LICHEN, LIGHT, DARK = 0.7, 6, 46
# the stones of the dike in the scene, each in a box with nothing else whole in it
BOXES = {
    'small-left': (247, 121, 268, 141), 'patched': (266, 121, 312, 141), 'small-right': (311, 121, 328, 139),
    'chipped': (247, 139, 291, 161), 'low-red': (291, 139, 320, 159), 'narrow': (319, 149, 347, 162),
    'holed': (326, 129, 365, 150), 'cornered': (351, 145, 384, 168), 'left': (246, 161, 278, 179),
    'cracked': (278, 160, 331, 190), 'long': (331, 168, 377, 188), 'pitted': (220, 180, 260, 202), 'pale': (259, 178, 279, 192),
    'broken': (270, 190, 306, 215), 'broad': (305, 190, 352, 215), 'step': (173, 176, 206, 192), 'foot': (158, 192, 206, 215),
    'upright': (205, 182, 220, 200), 'last': (351, 185, 384, 202),
}

# the row of sandstone slabs of the sheet: its first row, each one's columns, and old sandstone in the sun by the light of theirs
SHEET, SLAB_TOP = 'road-temple-parts', 188
SLABS = ((104, 135), (135, 166), (166, 194), (194, 227), (227, 267), (267, 292), (292, 326), (326, 344))
SAND = ((60, 40, 28), (112, 75, 44), (152, 105, 60), (174, 125, 73), (201, 153, 96), (232, 194, 132), (246, 223, 168))
SAND_AT = (56, 84, 108, 119, 149, 188, 206)
# slabs of the scene itself, from the lit row down, and how light those are: four on the sheet have the same light patch, and two of
# one kind lie side by side nowhere
LAID, LAID_AT = {'low': (209, 172, 247, 182), 'east': (329, 121, 361, 131), 'long': (249, 113, 287, 123)}, (27, 50, 102, 122, 137, 201, 234)


def toned(piece, tones, lights):
    """Every pixel in the tone that its light has among these, from dark to light."""
    out, light = piece.copy(), piece[..., :3] @ LUMA
    out[..., :3] = np.stack([np.interp(light, lights, tone) for tone in np.array(tones, float).T], -1)
    out[~solid(piece)] = 0

    return out


def slab(name, wider=0, share=1):
    """One of the eight sandstone slabs of the sheet by its number, or one of the scene by its name, ten rows high; `share`: how light
    it is beside the others."""
    if name in LAID:
        x0, y0, x1, y1 = LAID[name]
        art = painting(SCENE)[y0:y1, x0:x1]
        piece = toned(np.dstack([art, np.full(art.shape[:2], 255.0)]), SAND, LAID_AT)
    else:
        left, past = SLABS[name]
        piece = toned(keyed(SHEET, (left, SLAB_TOP, past, SLAB_TOP + 10)), SAND, SAND_AT)
    piece[..., :3] = np.minimum(piece[..., :3] * share, 246)

    return fitted(piece, wider) if wider else piece


def of_the_scene(name, kind):
    x0, y0, x1, y1 = BOXES[name]
    art = np.pad(painting(SCENE)[y0:y1, x0:x1], ((8, 8), (8, 8), (0, 0)), mode='edge')
    own = own_of(art, np.ones(art.shape[:2], bool))
    out = np.dstack([KINDS[kind][halves_of(art @ LUMA, own)], own * 255.0])
    rows, columns = np.flatnonzero(own.any(1)), np.flatnonzero(own.any(0))

    return out[rows[0]:rows[-1] + 1, columns[0]:columns[-1] + 1]


def of_the_wall(number, kind):
    box, mask = outline(number)
    art, own = wall()[box], stones()[box] == number
    light = art @ LUMA
    tone = halves_of(light, own)
    lichen = art[..., 1] > LICHEN * art[..., 0]
    out = KINDS[kind][np.where(lichen, np.minimum(tone, LIGHT), tone)]
    out[~own & (light < DARK)] = JOINT[0]

    return np.dstack([out, mask * 255.0])


def picked(name, kind, wider=0, higher=0):
    """`name`: a stone's name in the scene, or its number in the plain wall; `-` before it: turned over. So many columns wider and
    rows higher, or fewer of them."""
    mirrored = str(name).startswith('-')
    name = str(name).lstrip('-')
    piece = of_the_wall(int(name), kind) if name.isdigit() else of_the_scene(name, kind)
    piece = fitted(piece, wider, higher) if wider or higher else piece

    return flip(piece) if mirrored else piece


def retoned(piece, mask, change):
    """The pixels of a mask in another tone of their own kind: `change` gives the new one, 0 to 5 and halves, for the old."""
    return toned_as(piece, mask, lambda half: round(change(half / 2) * 2), KINDS)


def shaded(piece, most):
    """What lies under another stone, or out of the sun."""
    return retoned(piece, solid(piece), lambda tone: min(tone, most))
