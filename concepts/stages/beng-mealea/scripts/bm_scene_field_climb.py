"""The way up out of the court, laid before the great tree: the stones it goes up by (bm_scene_field_treads.py), and
the root that grows out of the trunk as one of its folds, lies over the ledge and pours down its face, a paving stone
held in the crook of it for the supper the raiders set there."""
import numpy as np
from PIL import Image

from bm_art import onto, outlined, palette_of
from bm_kit_matter import noise
from bm_scene_field_bed import Bed
from bm_scene_field_ferns import fern
from bm_scene_field_heaps import mossy, shown
from bm_scene_field_light import struck, sunlit
from bm_scene_field_roots import curve, limb
from bm_scene_field_tails import grown_over, parted, rooted, tail
from bm_scene_field_tones import NEAR_LEAF, TREE_BARK
from bm_scene_field_tree import AT as TREE_AT
from bm_scene_field_treads import treads
from bm_scene_field_tree import bark
from bm_scene_field_tumble import stone

# the picture's upper left corner in the zone: below, all is written in the zone's own columns and rows
AT, SIZE = (596, 60), (168, 152)
# the paving stone the supper stands on, level, held by the root that crosses before its foot
SLAB = (699, 133, 28, 13)
OVER = [
    (617, 64, 2.4), (619, 80, 4), (623, 94, 6), (630, 106, 7.6), (641, 117, 8), (656, 126, 7.4), (676, 133, 6.2),
    (698, 139, 5), (716, 147, 3.8), (732, 154, 2.8), (754, 157, 1.4),
]
# where it is still a fold of the trunk and where it stands clear of it: rows between which it comes out of the bark
WITHIN, CLEAR = 66, 100
POURED = [
    [(684, 146, 2), (678, 166, 1.8), (684, 186, 1.5), (679, 203, 1)],
    [(730, 156, 1.8), (742, 170, 1.6), (740, 186, 1.2), (748, 199, 0.8)],
    [(694, 139, 3.4), (704, 152, 3.2), (700, 170, 2.6), (708, 190, 2), (703, 206, 1.4)],
    [(701, 158, 2), (714, 172, 1.8), (718, 190, 1.4), (726, 201, 1)],
    [(662, 130, 5.4), (668, 146, 4.8), (662, 162, 4), (668, 180, 3), (660, 196, 2.2), (655, 207, 1.4)],
    [(664, 158, 2.6), (652, 174, 2.2), (650, 190, 1.6), (641, 204, 1)],
    [(674, 136, 3), (684, 150, 2.8), (690, 168, 2.2), (684, 184, 1.8), (691, 200, 1.2)],
]

# the beds of moss some of them have gone to ground in: (from, to, row, its shape)
MATS = [(684, 711, 205, 4), (742, 753, 200, 9)]


def placed(points):
    return [(x - AT[0], y - AT[1], half) for x, y, half in points]


def trunk():
    """Which pixels of the picture the great tree's trunk stands behind."""
    whole = ~np.isnan(bark())
    out = np.zeros(SIZE[::-1], bool)
    left, top = AT[0] - TREE_AT[0], AT[1] - TREE_AT[1]
    part = whole[top:top + SIZE[1], left:left + SIZE[0]]
    out[:part.shape[0], :part.shape[1]] = part

    return out


def grown(light):
    """The upper end of the root let into the bark: it comes out of it streak by streak, not at one line."""
    rows = np.arange(SIZE[1])[:, None] + AT[1]
    share = np.clip((rows - WITHIN) / (CLEAR - WITHIN), 0, 1)
    streaks = noise(SIZE, (2.4, 13), 9) * 0.8 + 0.5

    return np.where(trunk() & (streaks > share * 1.5), np.nan, light)


def roots():
    """The light of the roots, and of the thin ends of those that pour down, which are laid over their outline."""
    light, ends = np.full(SIZE[::-1], np.nan), np.full(SIZE[::-1], np.nan)
    for i, way in enumerate(POURED):
        thick, thin = parted(curve(placed(way)))
        if thick is not None:
            limb(light, thick, 620 + i, 0.56, contrast=0.42, grain=0.12, ink=0.05, flow=True)

        if thin is not None:
            tail(ends, thin)
            rooted(ends, thin)

    over = np.full(SIZE[::-1], np.nan)
    limb(over, placed(OVER), 640, 0.62, contrast=0.4, grain=0.15, ink=0.12, flow=True)
    ends[~np.isnan(over)] = np.nan

    return np.where(np.isnan(over), light, grown(over)), ends


def lined(image):
    """In a dark line, but where the root still lies on the trunk: there it is bark on bark."""
    inked = np.asarray(outlined(image, TREE_BARK[0]))
    plain = np.asarray(image.convert('RGBA'))

    return Image.fromarray(np.where(trunk()[..., None], plain, inked))


def slab():
    left, top, wide, tall = SLAB
    bed = Bed(AT, SIZE)
    stone(bed, left + 4, top + tall - 1, 12, 7, -18, 63, lift=-0.4)
    stone(bed, left + wide / 2, top + tall / 2, wide, tall, 0, 57, 'band', lift=0.4)
    # the bowl's own shade on it
    bed.tone[top - AT[1] + 1:top - AT[1] + 3, left - AT[0] + 7:left - AT[0] + 20] -= 1.4

    return bed.picture()


def climb():
    light, ends = roots()
    out = Image.new('RGBA', SIZE)
    out.alpha_composite(slab())
    out.alpha_composite(lined(shown(light, TREE_BARK)))
    out.alpha_composite(shown(ends, TREE_BARK))
    out.alpha_composite(shown(mossy(np.where(trunk(), np.nan, light), 14, 0.42, 4), NEAR_LEAF))
    green = np.full(SIZE[::-1], np.nan)
    for start, end, row, seed in MATS:
        green = grown_over(green, start - AT[0], end - AT[0], row - AT[1], seed)

    for x, foot, size, seed in ((748, 154, 11, 3), (656, 206, 10, 8), (702, 206, 12, 5)):
        fern(green, x - AT[0], foot - AT[1], size, seed, 0.62)

    out.alpha_composite(shown(green, NEAR_LEAF))
    out = sunlit(out, struck(SIZE, *AT, 'court'), shade=0.92)
    out.alpha_composite(treads(SIZE, AT))

    return onto(out, palette_of([out], 40))


CLIMB = {'field-climb': climb}
