"""Single whole stones for the roofs, the weak slabs, the heap, the stair stone and the kerbs of the Fallen Galleries: those of
`gal-roofs-2`, cut out along their own joints, and those of the plain wall `wall-face-2`, all in six tones of the dusk an hour
after the wall's."""
import numpy as np

from pk_hall_painted_roof_boxes import LEANING, SHEET, STONES
from pk_wall_painted_cut import LUMA, flip, painting
from pk_wall_painted_edges import toned_as
from pk_wall_painted_fitted import fitted
from pk_wall_painted_sheets import neighbours
from pk_wall_painted_stones import closed_in, grown, moved, outline, parts, stones, wall
from pk_wall_painted_tones import calmed

# dark to light: a stone's lower edge, its shade, its own colour, a light, its upper corner, the last sun on its upper edge
DUSK = {
    'sand': ((66, 40, 26), (112, 72, 45), (138, 91, 56), (154, 106, 67), (186, 130, 80), (238, 166, 92)),
    'rust': ((60, 32, 21), (98, 52, 32), (120, 65, 38), (136, 77, 45), (166, 98, 57), (220, 138, 72)),
    'brown': ((52, 32, 23), (84, 54, 36), (105, 69, 45), (121, 82, 53), (152, 104, 65), (214, 148, 82)),
    'umber': ((54, 31, 22), (90, 52, 34), (111, 65, 41), (126, 77, 48), (152, 94, 58), (214, 138, 74)),
    'wine': ((48, 26, 22), (80, 40, 31), (98, 49, 37), (112, 59, 44), (142, 80, 56), (204, 122, 72)),
    'grey': ((56, 40, 31), (100, 73, 53), (126, 94, 68), (143, 110, 80), (168, 131, 94), (230, 167, 100)),
}
# the worn patch on a sand stone, a little lighter than the stone round it and no greener
PALE = ((66, 40, 26), (121, 79, 49), (147, 98, 61), (163, 114, 72), (189, 134, 84), (238, 166, 92))


