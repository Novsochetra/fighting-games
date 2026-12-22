"""What the rain and the flood do to the Laterite Cut's back walls, in the walls' own tones, so no
colour comes in that is not on their ramp: seeps down from the moss, the band the rain keeps washed
under a lip, the damp the flood draws up the foot, and the shade under an overhang."""
import numpy as np

from pd_fx_tools import wavy
from pd_hill_kit import picture_of, rgba
from pd_zone_cut_stone import LEAF, MOSS

DAMP = 154
TIDE = 164


def slow_tones(shape, tops, seed, damped=1.0):
    """Light and dark over whole yards of the face, the washed band under each lip, the damp foot
    (`damped`, how much of it) and the pale line an older flood left there, broken."""
    rows = np.arange(shape[0])[:, None]
    depth = rows - tops[None]
    tones = wavy(shape, 30, 120, seed) * 0.5 + wavy(shape, 9, 34, seed + 1) * 0.2
    washed = 5 + wavy((8, shape[1]), 11, 8, seed + 2)[0] * 3
    tones += 0.85 * ((depth > 1) & (depth < washed[None]))
    damp = DAMP + wavy((8, shape[1]), 34, 8, seed + 3)[0] * 5 + wavy((8, shape[1]), 5, 8, seed + 6)[0] * 3
    tones -= damped * (0.9 * (rows > damp[None]) + 0.6 * (rows > damp[None] + 13))
    line = TIDE + np.round(wavy((8, shape[1]), 40, 8, seed + 4)[0] * 2)
    left = wavy((8, shape[1]), 14, 8, seed + 5)[0] > -0.1
    tones += 1.1 * ((rows == line[None]) & left[None])

    return tones


def stepped(pixels, mask, steps, ramp):
    """The stone under `mask` that many tones down its ramp; what is not of the ramp stays."""
    order = [tuple(tone) for tone in ramp]
    lower = {tone: ramp[max(i - steps, 0)] for i, tone in enumerate(order)}
    for row, column in np.argwhere(mask):
        tone = lower.get(tuple(pixels[row, column, :3]))
        if tone is not None:
            pixels[row, column, :3] = tone


def seep(shape, spot, rng):
    """Two masks of one wet streak from `(left, row, wide, long)`: its whole, ragged and split toward
    its foot, and its darker heart."""
    left, row, wide, long = spot
    whole, heart = np.zeros(shape, bool), np.zeros(shape, bool)
    for i in range(wide):
        side = 1 - abs((i + 0.5) / wide * 2 - 1)
        reach = round(long * (0.35 + 0.65 * side) * rng.uniform(0.6, 1.08))
        column = left + i
        if 0 <= column < shape[1]:
            whole[row:row + reach, column] = True
            if 0 < i < wide - 1 or wide < 3:
                heart[row:row + round(reach * rng.uniform(0.35, 0.7)), column] = True

    return whole, heart


def seeped(picture, spots, ramp, seed):
    """Wet streaks down the face, one tone down with a heart of two, a glint on a few of them."""
    pixels = rgba(picture)
    rng = np.random.default_rng(seed)
    for spot in spots:
        whole, heart = seep(pixels.shape[:2], spot, rng)
        stepped(pixels, whole, 1, ramp)
        stepped(pixels, heart, 1, ramp)
        if rng.random() < 0.5:
            column, row = spot[0] + spot[2] // 2, spot[1] + int(rng.integers(6, max(spot[3] // 2, 8)))
            if row + 4 < pixels.shape[0] and column < pixels.shape[1] and pixels[row, column, 3]:
                pixels[row:row + 4, column, :3] = ramp[4]

    return picture_of(pixels)


def runs_of(row):
    edges = np.flatnonzero(np.diff(np.concatenate([[0], row.astype(int), [0]])))

    return list(zip(edges[::2], edges[1::2]))


def seeps_under_moss(picture, ramp, seed, keep=0.92):
    """Under each tuft of moss or grass that hangs off a lip, the wet that runs out of it."""
    pixels = rgba(picture)
    rng = np.random.default_rng(seed)
    green = np.concatenate([MOSS, np.array(LEAF, float)])
    mossy = (np.abs(pixels[:, :, None, :3] - green[None, None]).sum(-1) == 0).any(-1)
    foot = np.where(mossy.any(0), mossy.shape[0] - np.argmax(mossy[::-1], 0), 0)
    spots = []
    for left, right in runs_of(foot > 0):
        x = left
        while x < right:
            wide = int(min(rng.integers(3, 8), right - x))
            if rng.random() < keep:
                spots.append((x, int(foot[x:x + wide].min()), wide, int(rng.integers(16, 58))))
            x += wide + int(rng.integers(2, 11))

    return seeped(picture, spots, ramp, seed + 1)


def overhung(picture, span, ramp, seed, steps=2):
    """The shade of a roof on the wall under it, `(left, right, row, reach)`: two tones down, then one,
    its foot and its sides broken."""
    left, right, row, reach = span
    pixels = rgba(picture)
    columns = np.arange(right - left)
    side = np.minimum(columns, right - left - 1 - columns)
    lie = wavy((8, right - left), 18, 8, seed)[0] * 5 + wavy((8, right - left), 5, 8, seed + 1)[0] * 2
    for share, by in ((1.0, 1), (0.62, steps - 1)):
        mask = np.zeros(pixels.shape[:2], bool)
        for i, column in enumerate(range(left, right)):
            foot = row + round((reach * share + lie[i]) * min(1, 0.35 + side[i] / 12))
            if 0 <= column < mask.shape[1]:
                mask[row:max(foot, row), column] = True
        stepped(pixels, mask, by, ramp)

    return picture_of(pixels)
