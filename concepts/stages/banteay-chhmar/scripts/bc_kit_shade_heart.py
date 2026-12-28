"""The Fallen Heart's kit, `bc-heart`: huge blocks of dark-sage stone fallen on each other at small tilts,
darker ones showing in the gaps between them, moss thick on their upper edges, pale silver fig roots
running over and between them (paintings `tile-heap-*`); a deep lip of moss on top, long beards of moss and
curtains of roots below. A line of bronze light lies on what faces the thin sun."""
import numpy as np

from bc_kit_shade_edges import CELL, art_of
from bc_kit_shade_growth import crusts, fern, ledge_moss, on_faces, tuft
from bc_kit_shade_hang import curtains
from bc_kit_shade_lay import tumble
from bc_kit_shade_matter import calmed, noise, paint, ramp, sheet_of, stacked
from bc_kit_shade_roots import root
from bc_kit_shade_seams import seam_root
from bc_kit_shade_stones import each, pile, shaded
from bc_kit_shade_tops import ENDS, WIDE, cast, kit_of
from bc_kit_shade_wear import cracked, drilled

SAGE = ramp('#132c35', '#1a3a42', '#294a4e', '#3d5c59', '#567065', '#738872', '#959f82', '#bcae7e', '#ecd294')
GREY = ramp('#132c35', '#1a3a42', '#2a4a4c', '#415c57', '#5c7166', '#7b8874', '#9da086', '#c2ae80', '#ecd294')
STONE = np.array([SAGE, GREY])
MOSS = ramp('#17383d', '#234b43', '#345e49', '#4c714e', '#6d8953', '#a3ab66', '#e2d08c')
SILVER = ramp('#1a3a42', '#3b5a5c', '#66807a', '#98a998', '#c5cdb6', '#eee9cb')
PALE = ramp('#54786a', '#7b9a7f', '#a5b795', '#cdd0a9')
RAMPS = (SAGE, GREY, MOSS, SILVER, PALE)
SHADE = (18, 48, 58)
SIZE = (WIDE, 256)

SPEC = dict(
    seed=540, base=4.1, joint=0.3, outline=0.2, rough=0.8, round=0.9, shy=0.55, own=0.42, mix=(0.62, 0.38), chips=0.35, tilt=0.8, lean=2.2, lean_by=9, small=0.22,
    corner=(2.5, 6), quoin=(2, 4.5),
    wides=(5, 6, 8, 9, 10, 11, 12, 13), cuts=((16,), (9, 7), (16,), (16,), (6, 10), (16,), (16,), (10, 6)),
    long=(14, 17), short=(10, 14), feet=(12, 24), lit_side=0.4, dark_side=0.9, under=1.0,
    glow=(196, 190, 130),
)
BEHIND = dict(SPEC, base=2.0, joint=0.1, rough=0.5, round=0.5, edge=0.9, turn=0.9, wides=(5, 6, 7, 8))


def wall():
    back = pile(SIZE, tumble(SIZE, 25, BEHIND, 6), 27, warp=1.0, joint=1.2)
    front = pile(SIZE, tumble(SIZE, 5, SPEC), 7, warp=1.0, joint=1.2)
    tones = drilled(cracked(calmed(shaded(front, SPEC)), front, 0.16, 8), front, 0.06, 9)
    gap = front['deep'] < -0.6
    tones[gap] = calmed(shaded(back, BEHIND))[gap]
    pale = on_faces(crusts(SIZE, 11, 90, (1.2, 3.2)), front, 0.5, 12)
    layers = paint(pale, PALE), paint(ledge_moss(front, 10, 0.44, (2.0, 6.0)), MOSS), paint(roots(front), SILVER), paint(ferns(), MOSS)

    return stacked(paint(tones, STONE, np.where(gap, 0, each(front, 'kind'))), *layers)


def roots(front):
    """A few great roots, thinner ones between them, all along the joints of the heap."""
    out, random = sheet_of(*SIZE), np.random.default_rng(33)
    for x, y, rows, thick, forks in ((40, 6, 150, 3.4, 3), (118, 120, 84, 1.5, 1), (176, 0, 96, 1.7, 1), (246, 40, 170, 3.0, 2), (322, 150, 90, 1.4, 1), (372, 4, 110, 2.2, 2),
                                     (452, 96, 130, 2.8, 2), (520, 0, 80, 1.5, 1), (588, 30, 190, 3.6, 3), (662, 140, 84, 1.6, 1), (716, 8, 120, 2.0, 2),
                                     (76, 60, 70, 1.2, 0), (210, 130, 110, 2.4, 1), (288, 0, 60, 1.2, 0), (418, 60, 76, 1.3, 0), (556, 140, 100, 2.2, 1), (690, 70, 64, 1.1, 0)):
        seam_root(out, front, (x, y), dict(rows=rows, thick=thick, forks=forks), random)

    return out


