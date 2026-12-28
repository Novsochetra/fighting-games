"""The sanctuary's terrace: pale honey sandstone cut into lotus mouldings, calm and exact, its short
shade a crisp teal. Its bands are tied to the world's rows and come round every 128, as the pieces of a
side do, so the profile of a pier's edge is the profile of the very bands that run into it."""
import numpy as np

from bc_kit_growth import mossed
from bc_kit_kerb import cushions
from bc_kit_lotus import petals, round_tones, slab, split
from bc_kit_marks import lichens
from bc_kit_mould import BANDS, CUT, PLAIN, SIZE, TURN, bands
from bc_kit_rims import CELL
from bc_kit_tones import calmed, noise, paint, ramp, stacked

STONE = ramp('#17343b', '#2c4a4d', '#56675d', '#84856a', '#aa9f7a', '#c8ba8e', '#dfd1a6', '#f0e5c0', '#fbf4d8', '#fffdf0')
WARM = ramp('#17343b', '#2f4a4a', '#5f6655', '#91825d', '#b89c6c', '#d2b67f', '#e5cd98', '#f3e2b6', '#fcf2d2', '#fffdf0')
MOSS = ramp('#24433f', '#3f5c49', '#667852', '#929a62', '#bfbd80')
LICHEN = ramp('#a98f5c', '#d0a95a', '#ecd08c')
SHADE = (23, 52, 59)

HEADS = ((58, 5, 2), (203, 6, 2), (331, 4, 2))


def worn(tones):
    """Centuries of rain, very light: broad stretches a shade off, a hairline crack here and there."""
    rough = noise(SIZE, (4, 3), 5) * 0.32 + noise(SIZE, (70, 40), 6) * 0.35

    return calmed(split(np.where(tones > 2.6, tones + rough, tones), 22, (6, 26), 7))


def wall():
    tones = worn(bands()[0])
    warm = noise(SIZE, (64, 26), 8) + noise(SIZE, (12, 9), 9) * 0.3 > 0.34
    art = np.where(warm[..., None], paint(tones, WARM), paint(tones, STONE))
    gold = lichens(SIZE, dict(groups=9, rows=(0, 256), many=(1, 4), spread=7, radius=(1.5, 3.2), tone=1), 11)
    gold[tones < 2.6] = np.nan
    moss = mossed((tones > 2.4).astype(int), dict(patch=(22, 7), line=1.5, tone=2.4), 12)

    return stacked(art, paint(gold, LICHEN), paint(moss, MOSS))


def side(hand):
    """The mouldings' ends: they stand out and step back, lit on the left of a pier, dark on its right."""
    tones, back = bands()
    near = np.arange(CELL)
    out = np.full((TURN, CELL), np.nan)
    for row in range(TURN):
        solid = near >= back[row]
        tone = np.full(CELL, np.median(tones[row]))
        rim = near - back[row]
        turn = np.select([rim == 0, rim == 1], [1.6, 0.5], 0) if hand == 'l' else np.select([rim == 0, rim == 1, rim == 2], [-3.6, -2, -1], 0)
        out[row] = np.where(solid & (near < 6), np.maximum(tone + turn * (tone > 2), 0.6), np.nan)

    return paint(out if hand == 'l' else out[:, ::-1], STONE)


def top(width, seed, ends):
    """The slab one walks on and the petals under it, as they lie over the terrace's first 16 rows."""
    walk = slab(width, (9, *BANDS[0][3]['tones'][1:]), (26, 58), PLAIN, seed) if width > CELL else np.tile(np.array(BANDS[0][3]['tones'], float)[:, None], (1, width))
    out = np.full((32, width), np.nan)
    out[16:22], out[22:32] = walk, petals(width, 10, CUT if width > CELL else {**CUT, 'holds': (1, 0, 0, 0)}, seed + 1)
    out[16] = np.maximum(out[16], 7)
    near = np.arange(width)
    for hand, inward in (('l', near), ('r', width - 1 - near)):
        if hand not in ends:
            continue

        out[16:21, inward == 0] += 0.8 if hand == 'l' else -3
        out[16, inward == 0] = out[21:32, inward < 1] = np.nan

    return out


def tops():
    out = {}
    for name, width, seed, ends in (('run', SIZE[0], 41, ''), ('l', CELL, 42, 'l'), ('r', CELL, 44, 'r'), ('one', CELL, 46, 'lr')):
        green = cushions(width, HEADS, 9) if name == 'run' else np.full((32, width), np.nan)
        out[name] = stacked(paint(calmed(top(width, seed, ends)), WARM), paint(green, MOSS))

    return out


def foot():
    """What an underside ends on: a half round and a fillet, crisp, with its shade over it."""
    out = np.full((CELL, SIZE[0]), np.nan)
    out[6:16] = slab(SIZE[0], (1.4, 7, 5.4, 1.4, *round_tones(5, 7, 3), 1), (30, 64), PLAIN, 71)

    return paint(out, STONE)


def corner(name, art):
    """A corner of the wall: over a top the mouldings hide it, at a foot they turn it."""
    hand = name[1]
    out = side(hand)[24:24 + CELL].copy()
    if name[0] == 'b':
        cell = art[:, :CELL].copy()
        near = np.arange(CELL) if hand == 'l' else CELL - 1 - np.arange(CELL)
        cell[:, near < 1] = 0
        face = np.where(near == 0, 6.6 if hand == 'l' else 2.4, 5.4)
        out = stacked(paint(np.tile(np.where(near < 8, face, np.nan), (CELL, 1)), STONE), cell)

    return out


def fringe():
    """The archivolt: short voussoirs along the curve of an arch, a little moss and a root or two on them."""
    band_tones = (1.2, 1.2, 1.2, 1.2, 7.8, 6.2, 5.8, 5.4, 4.8, 3, 1)
    out = slab(SIZE[0], band_tones, (8, 13), {**PLAIN, 'own': 0.6}, 81)
    out[:3] = np.nan
    green = np.full((len(band_tones) + 6, SIZE[0]), np.nan)
    random = np.random.default_rng(83)
    for x in (31, 36, 118, 123, 129, 214, 289, 294, 352):
        long = int(random.integers(4, 9))
        for row in range(long):
            green[8 + row, (x + (row > 3)) % SIZE[0]] = 3.4 - row * 0.32
            if row < 3:
                green[8 + row, (x + 1) % SIZE[0]] = 2.2
    tall = np.full((6, SIZE[0]), np.nan)

    return [(paint(np.concatenate([out, tall]), STONE), True), (paint(green, MOSS), False)]


def spandrel():
    """Plain stone behind the archivolt, clear where it still lies over the mouldings of its own step."""
    out = slab(SIZE[0], [5.2] * 20, (18, 40), PLAIN, 91)
    out[:5] = np.nan

    return paint(out, STONE)


def kit():
    feet = foot()

    return dict(tops=tops(), sides={hand: side(hand) for hand in 'lr'}, corners={name: corner(name, feet) for name in ('tl', 'tr', 'bl', 'br')},
                feet=feet, fill=wall(), fringe=fringe(), spandrel=spandrel(), shade=SHADE, round=((), ()), deep_top=True)
