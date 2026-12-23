"""The light that rims her hair: a thin pale line just inside her outline where the hair faces the light, so a lock that
leaves the glow behind her still stands out from the dark court. Her hair is nearly as blue as that court, so round the
whole of her it is paler still, with a dimmer one down her far side."""
import numpy as np
from scipy.ndimage import binary_closing, binary_dilation, convolve, distance_transform_edt, gaussian_filter

from bm_ap_inks import CLEAR, HAIR_INKS
from bm_ap_lock import LIGHT_FROM

# how far the edge must face the light to catch it at all, and to catch it whole
CATCHES, WHOLE = 0.12, 0.62
# a lock this thin is near its tip, and the line goes out
THIN, THICK = 1.5, 3.2
# the steps the line takes: near a tip, over the most of a lock, and where it is broad and full in the light
STEPS = np.array((HAIR_INKS[4], HAIR_INKS[5], HAIR_INKS[6]))
# the same round the whole of her, and the one down her far side, where the light comes past her
OUTER = np.array((HAIR_INKS[5], HAIR_INKS[6], HAIR_INKS[7]))
FAR_FROM = (0.9, -0.44)
FAR_INK, FAR_CATCHES = HAIR_INKS[4], 0.35
# a gap between two locks narrower than twice this is inside her
GAP = 5


def outer(solid):
    """Where the edge of her is that of the whole of her, not of a lock before other locks."""
    rows, along = np.mgrid[-GAP : GAP + 1, -GAP : GAP + 1]
    room = np.pad(solid, GAP * 2)
    whole = binary_closing(room, rows**2 + along**2 <= GAP**2)[GAP * 2 : -GAP * 2, GAP * 2 : -GAP * 2]

    return binary_dilation(~whole, np.ones((3, 3)), 2)


def facing(solid, light=LIGHT_FROM):
    """How squarely each spot of an edge looks into the light, -1 to 1."""
    soft = gaussian_filter(solid.astype(float), 1.8)
    down, along = np.gradient(soft)
    slope = np.maximum(np.hypot(down, along), 1e-6)

    return -(along * light[0] + down * light[1]) / slope


def held(solid):
    """What of it has more of it on all four sides."""
    wide = np.pad(solid, 1)

    return wide[1:-1, 1:-1] & wide[:-2, 1:-1] & wide[2:, 1:-1] & wide[1:-1, :-2] & wide[1:-1, 2:]


def just_inside(solid, side=1):
    """The pixels next to her outline, on its lower right, or with a `side` of -1 on its lower left."""
    inside = held(solid)
    line = np.pad(solid & ~inside, 1)
    beside = line[1:-1, :-2] if side > 0 else line[1:-1, 2:]

    return inside & (line[:-2, 1:-1] | beside)


def unbroken(takes):
    """A pale pixel with none beside it is a speck, not a line."""
    return takes & (convolve(takes.astype(int), np.ones((3, 3), int)) > 1)


def rimmed(grid):
    """Only her hair catches it, not the dark that is seen between two locks, and what shines already stays."""
    solid = grid != CLEAR
    light = facing(solid)
    # how broad the hair is there: the way to the clear from the middle of it
    depth = distance_transform_edt(solid)
    broad = np.max([np.roll(depth, (step, step), (0, 1)) for step in (0, -1, -2, -3)], axis=0)
    step = (broad > THIN).astype(int) + ((light > WHOLE) & (broad > THICK))
    hair, edge = np.isin(grid, HAIR_INKS[2:5]), outer(solid)
    takes = unbroken(just_inside(solid) & (light > CATCHES) & hair)
    out = np.where(takes, np.maximum(grid, np.where(edge, OUTER[step], STEPS[step])), grid)

    past = np.max([np.roll(depth, (step, -step), (0, 1)) for step in (0, -1, -2, -3)], axis=0)
    far = just_inside(solid, -1) & (facing(solid, FAR_FROM) > FAR_CATCHES) & (past > THICK) & edge
    far = unbroken(far & np.isin(out, HAIR_INKS[1:4]) & ~takes)

    return np.where(far, FAR_INK, out)