def in_halves(ramp):
    """A ramp with a tone halfway between each two of its own."""
    return np.array([np.array(ramp[half // 2]) * 0.5 + np.array(ramp[(half + 1) // 2]) * 0.5 for half in range(2 * len(ramp) - 1)])


KINDS = {kind: in_halves(ramp) for kind, ramp in {**DUSK, 'pale': PALE}.items()}
# as deep as a joint of the finished wall, and no deeper
JOINT = ((43, 31, 26), (54, 38, 30))
# where a painted stone goes from one tone to the next, in shares of its own middle light, and the half tone from there on: half of
# a face is within a twentieth of its middle light, and all its marks are there
BREAKS, HALVES = (0.66, 0.92, 0.97, 1.03, 1.08, 1.3, 1.6), np.array((0, 2, 3, 4, 5, 6, 8, 10))
# a pixel with fewer neighbours of its tone than this is speckle
LONELY = 2
# the worn patch of a sand stone is that much greener than the stone
PATCH = 0.665
# as much green to red is lichen on the plain wall, and is no lighter than this half tone
LICHEN, LIGHT = 0.7, 6
# with less red than this, or than so much of the stone's own, it is the joint
JOINT_RED, OWN, DARK, KEY = 74, 0.62, 46, 26


def largest(mask):
    """The stone of a box alone: its joints and the corners of its neighbours go."""
    thick = mask & (moved(mask, (0, 1)) | moved(mask, (0, -1))) & (moved(mask, (1, 0)) | moved(mask, (-1, 0)))
    found = parts(thick)
    names, counts = np.unique(found[found > 0], return_counts=True)

    return closed_in(found == names[counts.argmax()])


def off_the_key(box, sheet=SHEET):
    """A box of a sheet without its magenta. A wine-red stone has as much blue as green, so only what lies at the key's own
    rim is taken for tinted, and takes the nearest pixel that is not."""
    art = np.pad(painting(sheet), ((8, 8), (8, 8), (0, 0)), mode='edge')[box[1]:box[3] + 16, box[0]:box[2] + 16]
    key = np.minimum(art[..., 0], art[..., 2]) - art[..., 1] > KEY
    rim, out = grown(key, 1) & ~key, art.copy()
    todo = rim.copy()
    for x, y in sorted(((x, y) for x in range(-3, 4) for y in range(-3, 4)), key=lambda step: step[0] ** 2 + step[1] ** 2):
        found = todo & moved(~key & ~rim, (y, x))
        out[found] = moved(art, (y, x))[found]
        todo &= ~found

    return out, ~key & ~todo


def own_of(art, solid_there):
    """A joint has no red in it, the darkest stone has."""
    red = art[..., 0] * solid_there
    red[:8] = red[-8:] = red[:, :8] = red[:, -8:] = 0
    first = largest(red > JOINT_RED)

    return largest(red > max(JOINT_RED, OWN * np.median(red[first])))


def leaning(name):
    """One of the heap in the scene, inside its outline."""
    *ends, past = LEANING[name]
    top, left, right = ends[0][0], min(first for _, first, _ in ends), max(last for *_, last in ends)
    own = np.zeros((past - top, right - left), bool)
    for row in range(top, past):
        first, last = [end[1:] for end in ends if end[0] <= row][-1]
        own[row - top, first - left:last - left] = True

    return painting('gal-scene')[top:past, left:right], own


def alone(name):
    """One of the sheet."""
    art, there = off_the_key(STONES[name])

    return art, own_of(art, there)


def halves_of(light, own, breaks=BREAKS):
    """The half tone of every pixel of a stone, without speckle but at its edge."""
    raw = np.searchsorted(breaks, light / np.median(light[own]))
    inside = ~grown(~own, 1)

    return HALVES[np.where(inside, calmed(raw, own, rounds=2, least=LONELY), raw)]


def retoned(piece, mask, change):
    """The pixels of a mask in another tone of their own kind: `change` gives the new one, 0 to 5 and halves, for the old."""
    return toned_as(piece, mask, lambda half: round(change(half / 2) * 2), KINDS)


def painted(name, kind):
    """A stone in the tones of a kind: its chips, its crack and its light edge stay."""
    art, own = leaning(name) if name in LEANING else alone(name)
    tone = halves_of(art @ LUMA, own)
    out = KINDS[kind][tone]

    patch = own & (np.median(neighbours(art[..., 1] / np.maximum(art[..., 0], 1), 1), 0) > PATCH)
    if kind == 'sand':
        out[patch] = KINDS['pale'][tone][patch]
    rows, columns = np.flatnonzero(own.any(1)), np.flatnonzero(own.any(0))

    return np.dstack([out, own * 255.0])[rows[0]:rows[-1] + 1, columns[0]:columns[-1] + 1]


def of_the_wall(number, kind):
    """A stone of the plain wall in these tones; its lichen is the light of its own stone, or in this sun it would be green."""
    box, mask = outline(number)
    art, own = wall()[box], stones()[box] == number
    light = art @ LUMA
    tone = halves_of(light, own)
    lichen = art[..., 1] > LICHEN * art[..., 0]
    out = KINDS[kind][np.where(lichen, np.minimum(tone, LIGHT), tone)]
    out[~own & (light < DARK)] = JOINT[0]

    return np.dstack([out, mask * 255.0])


def picked(name, kind, wider=0, higher=0):
    """`name`: a stone's name on the sheet, or its number in the plain wall; `-` before it: turned over. So many columns wider and
    rows higher, or fewer of them."""
    mirrored = str(name).startswith('-')
    name = str(name).lstrip('-')
    piece = of_the_wall(int(name), kind) if name.isdigit() else painted(name, kind)
    piece = fitted(piece, wider, higher) if wider or higher else piece

    return flip(piece) if mirrored else piece
