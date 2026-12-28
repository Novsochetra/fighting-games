"""The bed of the dry baray: pale cracked clay with its plates curling in the sun, blocky mud under it
and the first laterite below; dry stalks, a green shoot, a snail's shell. A second top for `bc-baray`."""
import numpy as np

from bc_kit_baray import DAMP, GREEN, SHADE, STONES, STRAW, THREADS
from bc_kit_clay import clods, shells, skin
from bc_kit_growth import under_water
from bc_kit_hang import backed, far_teeth, shaded, teeth
from bc_kit_light import lit, pitted
from bc_kit_rims import CELL, corners, feet, sides
from bc_kit_rubble import rubble
from bc_kit_strands import locks
from bc_kit_tones import calmed, noise, paint, ramp, stacked
from bc_kit_turf import shadow_under, tufts
from bc_kit_vines import roots

SIZE = (768, 272)
CLAY = ramp('#2c393a', '#50483f', '#77604a', '#99795a', '#b5946c', '#cbad82', '#dfc69c', '#efddb8', '#fbf0d4')
SILT = ramp('#2a3535', '#483c36', '#69503f', '#87674c', '#a07d5b', '#b7946c', '#ccac82', '#e0c69c', '#efdcb8')
STONE = ramp('#22302f', '#3a2f2c', '#56392e', '#734631', '#8e5638', '#a76a45', '#be8258', '#d39c70', '#e6ba90', '#f6d9b4')
SHELL = ramp('#8f8878', '#d6ccb4', '#fffaec')
BARK = ramp('#3a2f2a', '#6b5440', '#977a58', '#c2a479')
DARK = ramp('#1f2c2d', '#33312e', '#4c3f36', '#665142')

MUD = dict(body=4.6, own=0.42, cloud=0.7, rough=0.34, shut=-0.1)
BLOCKS = [(420, 15, 10, 1.04), (1500, 10, 7, 0.98), (3200, 6, 5, 0.97)]
SKIN = dict(wide=(7, 23), thick=(5, 8), curls=0.75, light=7, cracks=(7, 19))
LIGHT = {**STONES['light'], 'body': 4.6, 'round': 2.2, 'edge': 1.4}
CLODS = {**STONES, 'light': LIGHT, 'colours': CLAY, 'glow': (255, 236, 190),
         'side': dict(tall=(5, 17), deep=(8, 14), lit=0.4, dim=-0.8, wobble=0.12, square=3.4),
         'foot': dict(wide=(7, 18), tall=(5, 9), dim=1.4, wobble=0.11, square=3)}
KINDS = [(30, 14, 8, 1.02), (900, 9, 6, 0.97), (3000, 5.6, 4.2, 0.96)]
SHOOTS = [dict(blades=(2, 5), tall=(3, 6), spread=1.2, back=(1.4, 3.4), front=(3, 5.4), every=(60, 150)),
          dict(blades=(2, 5), tall=(4, 9), spread=2.2, back=(3, 5), front=(4.4, 7), every=(50, 140))]
HANG = dict(least=5, teeth=[(80, (20, 32), (11, 18)), (44, (12, 20), (7, 12)), (24, (8, 13), (4, 8))], fall=3, blunt=1.5, share=0.52)
BEHIND = dict(least=7, teeth=[(52, (20, 30), (9, 14)), (32, (10, 20), (6, 10))], blunt=1.4, share=0.45)
LOCKS = dict(count=11, blades=(2, 6), long=(8, 18), tone=4.8, fades=4, past=8, **{'from': (0, 4)})


def wall():
    silt = paint(calmed(clods(rubble(SIZE, BLOCKS, 3, joint=0.2, warp=2.4), MUD, 3)), SILT)
    labels = rubble(SIZE, KINDS, 5, joint=0.3, warp=1.5)
    tones = calmed(pitted(lit(labels, LIGHT, 7), labels, 700, 9))
    rows = np.arange(SIZE[1])[:, None]
    stone = noise(SIZE, (70, 30), 13) * 9 + noise(SIZE, (11, 9), 14) * 5 + rows > 208
    silt[stone] = paint(tones - 0.4, STONE)[stone]
    damp = under_water(SIZE, 224, 14, 21) & stone
    silt[damp] = paint(tones - 0.4, DAMP)[damp]
    left = shells(SIZE, 46, 15)
    left[stone] = np.nan

    return stacked(silt, paint(left, SHELL))


def tops():
    out = {}
    for name, width, seed, ends in (('run', SIZE[0], 41, ''), ('l', CELL, 42, 'l'), ('r', CELL, 43, 'r'), ('one', CELL, 44, 'lr')):
        clay = calmed(skin(width, SKIN, seed, ends))
        green, dry = np.full((32, width), np.nan), np.full((32, width), np.nan)
        if name == 'run':
            tufts(green, SHOOTS[0], 7)
            tufts(dry, SHOOTS[1], 11)
        art = stacked(paint(clay, CLAY), paint(dry, STRAW), paint(green, GREEN))
        out[name] = shadow_under(art, SHADE, (110, 60))

    return out


def fringe():
    height = 38
    field = rubble((SIZE[0], 96), [(60, 11, 7, 0.99), (1800, 7, 5, 0.95), (3800, 5, 4, 0.95)], 13, joint=0.3, warp=1.6)
    behind = far_teeth(field, BEHIND, height, 17)
    labels, keep, reach = teeth(field, HANG, height, 19)
    front = calmed(shaded(labels, keep, reach, {**LIGHT, 'body': 4}, HANG, 23))
    behind[backed(keep | ~np.isnan(behind))] = 0
    solid = keep | ~np.isnan(behind)

    return [
        (paint(roots(solid, {**THREADS, 'count': 26, 'tone': 3, 'long': (10, 26)}, 27), BARK), False), (paint(behind, DARK), True),
        (paint(front, SILT), True), (paint(locks(solid, LOCKS, 29), STRAW), False)]


def kit():
    return dict(tops=tops(), sides=sides(CLODS, 51), corners=corners(CLODS, 61), feet=feet(CLODS, SIZE[0], 71),
                fill=wall(), fringe=fringe(), shade=SHADE, round=((2, 1), (4, 2, 1)))
