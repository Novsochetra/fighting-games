"""The Cave's two bare kits, both the cave kit's own boulders, their undersides hung with plain stone
teeth: `pd-cave-rock`, dry, its tops worn stone with grit where no water runs over them (the landing,
the cell floor), and `pd-cave-silt`, wet, under the mud the last flood left on it (the sump, the
squeeze, the sledge's ledge). Laid by the zone's `materials`."""
import numpy as np

from pd_kit_atlas import CELL, SCREEN, WALK, lay
from pd_kit_cave import EDGE, FILL, ROCK, SHADE, SPEC, WARM
from pd_kit_drips import spikes
from pd_kit_grass import shadow_under
from pd_kit_matter import calmed, cells, noise, paint, ramp, shaded
from pd_kit_parts import stone_parts
from pd_kit_strewn import recoloured

GRIT = ramp('#43392f', '#625544', '#83735b', '#9f8d6e', '#b5a280')
SILT = ramp('#2f2a24', '#443d30', '#5b523f', '#73694f', '#8c8263')
WET = ramp('#8f9890', '#b4bcb2')


def crust(width, seed, ends=''):
    """A worn top of the rock: a lit edge, two or three rows of stone under it, grit and pebbles."""
    random = np.random.default_rng(seed)
    out = np.full((32, width), np.nan)
    bumps = np.round(np.maximum(noise((64, 8), (9, 8), seed)[0][:width] * 1.4 + 0.4, 0)).astype(int)
    deep = 3 + np.round(noise((64, 8), (6, 8), seed + 1)[0][:width] * 1.5).astype(int)
    for x in range(width):
        near = min([9] + [x] * ('l' in ends) + [width - 1 - x] * ('r' in ends))
        top = WALK - bumps[x] + max(0, 3 - near)
        rows = np.arange(top, WALK + deep[x])
        out[rows, x] = 3.2 - (rows - top) * 0.55 + random.normal(0, 0.25, len(rows))
        out[top, x] = 4.3 + random.normal(0, 0.2)
        if random.random() < 0.16 and near > 2:
            out[top - 1, x] = random.choice((2.0, 3.6, 4.0))
    out[(out < 1.3) & ~np.isnan(out)] = 1.3

    return out


def mud(width, seed, ends=''):
    """Silt as the flood left it: a soft skin thicker in the hollows, let down over the edge in short
    tongues, darkest along its foot."""
    out = np.full((32, width), np.nan)
    soft = noise((64, 8), (16, 8), seed)[0][:width]
    long = 4 + np.round(soft * 1.6 + np.maximum(noise((64, 8), (5, 8), seed + 1)[0][:width], 0) * 4).astype(int)
    for x in range(width):
        near = min([9] + [x] * ('l' in ends) + [width - 1 - x] * ('r' in ends))
        top = WALK - (soft[x] > 0.35) + max(0, 3 - near)
        rows = np.arange(top, WALK + long[x])
        out[rows, x] = 2.9 - (rows - top) * 0.42 + soft[x] * 0.4
        out[top, x] = 3.7 + soft[x] * 0.5
        out[rows[-1], x] = 0.4

    return out


def grit_top(width, seed, ends=''):
    return shadow_under(paint(crust(width, seed, ends), GRIT), SHADE, (120, 60, 30))


def silt_top(width, seed, ends=''):
    """The mud, with the light lying on what water it still holds."""
    pixels = shadow_under(paint(mud(width, seed, ends), SILT), SHADE, (120, 60, 30))
    held = noise((64, 8), (11, 8), seed + 3)[0][:width] > 0.42
    for x in np.flatnonzero(held):
        pixels[WALK, x, :3] = WET[int(x % 5 > 1)]

    return pixels


def tuck(hand, top):
    cell = top(CELL, 93)[WALK:]
    x = np.arange(CELL) if hand == 'l' else CELL - 1 - np.arange(CELL)
    cell[np.arange(CELL)[:, None] > 4 - x[None] * 1.7] = 0

    return cell


def kit(top=grit_top):
    boulders = cells((SCREEN, 128), (19, 13), 12, sizes=0.45, warp=2.2)
    tones = calmed(shaded(boulders, FILL))
    fill = recoloured(paint(tones, ROCK), boulders, WARM, tones, 0.22, 3)
    tops = dict(run=top(64, 61), left=top(CELL, 62, 'l'), right=top(CELL, 63, 'r'), one=top(CELL, 64, 'lr'))
    parts = stone_parts(EDGE, ROCK, SHADE, SPEC, tops, dict(TL=tuck('l', top), TR=tuck('r', top)))
    rock, teeth = spikes((SCREEN, 32), 17)

    return dict(parts, fill=fill, fringe=lay(paint(calmed(rock), ROCK), paint(teeth - 0.8, WARM)))