def ferns():
    out, random = sheet_of(*SIZE), np.random.default_rng(14)
    for x, y in ((58, 44), (124, 130), (205, 84), (284, 118), (370, 66), (446, 104), (505, 140), (612, 60), (690, 122), (740, 30), (330, 170), (90, 190), (560, 186)):
        fern(out, (x, y), int(random.integers(9, 15)), random)

    return out


def mat_of_moss(width, seed, ends=''):
    """The walked top: a bulging mat, five to fourteen rows deep, its hem in lobes, darker between them; a
    row of light along the line itself and bronze on its best places."""
    x = np.arange(width)
    size = (max(width, 64), CELL * 2)
    lobes = noise(size, (13, 40), seed)[0][:width] * 2.6 + noise(size, (5, 40), seed + 1)[0][:width] * 1.8
    drop = noise(size, (54, 40), seed + 2)[0][:width] * 2.8
    hem = CELL + 6.5 + lobes + drop
    crown = CELL - np.round(np.clip(noise(size, (9, 40), seed + 3)[0][:width] * 2.4, 0, 2)).astype(int)
    if ends:
        bend = np.array([5, 2, 1, 0, 0, 0, 0, 0] + [0] * 8)
        crown = CELL + np.maximum(bend if 'l' in ends else 0, bend[::-1] if 'r' in ends else 0)
    rows = np.arange(CELL * 2)[:, None]
    share = (rows - crown) / np.maximum(hem - crown, 1)
    clump = noise(size, (6, 4), seed + 4)[:, :width] + 0.6 * noise(size, (3, 2), seed + 5)[:, :width]
    tones = 5.0 - share * 3.8 + np.where(clump > 0.45, 1.0, 0) - np.where(clump < -0.5, 1.0, 0) + lobes * 0.12
    tones = np.where(rows == crown, 6.0 + clump * 0.5, np.where(rows == crown + 1, np.maximum(tones, 4.8), tones))
    tones = np.where(rows >= hem - 1, np.minimum(tones, 0.8), tones)

    return np.where((rows >= crown) & (rows <= hem) & (rows < CELL * 2 - 1), tones, np.nan), x


def over_edge(seed):
    """Roots that lie along the top and go down over the edge, tufts and little ferns on the moss."""
    random = np.random.default_rng(seed)
    limbs, leaves = sheet_of(WIDE, CELL * 2, 2)
    for x, heading, thick in ((74, 0.1, 2.2), (196, 0.9, 1.6), (318, 0.12, 2.6), (441, 0.86, 1.9), (560, 0.14, 1.5), (669, 0.88, 2.4)):
        root(limbs, (x, CELL - 1 + thick), dict(long=44, thick=thick, heading=heading * np.pi, forks=2, bend=0.12, pull=0.07, until=CELL * 2 - 4), random)
    for x, count, tall in ((16, 4, 5), (52, 5, 7), (131, 4, 5), (172, 5, 8), (244, 3, 4), (286, 5, 6), (372, 4, 5), (402, 5, 7),
                           (497, 4, 5), (530, 5, 7), (612, 4, 6), (641, 3, 4), (718, 5, 7), (752, 4, 5)):
        tuft(leaves, x, CELL, (count, tall), random, 1.8)
    for x, size in ((106, 9), (228, 8), (352, 10), (468, 8), (586, 9), (700, 8)):
        fern(leaves, (x, CELL - 1), size, random, up=True)

    return paint(limbs, SILVER), paint(leaves, MOSS)


def top(key, seed):
    ends = ENDS[key]
    tones, _ = mat_of_moss(CELL if ends else WIDE, seed, ends)
    layers = [paint(tones, MOSS)] if ends else [paint(tones, MOSS), *over_edge(seed + 9)]

    return cast(stacked(*layers), SHADE, (150, 104, 62, 30))


def tread(key, seed):
    ends = ENDS[key]
    art = top(key, seed)[CELL:].copy()
    art[art[..., 3] < 255] = 0
    under = SPEC['base'] - 1.4
    tones = np.full((CELL, art.shape[1]), np.nan)
    tones[3:7] = np.array([under, under - 0.3, under - 0.8, 0.4])[:, None] + noise((max(64, art.shape[1]), 8), (5, 3), seed)[:4, :art.shape[1]] * 0.6
    if ends:
        tones[3:, 0 if 'l' in ends else -1] = np.nan
    art[8:] = 0

    return stacked(art_of((tones, 0), STONE), art)


def kit():
    tops = {key: top(key, 601 + i * 20) for i, key in enumerate(ENDS)}

    return dict(kit_of(SPEC, STONE, SHADE, tops), treads={key: tread(key, 701 + i) for i, key in enumerate(ENDS)}, fill=wall(),
                fringe=curtains(SPEC, STONE, MOSS, SILVER))
