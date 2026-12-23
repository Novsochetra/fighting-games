"""The heart of the second screen: the silk-cotton tree on the corner of the gallery. Its trunk goes up out of
the picture, a bough of it carries the raiders' shelf, and its roots go down behind the court and the great
fallen blocks (what of them lies over the blocks is in bm_scene_field_climb.py)."""
import numpy as np

from bm_art import onto, outlined, palette_of
from bm_kit_matter import noise
from bm_scene_field_bark import FOOT, trunk
from bm_scene_field_crown import CROWN, boughs, leaves
from bm_scene_field_heaps import mossy, shown
from bm_scene_field_light import struck, sunlit
from bm_scene_field_roots import limb
from bm_scene_field_shaft import cleaned
from bm_scene_field_tails import grown_over, rooted
from bm_scene_field_tones import NEAR_LEAF, TREE_BARK

# the picture's upper left corner in the zone, and the row the roots go into the ground on
AT, SIZE = (440, 0), (340, 206)
GROUND = 192
# the trunk's first column in the picture
STAND = 91
# where the beam strikes it hardest: the middle, and half the size of that
CORE = (158, 112, 14, 34)
BOUGHS = [
    [(180, 92, 10), (196, 76, 8), (216, 63, 5.6), (246, 53, 4.4), (276, 46, 3.4), (304, 32, 2.2), (322, 22, 1.2)],
    [(262, 50, 2.4), (278, 60, 1.8), (292, 63, 1)],
    [(166, 82, 9), (152, 66, 7), (132, 52, 5), (104, 42, 3.4), (74, 36, 2.4), (46, 22, 1.4)],
    [(110, 44, 2.4), (92, 54, 1.8), (76, 58, 1)],
    [(184, 54, 7), (196, 40, 5.6), (216, 22, 4), (240, 6, 3), (250, -8, 2)],
]
MASSES = [
    (172, 6, 60, 17), (60, 14, 52, 17), (284, 12, 50, 18), (112, 10, 40, 15), (232, 10, 34, 13), (34, 36, 30, 13),
    (84, 33, 25, 10), (74, 56, 17, 7), (306, 38, 27, 12), (292, 63, 14, 6), (250, 30, 17, 8),
]
# the roots that swell out of the folds of its foot, in the zone's columns and rows, (x, y, half its width): where they
# go over the court's paving they are a piece of their own, laid before the road
TOES = [
    [(624, 104, 3), (623, 126, 4.6), (621, 146, 6), (617, 166, 6.4), (612, 181, 5), (604, 190, 3.2), (600, 199, 2), (593, 208, 1)],
    [(610, 96, 3), (608, 120, 5), (603, 142, 7), (596, 162, 7.4), (585, 178, 5.8), (570, 187, 3.8), (558, 190, 2.4), (549, 198, 1.2)],
    [(610, 184, 3), (613, 192, 2), (611, 201, 1.2)],
    [(574, 185, 3), (571, 195, 2), (576, 203, 1.1)],
    [(592, 172, 3), (590, 184, 2.8), (584, 192, 2), (585, 198, 1)],
]
PAVING, TOE_AT, TOE_SIZE = 178, (544, 168), (84, 42)
GAPS = [(136, 24, 9, 7), (212, 30, 8, 6), (268, 32, 8, 5), (58, 27, 7, 4), (104, 20, 6, 4)]


def lit_patch(light):
    """The day on its trunk where the beam meets it, whole in the middle, its ends drawn out along the flutes."""
    y, x = np.mgrid[0:light.shape[0], 0:light.shape[1]]
    away = np.abs(y - 112) / 38 + 0.5 * along_flutes(5)

    return (x < STAND + 86) & (away < 0.9)


def along_flutes(seed):
    return noise(SIZE, (2.6, 22), seed)


def through_leaves():
    """Where the beam is broken by the crown it comes through: whole low on the trunk, only long flecks under the leaves."""
    rows = np.arange(SIZE[1])[:, None]

    return along_flutes(12) + 0.3 * noise(SIZE, (4, 9), 13) > np.interp(rows, (34, 58, 84, 108), (1.1, 0.6, 0, -1.4))


