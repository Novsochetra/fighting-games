"""The Carved Gallery's kit, `bc-gallery`: the wall's own plinth. A worn slab over a roll and a fillet, as
the paintings `tile-gallery-*` have it, chipped and mossy in its joints; under it rough old blocks of
every size, grey-buff, with rust-orange and pale-green lichen; broken blocks, ferns and weed below."""
import numpy as np

from bc_kit_shade_edges import CELL, art_of
from bc_kit_shade_growth import crusts, cushion, fern, ledge_moss, on_faces, tuft
from bc_kit_shade_hang import broken_blocks
from bc_kit_shade_lay import ashlar
from bc_kit_shade_matter import calmed, paint, ramp, sheet_of, stacked
from bc_kit_shade_moulding import moulding
from bc_kit_shade_stones import each, pile, shaded
from bc_kit_shade_tops import ENDS, WIDE, cast, kit_of
from bc_kit_shade_wear import cracked, drilled

BUFF = ramp('#1d343b', '#2a474c', '#405c5a', '#5a7068', '#768576', '#949c86', '#b3b397', '#d1caaa', '#eee4c5')
WARM = ramp('#1d343b', '#2a474c', '#465c58', '#636f64', '#818270', '#9d987f', '#baaf92', '#d6c9a8', '#eee4c5')
COOL = ramp('#1d343b', '#2a474c', '#3d5b5b', '#567069', '#70867a', '#8d9d8b', '#adb59d', '#cccbae', '#eee4c5')
STONE = np.array([BUFF, WARM, COOL])
RUST = ramp('#6e4030', '#9a5430', '#c47a38', '#e0a656')
PALE = ramp('#6f8f78', '#94b08e', '#bccaa6', '#dce0bf')
MOSS = ramp('#24423f', '#365646', '#51704a', '#74894f', '#9aa55e', '#c2c281')
ROOT = ramp('#2a474c', '#4c6460', '#75827a', '#a3a690', '#cbc7a6')
RAMPS = (BUFF, WARM, COOL, RUST, PALE, MOSS, ROOT)
SHADE = (31, 58, 65)
SIZE = (WIDE, 256)

SPEC = dict(
    seed=140, base=4.2, joint=0.7, outline=0.4, rough=1.0, round=0.7, broad=0.5, shy=0.45, own=0.4, mix=(0.6, 0.22, 0.18), chips=0.25, tilt=0.7, lean=1.6,
    corner=(1.6, 4), wides=(4, 5, 6, 7, 8, 9, 10, 12), small=0.3,
    long=(14, 17), short=(10, 14), quoin=(1.2, 2.8), feet=(10, 22), lit_side=0.6, dark_side=0.9, under=0.9, glow=(238, 228, 197),
)


def wall():
    stones = pile(SIZE, ashlar(SIZE, 3, SPEC), 17, warp=0.9, joint=1.0)
    tones = calmed(shaded(stones, SPEC))
    tones = drilled(cracked(tones, stones, 0.24, 4), stones, 0.1, 5)
    rust, pale = on_faces(crusts(SIZE, 6, 60), stones, 0.4, 7), on_faces(crusts(SIZE, 8, 95, (1.4, 3.4)), stones, 0.5, 9)
    moss = ledge_moss(stones, 10, 0.3, (1.2, 3.6))

    return stacked(paint(tones, STONE, each(stones, 'kind')), paint(pale, PALE), paint(rust, RUST), paint(moss, MOSS), paint(joint_ferns(), MOSS))


def joint_ferns():
    out, random = sheet_of(*SIZE), np.random.default_rng(12)
    for x, y in ((70, 40), (212, 96), (338, 22), (431, 118), (560, 60), (676, 104), (128, 150), (300, 170), (620, 176), (742, 34), (490, 205), (30, 222)):
        fern(out, (x, y), int(random.integers(8, 13)), random)

    return out


def dressing(seed):
    """What lies on the slab and in its joints along a whole run: moss, tufts, crusts of lichen."""
    random = np.random.default_rng(seed)
    size = (WIDE, CELL * 2)
    moss, tufts = sheet_of(*size, 2)
    for x, half, drop in ((22, 5, 4), (31, 3, 7), (118, 6, 5), (171, 3, 3), (246, 7, 6), (255, 3, 9), (330, 4, 3), (377, 5, 6), (468, 8, 5), (520, 3, 4),
                          (593, 6, 7), (602, 4, 4), (661, 4, 3), (735, 6, 5)):
        cushion(moss, (x, CELL), half, drop, random)
    for x, count, tall in ((27, 4, 5), (121, 5, 6), (250, 5, 7), (335, 3, 4), (380, 4, 5), (471, 5, 6), (597, 4, 6), (664, 3, 4), (738, 4, 6)):
        tuft(tufts, x, CELL, (count, tall), random)
    faces = np.arange(CELL * 2)[:, None] >= CELL + 1
    rust, pale = crusts(size, seed + 1, 15, (0.8, 2.0)), crusts(size, seed + 2, 26, (1.0, 2.6))
    under = np.arange(CELL * 2)[:, None] < CELL + 6

    return [paint(np.where(faces & under, pale, np.nan), PALE), paint(np.where(faces & under, rust, np.nan), RUST), paint(moss, MOSS), paint(tufts, MOSS)]


def top(key, seed):
    ends = ENDS[key]
    art = art_of((moulding(CELL if ends else WIDE, seed, ends), 0), STONE)

    return cast(stacked(art, *([] if ends else dressing(seed + 9))), SHADE)


def tread(key, seed):
    """A free step half a block thick: the slab alone, its underside in shade."""
    ends = ENDS[key]
    tones = moulding(CELL if ends else WIDE, seed, ends)[CELL:].copy()
    tones[6], tones[7:] = 1.6, np.nan
    tones[7] = np.where(np.isnan(tones[0]), np.nan, 0.6)

    return art_of((tones, 0), STONE)


def kit():
    tops = {key: top(key, 201 + i * 20) for i, key in enumerate(ENDS)}
    return dict(kit_of(SPEC, STONE, SHADE, tops), treads={key: tread(key, 301 + i) for i, key in enumerate(ENDS)}, fill=wall(),
                fringe=broken_blocks(SPEC, STONE, MOSS, ROOT))
