"""A place where the shaft's wall has fallen in, whole stones at a time, and the eye goes through to what lies beyond at its
own slower pace (a layer behind the shaft, `phnom-da-fall.js`, `phnom-da-hoist.js`): the broken wall's own thickness round
it, its edges lit from outside, chips on its sill and drips or roots over its head."""
import numpy as np

from pd_kit_cave import ROCK
from pd_kit_drips import spikes
from pd_kit_matter import noise
from pd_rides_matter import edges

# how deep the wall is, seen under the head and at the side turned from the eye, and on the sill
THICK = dict(over=9, right=7, left=3, under=4)


def fallen(place, spot, seed):
    """The stones whose middles lie in the hole: `(middle column, row, half across, half down)`, its outline bitten."""
    column, row, across, down = spot
    turn = np.arctan2(place['y'] - row, place['x'] - column)
    bite = noise((64, 8), (9, 8), seed)[0][((turn / (2 * np.pi)) * 64).astype(int) % 64]

    return np.hypot((place['x'] - column) / across, (place['y'] - row) / down) < 1 + bite * 0.24


def moved(mask, down, across):
    out = np.zeros_like(mask)
    height, width = mask.shape
    out[max(down, 0):height + min(down, 0), max(across, 0):width + min(across, 0)] = mask[
        max(-down, 0):height - max(down, 0), max(-across, 0):width - max(across, 0)]

    return out


def depth_in(gone, reach):
    """For each pixel of the hole how far in from its head, sides and sill it lies (`reach` or more is open)."""
    out = {}
    for name, (down, across) in dict(over=(1, 0), under=(-1, 0), left=(0, 1), right=(0, -1)).items():
        depth = np.full(gone.shape, reach)
        wall = ~gone
        for step in range(reach, 0, -1):
            depth[gone & moved(wall, down * step, across * step)] = step
        out[name] = depth

    return out


def broken_through(picture, place, spot, light, seed):
    """Cuts the hole: open where the eye goes through, the wall's own thickness round that, dark at its head and lit by
    `light` on its sill and its far side."""
    gone = fallen(place, spot, seed)
    ragged = noise((picture.shape[1], picture.shape[0]), (5, 4), seed + 1)
    depth = depth_in(gone, 12)
    inner = np.zeros_like(gone)
    for name, thick in THICK.items():
        inner |= gone & (depth[name] <= thick + ragged * 2.4)

    lit = np.zeros(gone.shape)
    lit = np.maximum(lit, (depth['right'] <= THICK['right'] + 1) * 0.62)
    lit = np.maximum(lit, (depth['under'] <= THICK['under'] + 1) * 0.8)
    shade = np.where(depth['over'] <= THICK['over'] + 1, 0.34, 0.5 + lit * 0.6)[..., None]
    own = picture[..., :3].astype(float)
    side = own * shade + (np.array(light, float) - own) * (lit * 0.3)[..., None]
    out = picture.copy()
    out[inner, :3] = np.clip(side, 0, 255)[inner].astype(np.uint8)
    open_air = gone & ~inner
    out[open_air] = 0
    lipped(out, open_air, inner, light)
    fringed(out, gone, light)

    return out, open_air


def lipped(picture, open_air, inner, light):
    """The brink itself: a bright line where the light comes past the sill and the far side, a dark one at the head."""
    ends = edges(inner)
    sill = inner & moved(open_air, 1, 0) & ends['over']
    far = inner & moved(open_air, 0, 1) & ends['left']
    for mask, share in ((sill, 0.75), (far, 0.5)):
        own = picture[mask, :3].astype(float)
        picture[mask, :3] = (own + (np.array(light, float) - own) * share).astype(np.uint8)


def fringed(picture, gone, light):
    """The face of the wall round it: chipped edges catch the light under it, and lie in shade over it."""
    under, over = moved(gone, 1, 0) & ~gone, moved(gone, -1, 0) & ~gone
    own = picture[under, :3].astype(float)
    picture[under, :3] = (own + (np.array(light, float) - own) * 0.35).astype(np.uint8)
    picture[over, :3] = (picture[over, :3] * 0.6).astype(np.uint8)


def hung(picture, gone, seed, less=0.6):
    """Drips of the rock under the hole's head, some of them long."""
    strip, _ = spikes((256, 32), seed)
    head = moved(~gone, 1, 0) & gone
    for row, column in zip(*np.nonzero(head)):
        tones = strip[4:, column % 256]
        for down in np.flatnonzero(~np.isnan(tones)):
            if row + down < len(gone) and gone[row + down, column]:
                picture[row + down, column] = (*ROCK[int(np.clip(round(tones[down] - less), 0, 6))], 255)


def strewn(picture, open_air, colours, seed, share=0.34):
    """What fell and stayed: chips and heads of stone on the sill, no two alike."""
    rng = np.random.default_rng(seed)
    sill = moved(open_air, 1, 0) & ~open_air
    for row, column in zip(*np.nonzero(sill)):
        if rng.random() > share / 4:
            continue
        wide, tall = int(rng.integers(3, 8)), int(rng.integers(2, 6))
        for down in range(tall):
            half = wide / 2 * np.sqrt(1 - ((tall - down - 0.5) / tall) ** 2 * 0.92)
            for across in range(int(-half), int(half) + 1):
                y, x = row - tall + down, column + across
                if 0 <= y < len(picture) and 0 <= x < picture.shape[1]:
                    tone = 4 if down == 0 else 1 if across > half - 1.2 else 2 if down > tall / 2 else 3
                    picture[y, x] = (*colours[tone], 255)
