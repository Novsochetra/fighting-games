"""Roots, drawn: round, ridged along their length, lit on the upper left, thick where they come from and
thin where they end. Where they run is bm_kit_rubble_routes.py's to say."""
import numpy as np

from bm_kit_matter import LIGHT


def tapered(long, wide, born=10, dies=0.6):
    """How wide a root is along its length: thin where it comes out, widest soon after, a pixel at its end."""
    step = np.arange(long)
    rises = np.clip(step / born, 0, 1) if born else 1

    return 1 + (wide - 1) * rises * np.clip((1 - step / long) / dies, 0, 1) ** 0.8


def knotted(widths, random, much=0.3):
    """Thicker and thinner along the way, as a root swells before it squeezes through a joint."""
    count = max(2, len(widths) // 13)
    knots = random.uniform(1 - much, 1 + much, count)
    swell = np.interp(np.linspace(0, count - 1, len(widths)), np.arange(count), knots)

    return np.maximum(widths * swell, 1)


def limb(tones, spine, widths, base, seed, along=None):
    """One root painted into `tones`, which wraps sideways and downward. `along`, if it is given, keeps
    how far down the root each pixel is, and on which side of it: less than 0 is the lit one."""
    height, width = tones.shape
    near = np.full(tones.shape, 9.0)
    ridge = np.random.default_rng(seed).uniform(0, 6)

    for i in range(len(spine) - 1):
        way = spine[i + 1] - spine[i]
        normal = np.array([-way[1], way[0]]) / max(np.hypot(*way), 1e-6)
        normal = normal if normal @ LIGHT < 0 else -normal
        half = max(widths[min(i, len(widths) - 1)] / 2, 0.55)
        reach = int(np.ceil(half)) + 1

        y, x = np.mgrid[-reach:reach + 1, -reach:reach + 1]
        spot = np.floor(spine[i]).astype(int)
        off = np.dstack([x + spot[0] + 0.5 - spine[i][0], y + spot[1] + 0.5 - spine[i][1]])
        far, across = np.hypot(off[..., 0], off[..., 1]) / half, (off @ normal) / half
        into = np.ix_((y[:, 0] + spot[1]) % height, (x[0] + spot[0]) % width)

        groove = 0.5 * np.sin(across * 4.2 + ridge + i * 0.06) * (half > 1.6)
        mine = (far <= 1) & (np.abs(across) < near[into])
        tones[into] = np.where(mine, base + across * (normal @ LIGHT) * 1.7 + groove, tones[into])
        near[into] = np.where(mine, np.abs(across), near[into])
        if along is not None:
            along[into] = np.where(mine[..., None], np.dstack([np.full(far.shape, i), across]), along[into])

    return tones
