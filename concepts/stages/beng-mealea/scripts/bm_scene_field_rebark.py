"""The stems of the painted giants drawn again over their roots: the paintings end under the screen's top, and
what was grown from their own rows showed where it had been joined. Bark in long streaks and folds, knots, pale
lichen; every tree its own."""
import numpy as np

from bm_kit_matter import noise

# how light a stem is across, from its lit edge to its far one, where the shade begins at 0.6
ROUND = ((0, 0.04, 0.1, 0.3, 0.5, 0.58, 0.64, 0.84, 0.96, 1), (0.52, 0.74, 0.95, 0.9, 0.8, 0.64, 0.46, 0.36, 0.28, 0.18))
SHADE_FROM = 0.6


def edges(light):
    solid = ~np.isnan(light)

    return solid.argmax(1), light.shape[1] - 1 - solid[:, ::-1].argmax(1)


def shade_edge(light, row):
    """How far across the painting's own shade begins, just under where it is taken over."""
    left, right = (side[row] for side in edges(light))
    rows = np.nan_to_num(light[row:row + 12, left:right + 1]).mean(0)
    run = np.convolve(np.pad(rows, 2, mode='edge'), np.ones(5) / 5, 'valid')
    dark = np.flatnonzero((run < 0.5) & (np.arange(len(run)) > len(run) * 0.35))

    return dark[0] / len(run) if len(dark) else 0.62


def folded(out, across, wide, seed, count):
    """Grooves the roots begin as, high up the stem: a dark line that wanders, its right lip lit."""
    random = np.random.default_rng(seed)
    height = out.shape[0]
    for _ in range(count):
        top, at = random.uniform(0.1, 0.75) * height, random.uniform(0.14, 0.86)
        for row in range(int(top), height):
            here = at + 0.05 * np.sin(row / 23 + at * 9)
            step = np.abs(across[row] - here) * wide[row]
            out[row] = np.where(step < 0.6, out[row] - 0.2, out[row])
            lip = np.abs(across[row] - here - 1.3 / wide[row]) * wide[row] < 0.6
            out[row] = np.where(lip, out[row] + 0.09, out[row])

    return out


def knotted(out, across, wide, seed, count):
    """Eyes where a bough came off: a dark hollow, bark swollen round it."""
    random = np.random.default_rng(seed + 9)
    rows = np.arange(out.shape[0])[:, None]
    for _ in range(count):
        at, row, size = random.uniform(0.22, 0.6), random.uniform(0.32, 0.8) * len(rows), random.uniform(2.8, 4.2)
        far = np.hypot((across - at) * wide[:, None] / size, (rows - row) / (size * 1.5))
        out = np.where(far < 1.7, out + np.where((across - at) * wide[:, None] + (rows - row) * 0.5 < 0, 0.08, -0.12), out)
        out = np.where(far < 0.9, 0.3, out)
        out = np.where(far < 0.5, 0.1, out)

    return out


def lichened(out, across, size, seed):
    """Lichen in ragged patches, greener and a step darker than the bark it grows on."""
    patch = (noise(size, (8, 15), seed + 3) + 0.5 * noise(size, (2.4, 3.4), seed + 4))[:, :out.shape[1]]

    return np.where((patch > 0.34) & (across > 0.06), out - 0.13, out)


def rebarked(light, seed, until, knots=1, folds=4):
    """The painted tree from about the row `until` down, and a stem of its own over it."""
    height, width = light.shape
    size = (max(width, 16), height)
    left, right = edges(light)
    wide = (right - left + 1).astype(float)
    across = (np.arange(width)[None] - left[:, None]) / wide[:, None]
    down = np.arange(height)
    wander = noise((16, height), (16, 19), seed)[:, 0] * 0.09 * np.clip((until - down) / 30, 0, 1)
    begins = shade_edge(light, until) + wander
    # the round of the stem, its shade moved to where the painting has its own
    place = np.where(across < begins[:, None], across / begins[:, None] * SHADE_FROM,
                     SHADE_FROM + (across - begins[:, None]) / (1 - begins[:, None]) * (1 - SHADE_FROM))
    out = np.interp(place, *ROUND)
    streaks = noise(size, (2.1, 24), seed + 1)[:, :width]
    out += 0.1 * np.round(streaks * 2) / 2 + np.where(noise(size, (1.4, 11), seed + 2)[:, :width] > 0.62, -0.13, 0)
    out = knotted(folded(lichened(out, across, size, seed), across, wide, seed, folds), across, wide, seed, knots)
    # the painting's folds run up into the stem one by one, none as far as the next
    seam = until + 15 * noise((size[0], 16), (2.4, 16), seed + 5)[0, :width] + 6 * np.sin(np.arange(width) * 0.9)

    # and its broad lit folds get the same long streaks, or they would lie flat beside the new bark
    painted = np.where(light > 0.62, light + 0.1 * np.round(streaks * 2) / 2 - 0.04, light)

    return np.where(np.isnan(light), np.nan, np.where(down[:, None] < seam[None], np.clip(out, 0.04, 1), painted))
