"""How the summit's flood gets out through its last wall, no two ways the same: an old sandstone trough, a brick culvert with a
broken sill, and a place where the flood has burst the wall and washed its blocks out."""
import numpy as np

import pd_fx_falls as falls
from pd_kit_court import LATERITE, MOSS, WARM
from pd_kit_matter import cells, noise, shaded
from pd_rides_breach import edges, fallen, moved
from pd_rides_stage_water import spout, torn_fall

# across and down from the wall picture's corner
TROUGH = (70, 6, 74, 0.62)
CULVERT = dict(middle=134, sill=38, half=13, spring=6, ring=6)
BURST, BITTEN = (226, 25, 27, 19), 8
# from its middle: how far along, how broad, the row it goes over the sill on, how far it holds
STRANDS = ((-19, 5, 9, 26), (-9, 13, 11, 62), (8, 5, 11, 38))
# the course the culvert's water breaks on, and how far it falls from there
COURSE, FALL = 50, 104
SPRAY = np.array((226, 212, 176), float)


def arch(picture):
    """The culvert: a ring of bricks on edge round an opening, its back wall wet and dark, water lying on its sill."""
    middle, sill, half, spring, ring = (CULVERT[name] for name in ('middle', 'sill', 'half', 'spring', 'ring'))
    row, column = np.mgrid[0 : picture.shape[0], 0 : picture.shape[1]]
    across, up = column + 0.5 - middle, sill - row - 0.5

    turn = np.arctan2(np.maximum(up - spring, 0), across) * (half + ring / 2)
    along = np.where(up < spring, up + (across < 0) * 100, turn + 10)
    joint = np.floor(along / 4.6) != np.floor((along - 1) / 4.6)
    grain = noise(picture.shape[1::-1], (3, 3), 41) * 0.5
    own = np.random.default_rng(6).normal(0, 0.5, 400)[(np.floor(along / 4.6) + 20).astype(int) % 400]
    far = np.hypot(across, np.maximum(up - spring, 0) * 1.12)
    tone = 3.7 + own + grain - across / (half + ring) * 1.1 + (far > half + ring - 1.4) * 0.9 - joint * 2.4
    body = (up >= 0) & (row < sill)
    hole, round_it = body & (far < half), body & (far >= half) & (far < half + ring)
    lay(picture, round_it, tone, WARM)
    # inside: the drain's own far wall, a course or two of it, lighter toward the water that lies in it
    inner = 0.55 + 1.3 * np.clip(1 - up / 13, 0, 1) + grain * 0.7 - ((row % 6) == 0) * 0.5 + (across > half * 0.45) * 0.5
    lay(picture, hole, inner, LATERITE)
    picture[hole & (up < 3), :3] = (picture[hole & (up < 3), :3] * 0.35 + SPRAY * 0.45).astype(np.uint8)
    under = moved(round_it | hole, 2, 1) & ~round_it & ~hole & (row >= sill)
    picture[under, :3] = (picture[under, :3] * 0.6).astype(np.uint8)


def lay(picture, where, tones, colours):
    picture[where, :3] = colours[np.clip(tones.round().astype(int), 0, len(colours) - 1)][where]


def burst(picture, place):
    """The blocks whose middles lie in it are gone: behind them the wall's own core, darker the deeper, blocks still
    hanging on over it in shade, the sill washed smooth and bright."""
    gone = fallen(place, BURST, BITTEN)
    row, column = np.mgrid[0 : picture.shape[0], 0 : picture.shape[1]]
    # the core is rubble in small lumps, not laid in courses as the face is
    lumps = shaded(cells((72, 48), (7, 5), 45, sizes=0.4, warp=1.5), dict(base=1.25, joint=0.5, joint_tone=0.0, round=1.0, own=0.45))
    core = lumps[row % 48, column % 72] + (row - BURST[1]) / BURST[3] * 0.5
    lay(picture, gone, np.minimum(core, 2.4), LATERITE)
    for reach, share in ((7, 0.6), (3, 0.5)):
        shade = gone & (moved(~gone, reach, 0) | moved(~gone, 0, reach // 2))
        picture[shade, :3] = (picture[shade, :3] * share).astype(np.uint8)
    ends = edges(gone)
    worn = noise(picture.shape[1::-1], (6, 5), 46)
    for mask, tone in ((moved(ends['under'], 1, 0) & ~gone & (worn > -0.5), 4), (moved(ends['right'], 0, 1) & ~gone & (worn > 0.1), 4)):
        picture[mask, :3] = WARM[tone]
    over = moved(ends['over'], -1, 0) & ~gone
    picture[over, :3] = LATERITE[0]

    return gone


def wept(picture, rng, middle, row, half, long):
    """What the water has left down the wall under a drain: a dark wet tongue, moss along its sides."""
    for column in range(middle - half, middle + half + 1):
        share = 1 - abs(column - middle) / (half + 1)
        down = int(long * (0.45 + 0.55 * share) * rng.uniform(0.75, 1.0))
        stain = picture[row : row + down, column]
        stain[..., :3] = (stain[..., :3] * 0.72).astype(np.uint8)
        if share < 0.55 and rng.random() < 0.6:
            tuft = int(rng.integers(2, 9))
            start = row + int(rng.integers(0, max(1, down // 2)))
            steps = np.clip(3 - np.arange(tuft) // 2, 0, 3)
            spot = picture[start : start + tuft, column]
            spot[..., :3] = MOSS[steps[: len(spot)]]


def drains(picture, place):
    rng = np.random.default_rng(29)
    wept(picture, rng, CULVERT['middle'], CULVERT['sill'], 15, 96)
    wept(picture, rng, BURST[0] - 4, BURST[1] + 10, 19, 70)
    spout(picture, TROUGH)
    arch(picture)
    burst(picture, place)

    return picture


def poured(out, water, left, top):
    tall, wide = min(water.shape[0], out.shape[0] - top), water.shape[1]
    spot, water = out[top : top + tall, left : left + wide], water[:tall]
    spot[water[..., 3] > 0] = water[water[..., 3] > 0]


def running(width, tall, frame):
    """What comes out of the three: a thread from the trough; a broad sheet from the culvert that breaks white on the course
    under it and goes on wider and torn; and out of the burst wall three strands of their own lengths over the broken sill."""
    out = np.zeros((tall, width, 4))
    x, wide, row, reach = TROUGH
    poured(out, torn_fall((wide, 80), 80 * reach, frame, x), x, row)

    middle, sill = CULVERT['middle'], CULVERT['sill']
    poured(out, falls.column(19, COURSE - sill + 1, frame, seed=61), middle - 9, sill - 1)
    poured(out, torn_fall((27, FALL - COURSE + 34), 74, frame, 62), middle - 13, COURSE + 2)
    foam = falls.froth(34, 7, frame, 63)
    poured(out, foam, middle - 17, COURSE - 6)

    for left, broad, start, holds in STRANDS:
        poured(out, torn_fall((broad, holds + 20), holds, frame, 70 + left), BURST[0] + left, BURST[1] + start)

    return np.asarray(falls.picture(out))
