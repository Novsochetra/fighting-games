"""The dry baray: a bank of rust-red laterite rubble and packed earth in the morning sun, its pitted
stones lit orange on their upper left, under dry straw-gold grass worn through to the stone where
people walk; long roots, creepers and grass hang from its undercut sides."""
import numpy as np

from bc_kit_earth import packed, sunk, under_stones
from bc_kit_growth import mossed, recoloured, under_water
from bc_kit_hang import backed, far_teeth, shaded, teeth
from bc_kit_kerb import slabs
from bc_kit_light import lit, pitted
from bc_kit_rims import CELL, corners, feet, sides
from bc_kit_rubble import rubble
from bc_kit_strands import leafy, locks
from bc_kit_straw import marigolds, worn_through
from bc_kit_tones import calmed, paint, ramp, stacked
from bc_kit_turf import grown, shadow_under, tufts
from bc_kit_vines import roots

SIZE = (768, 272)
STONE = ramp('#1f3234', '#352c2a', '#532a22', '#712f1f', '#8f3b20', '#ad4b24', '#c9602b', '#e27d39', '#f5a351', '#ffd089')
OCHRE = ramp('#20322f', '#3a2e27', '#573a26', '#75502c', '#946935', '#b08142', '#c99a52', '#dfb56a', '#f1d08a', '#ffeab4')
EARTH = ramp('#22302e', '#3b2d28', '#553126', '#6e3925', '#863f25', '#9c4c29', '#b26033', '#ca7d48', '#e0a068')
DAMP = ramp('#18292b', '#27292a', '#3b2c27', '#503226', '#66402c', '#7c5035', '#936441', '#a97b52', '#bf9568', '#d5b184')
MOSS = ramp('#22383a', '#38503c', '#526744', '#70814c', '#94a05c', '#bcbc78')
STRAW = ramp('#2b3a33', '#4c4a32', '#715e34', '#97793a', '#bd9644', '#dbb352', '#f0cd6c', '#fbe597', '#fff5c8')
GREEN = ramp('#24403a', '#375540', '#506e45', '#71884a', '#97a254', '#c0bd68', '#e2d98c')
BARK = ramp('#3a2c26', '#5f4330', '#8d6643', '#bb925f', '#e3c288')
DARK = ramp('#1a2b2e', '#2c2c2b', '#402d27', '#563326', '#6e4029')
FLOWER = ramp('#506e45', '#b8521f', '#ee8a22', '#ffc23a', '#fff0a0')
SHADE = (26, 42, 44)

KINDS = [(60, 15, 9.6, 1.02), (900, 11, 7.4, 0.97), (2600, 7.6, 5.4, 0.95), (6000, 5, 4, 0.96)]
LIGHT = dict(body=4.8, own=0.85, broad=0.5, rough=0.5, round=2.9, fall=1.0, edge=1.7, foot=2.1, joint=0.9, quiet=0.62)
STONES = dict(
    light={**LIGHT, 'quiet': 0}, colours=STONE, shade=SHADE, glow=(255, 176, 96),
    side=dict(tall=(6, 23), deep=(9, 16), lit=0.7, dim=-0.9, wobble=0.1, square=3.2),
    foot=dict(wide=(8, 19), tall=(6, 11), dim=1.2, wobble=0.09, square=2.8),
)
BANK = dict(patch=(120, 44), line=0.3, stay=0.24)
SOIL = dict(bed=9, body=3.4, own=0.22, rough=0.75, line_dark=0.6, pebbles=420, holes=300)
CRUST = dict(wide=(9, 24), tall=(5, 8), wobble=0.05, square=4.4, cracks=0.2, light={**LIGHT, 'body': 6.2, 'own': 0.5, 'edge': 2, 'fall': 1.2, 'foot': 2.8, 'reach': 3, 'quiet': 0})
TURF = dict(
    mat=dict(least=4, locks=(6, 12), half=(1.8, 4.6), odd=0.2, light=6.7, fall=5.4, clump=0.9), fuzz=0.5,
    tufts=[dict(blades=(4, 8), tall=(4, 8), spread=1.9, back=(2.8, 5.2), front=(4.8, 7.6), every=(8, 30)),
           dict(blades=(8, 13), tall=(8, 14), spread=2.6, back=(2.4, 5.4), front=(5, 8), every=(70, 170))],
)
SPRIGS = dict(blades=(4, 8), tall=(4, 9), spread=2, back=(1.4, 3.4), front=(3, 5.8), every=(44, 130))
WORN = ((58, 30), (171, 22), (262, 44), (398, 26), (487, 34), (611, 24), (699, 38))
HEADS = ((20, 7), (24, 5), (29, 8), (146, 5), (150, 8), (345, 7), (349, 4), (354, 6), (452, 5), (571, 8), (576, 5), (580, 7), (672, 6), (676, 4))
HANG = dict(least=7, teeth=[(70, (30, 42), (13, 21)), (52, (18, 28), (9, 15)), (22, (10, 16), (5, 9))], fall=2.8, blunt=1.5, share=0.52)
BEHIND = dict(least=9, teeth=[(48, (26, 40), (9, 15)), (30, (14, 26), (6, 11))], blunt=1.4, share=0.45)
LOCKS = dict(count=9, blades=(5, 12), long=(17, 32), tone=5.4, fades=4.4, past=15, **{'from': (0, 2)})
THREADS = dict(count=34, cluster=(1, 5), long=(12, 34), tone=4.2, fades=2.4, forks=0.13, thick=True)
YOUNG = dict(tone=4.9, at=((78, 30), (84, 16), (168, 22), (268, 38), (273, 24), (360, 28), (438, 18), (516, 36), (521, 20), (596, 24), (684, 34), (690, 18)))
LEAVES = dict(tone=3.7, at=((34, 36), (41, 20), (132, 42), (214, 26), (221, 40), (309, 30), (317, 17), (402, 44), (468, 28), (476, 38), (560, 20), (633, 42), (641, 27), (722, 34)))


