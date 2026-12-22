"""Water over edges that are walked: run-off on the terraces' stairs, one shelf's sheet and the streams
off the eaves.

    stair-0..3        24 x 16: one tread of 16 and its riser of 8, for stairs that climb to the
                      right; laid every (16, 8) the grains run on from step to step
    ledge-0..3        48 x 30: a film along a ledge and its fall of 22, white at the foot
    eave-0            8 x 64: one stream off thatch that breaks into beads as it falls
"""
import numpy as np

from pd_fx_falls import HALF, froth, lengthwise, under
from pd_fx_tools import FRAMES, SPILL, picture, wavy

LOOP = 24


def grain_along(length, frame, seed, grain=5):
    """Bright and dull lengths along a way the water takes, moving a quarter loop a frame."""
    line = np.roll(wavy((LOOP, 1), 1, grain, seed)[:, 0], LOOP // FRAMES * frame)

    return np.tile(line, length // LOOP + 1)[:length]


def tone_of(value):
    return 4 if value > 0.3 else 3 if value > -0.35 else 2


def bend(out_by, run, fall):
    """The way one strand takes from the lip's own corner (0, 0): level from the right, round the
    corner and down. The outer ones lie higher, turn wider and fall further out."""
    wide, deep, over = 2.4 + out_by * 0.9, 2.5 + out_by * 0.75, out_by * 0.45
    level = [(x, -over * min((run - x) / 6, 1)) for x in range(run, 0, -1)]
    turns = np.linspace(0, np.pi / 2, round((wide + deep) * 0.9))
    corner = [(-wide * np.sin(turn), deep * (1 - np.cos(turn)) - over) for turn in turns]
    drop = [(-wide, deep - over + down) for down in range(1, round(fall - deep + over) + 1)]

    return level + corner + drop


def bent(out, frame, lie):
    """A sheet that slides to the left, `lie['run']` pixels level, and bends down over the edge at
    (`lip`, `top`) for `fall` rows; its strands spread a little as they drop."""
    lip, top, run, fall, strands = (lie[name] for name in ('lip', 'top', 'run', 'fall', 'strands'))
    for strand in reversed(range(strands)):
        way = bend(strands - 1 - strand, run, fall)
        line = grain_along(len(way), frame, lie.get('seed', 60) + strand, 6)
        outer = strand in (0, strands - 1)
        for (x, y), light in zip(way, line):
            row, column = round(top + y), round(lip + x)
            if light > (-0.3 if outer else -1.4) and 0 <= row < out.shape[0]:
                tone = SPILL[tone_of(light + 0.1 - 0.25 * (strand == strands - 1))]
                out[row, column] = (*tone, HALF if outer else 255)

    return filled(out)


def filled(out):
    """Closes the single holes the strands leave as they fan out round the corner."""
    for _ in range(2):
        solid = out[..., 3] > 0
        near = sum(np.roll(solid, step, axis).astype(int) for axis in (0, 1) for step in (1, -1))
        out[~solid & (near >= 3)] = (*SPILL[3], 255)

    return out


def stair(frame):
    """The way of the water: 16 to the left along the tread, then 8 down the riser."""
    out = bent(np.zeros((16, 24, 4)), frame, {'lip': 7, 'top': 5, 'run': 16, 'fall': 8, 'strands': 5})

    return picture(under(out, froth(12, 5, frame, 64), 13))


def ledge(frame):
    """A sheet that slides to the left along a ledge and pours over its end."""
    out = np.zeros((30, 48, 4))
    bent(out, frame, {'lip': 17, 'top': 7, 'run': 30, 'fall': 21, 'strands': 9, 'seed': 71})

    return picture(under(out, froth(28, 9, frame, 81), 29))


def beads(out, x, frame, seed, tall):
    """One stream: a string for its first part, then beads that stretch apart, then drops."""
    rng = np.random.default_rng(seed)
    whole = round(tall * rng.uniform(0.3, 0.55))
    line = lengthwise(seed, 4, frame, out.shape[0])
    for row in range(tall):
        share = max(row - whole, 0) / max(tall - whole, 1)
        if line[row] > -0.9 + share * 1.9:
            out[row, x] = (*SPILL[4 if line[row] > 0.2 else 3], 255 if share < 0.6 else HALF)
            if row < whole * 0.7 and line[row] > 0.1:
                out[row, x + 1] = (*SPILL[2], HALF)

    return out


def eave(frame):
    out = beads(np.zeros((64, 8, 4)), 3, frame, 90, 64)

    return picture(beads(out, 5, frame, 91, 34))


def build():
    out = {'eave-0': eave(0)}
    for frame in range(FRAMES):
        out[f'stair-{frame}'] = stair(frame)
        out[f'ledge-{frame}'] = ledge(frame)

    return out
