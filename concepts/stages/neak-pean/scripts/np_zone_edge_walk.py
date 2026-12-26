"""The bare laterite walk between the Gallop's jetty and its turf bank: a kerb of whole stones out of the wall's
painting (../chatgpt/rework/e-wall.png), each of another width, laid into the dyke kit's long top and its fill."""
import numpy as np
from PIL import Image

import np_zone_edge_age as age
import np_zone_edge_stone as stones
from np_art import graded
from np_kit_sheet import CELL
from np_settle import settled

# (the world column a stone begins at, its spot in the painting, how it has aged), from the jetty to the turf
KERB = [(1434, (131, 99), 0), (1477, (130, 32), 2), (1493, (16, 187), 3), (1543, (18, 462), 0), (1574, (129, 345), 4)]
GROUND, WIDE = 184, 1536
# the lake's morning is cooler than the dyke's, and no rim glares in it
FEW = 0.045
GLARE, MORNING = 118, np.array([0.92, 0.92, 0.94])
JOINT = (30, 20, 18, 255)
# a tuft of the turf bank's own grass over a joint: its first column and row, and the painted patch's columns
# (both ends of one patch, so it is whole)
TUFT = (1564, 170, [*range(0, 9), *range(30, 48)])
PATCHES = (0, 74, 512, 91)
GRASS = {'multiply': (0.94, 0.96, 0.9), 'saturation': 0.8}
# the stones under the kerb, in the lake's shade
UNDER = np.array([0.62, 0.6, 0.58])


def weathered(stone, kind):
    """One tone for a whole stone, warm along the rim the low sun meets."""
    pixels = np.asarray(stone).copy()
    solid = pixels[..., 3] > 0
    rgb = pixels[..., :3].astype(float)
    sunny = np.clip(1.05 - np.arange(len(pixels)) / 9, 0, 1)[:, None, None]
    kept, by = age.AGES[kind]
    out = age.toned(rgb, kept + 0.12, by) * (1 - sunny) + age.toned(rgb, *age.SUN) * sunny
    light = np.maximum((out @ age.LIGHT)[..., None], 1)
    out *= np.where(light > GLARE, (GLARE + (light - GLARE) * 0.4) / light, 1) * MORNING
    pixels[solid, :3] = np.clip(out, 0, 255).round()[solid]

    return pixels


def columns_of(left, stone):
    return (left + np.arange(stone.shape[1])) % WIDE


def reach():
    return np.arange(KERB[0][0], KERB[-1][0] + 40) % WIDE


def under_kerb(fill):
    """The course the kerb lies on, darker, its joints between the kerb's own."""
    columns = reach()
    rows = slice(GROUND, GROUND + 2 * CELL)
    fill[rows, columns, :3] = (fill[rows, columns, :3] * UNDER).round()
    fill[GROUND:GROUND + 12, columns] = JOINT


def walked(fill):
    """The kit's 32 rows of top (what stands over the walk line, then the top itself) and the fill under it."""
    fill = fill.copy()
    under_kerb(fill)
    lip = np.zeros((CELL, WIDE, 4), np.uint8)
    lip[-1, reach()[2:]] = JOINT
    for left, spot, kind in KERB:
        stone = weathered(stones.stone(*spot), kind)
        columns = columns_of(left, stone)
        over, rest = stone[:1], stone[1:]
        lip[-1, columns] = np.where(over[..., 3:] > 0, over, lip[-1, columns])
        rows = slice(GROUND, GROUND + len(rest))
        fill[rows, columns] = np.where(rest[..., 3:] > 0, rest, fill[rows, columns])

    rows = slice(GROUND, GROUND + 2 * CELL)
    fill[rows, reach()] = np.asarray(settled(Image.fromarray(fill[rows, reach()]), FEW))

    return lip, fill


def tuft(columns=TUFT[2]):
    """The grass alone, without the red earth it stands on in the painting."""
    patches = settled(graded(stones.cut('edge-turf', 512, 40).crop(PATCHES), **GRASS), 0.035)
    grass = np.asarray(patches)[:, columns].copy()
    red, green, _, _ = (grass[..., i].astype(int) for i in range(4))
    grass[(green < red * 0.75) & (red > 60)] = 0

    return grass


def topped(run, wall):
    """The kit's long top (32 rows, the walk line on row 16) with the kerb in its place."""
    out = run.copy()
    lip, fill = walked(wall)
    columns = reach()
    out[:CELL, columns] = lip[:, columns]
    out[CELL:, columns] = fill[GROUND:GROUND + CELL, columns]

    grass = tuft()
    columns = columns_of(TUFT[0], grass)
    top = TUFT[1] - GROUND + CELL
    rows = slice(top, top + len(grass))
    out[rows, columns] = np.where(grass[..., 3:] > 0, grass, out[rows, columns])

    return out