def wall():
    labels, earth = sunk(rubble(SIZE, KINDS, 3, joint=0.3, warp=1.5), BANK, 11)
    tones = calmed(pitted(lit(labels, LIGHT, 7), labels, 1500, 9))
    dry = recoloured(paint(tones, STONE), labels, tones - 0.4, OCHRE, 0.07, 5)
    soil = calmed(under_stones(packed(SIZE, SOIL, 13), labels, earth))
    dry[earth] = paint(soil, EARTH)[earth]
    damp = under_water(SIZE, 204, 16, 21)
    dry[damp] = paint(np.where(earth, soil, tones), DAMP)[damp]
    rows = np.arange(SIZE[1])[:, None]
    moss = mossed(labels, dict(patch=(16, 9), line=1.25, tone=2.6), 31, only=np.clip((rows - 186) / 40, 0, 1) * 0.5)

    return stacked(dry, paint(moss, MOSS))


def tops():
    out = {}
    for name, width, seed, ends in (('run', SIZE[0], 41, ''), ('l', CELL, 42, 'l'), ('r', CELL, 43, 'r'), ('one', CELL, 44, 'lr')):
        crust = calmed(slabs(width, CRUST, seed, ends))
        straw, green = grown(width, TURF, seed, ends), np.full((32, width), np.nan)
        flowers = green.copy()
        if name == 'run':
            straw = worn_through(straw, WORN, seed + 5)
            tufts(green, SPRIGS, 7)
            flowers = marigolds(width, HEADS, 3)
        art = stacked(paint(crust, STONE), paint(calmed(straw), STRAW), paint(green, GREEN), paint(flowers, FLOWER))
        out[name] = shadow_under(art, SHADE)

    return out


def fringe():
    height = 48
    field = rubble((SIZE[0], 96), [(40, 13, 9, 0.99), (1300, 8.6, 6.2, 0.95), (3800, 5.8, 4.5, 0.95)], 13, joint=0.3, warp=1.5)
    behind = far_teeth(field, BEHIND, height, 17)
    labels, keep, reach = teeth(field, HANG, height, 19)
    front = calmed(shaded(labels, keep, reach, {**LIGHT, 'body': 4.4, 'quiet': 0.2}, HANG, 23))
    behind[backed(keep | ~np.isnan(behind))] = 0
    solid = keep | ~np.isnan(behind)

    return [
        (paint(roots(solid, THREADS, 27), BARK), False), (paint(behind, DARK), True), (paint(front, STONE), True),
        (paint(locks(solid, LOCKS, 29), STRAW), False), (paint(leafy(solid.shape, LEAVES, 33), GREEN), False),
        (paint(leafy(solid.shape, YOUNG, 35), GREEN), False)]


def kit():
    return dict(tops=tops(), sides=sides(STONES, 51), corners=corners(STONES, 61), feet=feet(STONES, SIZE[0], 71),
                fill=wall(), fringe=fringe(), shade=SHADE, round=((3, 1), (4, 2, 1)))
