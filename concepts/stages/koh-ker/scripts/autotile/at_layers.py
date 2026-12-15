"""Koh Ker's painted layers mended for the autotile ground (quality round 1, fixes 8, 9, 20):

- `tiers-far`, the far tier over the Lower Tiers: solid far stone with a broken top and crumbling
  ends, not a ruled pale slab;
- `tiers-wall`, the honey wall behind them: its gaps and its empty start (windows of sky under
  the far tier) filled with the same wall at full height;

The mends are run by `at_layers_run.py`.
"""
import numpy as np


def profile(width, chooser, low, high, periodic=False):
    # a broken top: runs of courses at uneven heights, with single fallen blocks between
    out, x = np.zeros(width, dtype=int), 0
    while x < width:
        run = chooser.randrange(10, 46)
        out[x:x + run] = chooser.randrange(low, high)
        notch = x + chooser.randrange(0, run)
        out[notch:notch + chooser.randrange(3, 8)] += chooser.randrange(2, 5)
        x += run
    if periodic:
        out[-24:] = np.linspace(out[-24], out[0], 24).astype(int)

    return out


def broken_top(values, drop, lit=1.18):
    # each column loses `drop` pixels off its top; the new top is one clean sunlit row in the
    # band's own stone, so a broken top reads as blocks and not as speckle
    out = values.copy()
    rows = np.where(values[..., 3].any(axis=1))[0]
    band = values[rows[0]:rows[0] + 6][values[rows[0]:rows[0] + 6, :, 3] > 0][:, :3]
    sunlit = np.clip(np.median(band, axis=0) * lit, 0, 255).astype(np.uint8)
    for x in range(values.shape[1]):
        solid = np.where(out[:, x, 3] > 0)[0]
        if not solid.size:
            continue

        cut = min(solid[0] + drop[x], solid[-1])
        out[:cut, x, 3] = 0
        out[cut, x, :3] = sunlit

    return out


def crumbling(width, left, right, chooser, reach=28, height=30, block=6):
    # extra drop toward each end of a band in a broken stair of whole blocks, not a slant
    out = np.zeros(width, dtype=int)
    steps = reach // block
    for i in range(reach):
        fall = int(height * (steps - i // block) / steps) + chooser.randrange(0, 2)
        out[min(width - 1, left + i)] = max(out[min(width - 1, left + i)], fall)
        out[max(0, right - i)] = max(out[max(0, right - i)], fall)

    return out


def extent(values):
    columns = np.where(values[..., 3].any(axis=0))[0]

    return columns[0], columns[-1]


def full_columns(values, share=0.9):
    rows = values[..., 3].any(axis=1)
    fill = (values[rows][..., 3] > 0).mean(axis=0)

    return fill >= share * fill.max()


def gaps(values):
    # columns the wall does not fill to its full height: the gaps and their ragged painted ends
    solid = full_columns(values)
    left, right = extent(values)
    found, x = [], left
    while x <= right:
        if not solid[x]:
            start = x
            while not solid[x]:
                x += 1
            found.append((start, x))
        x += 1

    return found


def filled(values, chooser):
    # every gap, and the empty start before the wall, takes the wall beside it at full height with
    # a top broken only a course or so: no window of sky opens under the far tier
    out = values.copy()
    left, _ = extent(values)
    full = full_columns(values)
    for start, end in [(0, left), *gaps(values)]:
        width = end - start
        source = next(x for x in (end + 8, start - width - 8, end + 40, start - width - 40)
                      if 0 <= x and x + width <= len(full) and full[x:x + width].all())
        out[:, start:end] = values[:, source:source + width]
        drop = np.zeros(out.shape[1], dtype=int)
        drop[start:end] = profile(width, chooser, 0, 4)
        out = broken_top(out, drop)

    return out


def solid_stone(values, contrast=1.25, value=0.94):
    # a far stone tier, not a pale haze: its own colours pressed apart a step and darkened
    out = values.astype(np.float64)
    solid = out[..., 3] > 0
    mean = out[solid][:, :3].mean(axis=0)
    out[solid, :3] = (mean + (out[solid, :3] - mean) * contrast) * value

    return np.clip(np.rint(out), 0, 255).astype(np.uint8)


def seated(values, rows=8):
    # the far tier's foot carried down behind the tier wall's broken top, so no sky slits under it
    out = values.copy()
    for x in range(values.shape[1]):
        solid = np.where(values[:, x, 3] > 0)[0]
        if solid.size:
            foot = solid[-1]
            out[foot + 1:foot + 1 + rows, x] = values[foot, x]

    return out


def far_tier(values, chooser):
    left, right = extent(values)
    drop = profile(values.shape[1], chooser, 0, 9) + crumbling(values.shape[1], left, right, chooser)

    return solid_stone(broken_top(seated(values), drop))