def tempered(light):
    """All that the beam makes gold but its very core a step down, or the whole foot of the tree is one lemon sheet."""
    y, x = np.mgrid[0:light.shape[0], 0:light.shape[1]]
    core = np.hypot((x - CORE[0]) / CORE[2], (y - CORE[1]) / CORE[3]) + 0.4 * along_flutes(9) < 1

    return np.where((light > 5.4 / 6) & (y > 58) & ~core, 5 / 6, light)


def toes(light, at):
    """The roots of its foot laid over what is there: the hollow between two of its folds is where they come out."""
    for i, way in enumerate(TOES):
        limb(light, [(x - at[0], y - at[1], half) for x, y, half in way], 700 + i, 0.6, contrast=0.42, grain=0.16, ink=0.1, flow=True)

    return light


def toes_before():
    """Their ends over the moss of the court, down among its stones to the water: the same roots as behind the road, in
    the same light, so no eye finds where the one picture takes over from the other."""
    light = toes(np.full(TOE_SIZE[::-1], np.nan), TOE_AT)
    light[:PAVING - TOE_AT[1]] = np.nan
    out = outlined(shown(light, TREE_BARK), TREE_BARK[0])
    # no dark line across them where they begin
    out.paste(shown(light, TREE_BARK).crop((0, 0, TOE_SIZE[0], PAVING - TOE_AT[1] + 2)), (0, 0))
    rows = np.arange(TOE_SIZE[1])[:, None] + TOE_AT[1]
    flecks = noise(TOE_SIZE, (9, 7), 12) > -0.1
    out = sunlit(out, struck(TOE_SIZE, *TOE_AT, 'court') & flecks & (rows < GROUND + 8), shade=0.9)
    moss = mossy(np.where(rows < GROUND + 1, np.nan, light), 11, 0.34, 3)
    ends = np.full(light.shape, np.nan)
    for way in TOES:
        rooted(ends, np.array([(x - TOE_AT[0], y - TOE_AT[1], half) for x, y, half in way[-2:]], float))

    out.alpha_composite(shown(ends, TREE_BARK))
    moss = grown_over(moss, 571 - TOE_AT[0], 591 - TOE_AT[0], 202 - TOE_AT[1], 3)
    out.alpha_composite(shown(np.clip(moss, 0, 1), NEAR_LEAF))

    return onto(out, palette_of([out], 24))


def bark():
    light = np.full(SIZE[::-1], np.nan)
    whole = trunk()
    part = cleaned(whole[FOOT + 1 - GROUND:])
    light[:GROUND, STAND:STAND + part.shape[1]] = part

    return light


def mossed(light):
    """Moss on the backs of its roots only: the trunk over them is dry."""
    moss = mossy(light, 7, 0.6, 6)
    moss[:128] = np.nan

    return moss


def joined(light, arms):
    """The boughs grow out of the trunk: over it they show only near its sides, the bark closing round them."""
    rows = np.arange(SIZE[1])[:, None]
    solid = ~np.isnan(light)
    left, right = solid.argmax(1)[:, None], SIZE[0] - 1 - solid[:, ::-1].argmax(1)[:, None]
    column = np.arange(SIZE[0])[None]
    deep = 7 + 3 * np.sin(rows * 0.7) + 2 * np.sin(rows * 1.9)
    grown = ~np.isnan(arms) & (~solid | (column < left + deep) | (column > right - deep))

    return np.where(grown, arms, light)


def great_tree():
    light = bark()
    stem = toes(joined(light, boughs(SIZE, BOUGHS, 410)), AT)
    out = outlined(shown(tempered(stem), TREE_BARK), TREE_BARK[0])
    out.alpha_composite(shown(mossed(light), NEAR_LEAF))
    out = sunlit(out, struck(SIZE, *AT, 'court') & through_leaves(), lit_patch(light) & through_leaves(), shade=0.9)
    out.alpha_composite(shown(leaves(SIZE, MASSES, GAPS, 88), CROWN))

    return onto(out, palette_of([out], 40))
