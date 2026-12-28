"""The long causeway: big worn honey-grey sandstone blocks of three heights under a pale broken kerb,
ochre lichen on them, sage moss in their joints; dripping weed and ferns under their arches."""
import numpy as np

from bc_kit_ashlar import ashlar
from bc_kit_growth import mossed, recoloured, under_water
from bc_kit_hang import backed, beards, far_teeth, shaded, teeth
from bc_kit_kerb import beard, cushions, slabs
from bc_kit_light import cracked, lit
from bc_kit_marks import bedded, broken_corners, lichens, pegged, streaked
from bc_kit_rims import CELL, corners, feet, sides
from bc_kit_strands import ferns, leafy, locks
from bc_kit_tones import calmed, paint, ramp, stacked
from bc_kit_turf import shadow_under, tufts
from bc_kit_vines import roots

SIZE = (768, 272)
STONE = ramp('#1b3338', '#30474a', '#505f5a', '#727664', '#918f74', '#aba486', '#c2b998', '#d6cdac', '#e8e0c4', '#fbf5de')
HONEY = ramp('#1e3436', '#384844', '#5f624e', '#867d59', '#a59366', '#bda777', '#d1bc8a', '#e2d0a1', '#f0e3bd', '#fdf6da')
COOL = ramp('#1a3239', '#2f474e', '#4c5f62', '#6b7a76', '#879387', '#a0a99a', '#b7beac', '#cdd1be', '#e2e4d1', '#f6f6e6')
WET = ramp('#142d34', '#21434a', '#315652', '#496a5e', '#64806d', '#80997f', '#9db194', '#b8c8ab', '#d2dcc4', '#eaf0dd')
MOSS = ramp('#1d3a3a', '#2f5343', '#4a6b48', '#6b8450', '#8f9d60', '#b6b978', '#d9d596')
OCHRE = ramp('#7d5a34', '#a9712f', '#c98f3d', '#e2b35c', '#f2d38c')
PALE = ramp('#8d9a86', '#b9c2ab', '#dde2cd', '#f3f4e4')
FERN = ramp('#1f3f3c', '#335a44', '#53774a', '#7d944e', '#abb25c', '#d5cf7c')
BARK = ramp('#33423e', '#5c5f4f', '#8a8464', '#b5a97c', '#dbcf9f')
DARK = ramp('#142c33', '#1e3d43', '#2d5152', '#42675f')
SHADE = (22, 46, 52)
TIDE = 188

LIGHT = dict(body=5.0, own=0.6, broad=0.5, rough=0.5, round=1.5, fall=0.45, edge=1.7, foot=2.9, joint=0.9, reach=3, quiet=0.45, calm=(90, 60))
BOND = dict(wide=(15, 46), beds=(8, 10), deep=(0.33, 0.55, 0.12), waver=1.1, worn=2)
STONES = dict(
    light={**LIGHT, 'quiet': 0}, colours=STONE, shade=SHADE, glow=(255, 240, 200),
    side=dict(tall=(8, 26), deep=(9, 16), lit=0.6, dim=-0.9, wobble=0.04, square=5),
    foot=dict(wide=(10, 28), tall=(7, 12), dim=1.2, wobble=0.05, square=4.6),
)
KERB = dict(wide=(18, 48), tall=(7, 10), wobble=0.025, square=8, cracks=0.3, light={**LIGHT, 'body': 6.6, 'own': 0.4, 'edge': 1.9, 'fall': 1.0, 'foot': 3.4, 'quiet': 0})
SPRIGS = dict(blades=(3, 7), tall=(3, 8), spread=1.6, back=(1.4, 3.4), front=(3, 5.6), every=(38, 120))
PADS_UP = ((34, 5, 2), (97, 4, 2), (168, 8, 3), (239, 5, 2), (301, 4, 2), (377, 6, 2), (452, 5, 2), (529, 7, 3), (600, 4, 2), (664, 5, 2), (731, 4, 2))
HANG = dict(least=11, teeth=[(96, (30, 42), (17, 27)), (70, (19, 28), (11, 18)), (34, (11, 16), (7, 12))], fall=2.8, blunt=1.9, share=0.52)
BEHIND = dict(least=14, teeth=[(64, (24, 38), (11, 18)), (36, (15, 24), (8, 13))], blunt=1.8, share=0.5)
BEARD = dict(count=38, half=(3, 8), long=(7, 17), tone=4.4, fall=4.2, **{'from': (2, 13)})
WEED = dict(count=30, blades=(3, 9), long=(14, 34), tone=4.8, fades=4.2, past=14, **{'from': (2, 9)})
THREADS = dict(count=14, cluster=(1, 3), long=(9, 24), tone=3.8, fades=2.2, forks=0.1)
FERNS = ((22, 8, 12), (71, 6, 15), (130, 10, 11), (186, 7, 14), (243, 9, 12), (299, 6, 15), (366, 10, 12), (420, 7, 14), (489, 8, 11), (547, 6, 15), (603, 9, 13), (668, 7, 15), (735, 9, 12))
LEAVES = dict(tone=3.4, at=((46, 38), (53, 22), (155, 42), (222, 27), (331, 44), (338, 24), (455, 34), (517, 22), (524, 41), (638, 30), (700, 44), (708, 26)))


def wall():
    labels = broken_corners(ashlar(SIZE, BOND, 5), 0.16, 12)
    tones = pegged(bedded(lit(labels, LIGHT, 7), labels, 0.1, 8), labels, 0.2, 9)
    tones = calmed(cracked(streaked(tones, labels, 130, 10), labels, 0.1, 11))
    dry = recoloured(paint(tones, STONE), labels, tones, HONEY, 0.3, 6)
    dry = recoloured(dry, labels, tones, COOL, 0.2, 16)
    wet = under_water(SIZE, TIDE, 12, 23)
    dry[wet] = paint(tones - 0.4, WET)[wet]
    rows = np.arange(SIZE[1])[:, None]
    moss = mossed(labels, dict(patch=(17, 8), line=1.12, tone=2.8), 33, only=np.clip((rows - 158) / 44, 0, 1) * 0.6)
    rust = lichens(SIZE, dict(groups=34, rows=(0, 180), many=(1, 6), spread=9, radius=(1.8, 5.6), tone=1.8), 35)
    pale = lichens(SIZE, dict(groups=30, rows=(0, 182), many=(1, 4), spread=8, radius=(1.8, 4.6), tone=1.4), 36)
    rust[labels == 0] = pale[labels == 0] = np.nan

    return stacked(dry, paint(pale, PALE), paint(rust, OCHRE), paint(moss, MOSS))


def crusts(kerb, seed):
    """Ochre lichen on the kerb's face, never on the line one walks."""
    width = kerb.shape[1]
    found = lichens((width, 32), dict(groups=width // 48, rows=(19, 24), many=(1, 4), spread=6, radius=(1.4, 3.2), tone=1.6), seed + 9)
    found[:18] = found[25:] = np.nan
    found[np.isnan(kerb) | (kerb < 3)] = np.nan

    return found


def tops():
    out = {}
    for name, width, seed, ends in (('run', SIZE[0], 41, ''), ('l', CELL, 42, 'l'), ('r', CELL, 43, 'r'), ('one', CELL, 44, 'lr')):
        kerb = calmed(slabs(width, KERB, seed, ends))
        green = beard(kerb, dict(long=5.5, share=0.2, tone=4.2, fall=3.8), seed + 3)
        plants = np.full((32, width), np.nan)
        if name == 'run':
            tufts(plants, SPRIGS, 7)
            plants = np.where(np.isnan(plants), cushions(width, PADS_UP, 9), plants)
        art = stacked(paint(kerb, HONEY), paint(crusts(kerb, seed), OCHRE), paint(green, MOSS), paint(plants, MOSS))
        out[name] = shadow_under(art, SHADE, (165, 120, 70, 35))

    return out


def fringe():
    height = 48
    field = ashlar((SIZE[0], 96), dict(wide=(9, 28), beds=(6, 9), deep=(0.4, 0.45, 0.15), waver=1.4, worn=2), 15)
    behind = far_teeth(field, BEHIND, height, 17)
    labels, keep, reach = teeth(field, HANG, height, 19)
    front = calmed(shaded(labels, keep, reach, {**LIGHT, 'body': 4.7, 'quiet': 0.2}, HANG, 23))
    behind[backed(keep | ~np.isnan(behind))] = 0
    solid = keep | ~np.isnan(behind)
    shape = solid.shape

    return [
        (paint(roots(solid, THREADS, 27), BARK), False), (paint(locks(solid, {**WEED, 'tone': 3.4}, 28), MOSS), False),
        (paint(behind, DARK), True), (paint(front, STONE), True), (paint(beards(solid, BEARD, 29), MOSS), False),
        (paint(locks(solid, {**WEED, 'count': 17}, 30), MOSS), False), (paint(ferns(shape, FERNS, 31), FERN), False),
        (paint(leafy(shape, LEAVES, 33), FERN), False)]


def kit():
    return dict(tops=tops(), sides=sides(STONES, 51), corners=corners(STONES, 61), feet=feet(STONES, SIZE[0], 71),
                fill=wall(), fringe=fringe(), shade=SHADE, round=((1,), (3, 1)))
