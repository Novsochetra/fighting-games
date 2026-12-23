"""Light on a field of stones: a thin bright rim on the sides that face it, shade on the ones that
do not, a face that is each stone's own; and the moss that settles on them."""
import numpy as np

from bm_kit_cause_relief import UP, rim
from bm_kit_matter import noise


def patchy(size, lattice, seed):
    """Noise cut to a picture smaller than its own patches."""
    width, height = size

    return noise((max(width, 32), max(height, 32)), lattice, seed)[:height, :width]


def shaded(field, spec, seed):
    """`spec` may say how much of the lit rim is `broken` away, as on a rough stone."""
    random = np.random.default_rng(seed)
    count = max(1, field.count)
    owner = np.maximum(field.labels, 0)
    own = np.clip(random.normal(0, spec['own'], count), -0.9, 0.9)
    own = (own - spec.get('sunk', 0) * np.isin(field.kinds, ('small',)) if field.kinds else own)[owner]
    bold = random.uniform(spec.get('faint', 0.6), 1, count)[owner]
    grain = patchy(field.size, spec.get('grain', (4, 3)), seed + 1) * spec['rough']
    grain = grain + random.normal(0, spec.get('fine', 0.14), owner.shape)

    # a face darkens from its lit side to the other, and that is all it does in its middle
    outer = 1 - np.clip(field.deep / 6, 0, 1)
    tones = spec['base'] + own + field.lit * outer * spec['round'] * bold + grain
    first, second = field.deep < spec.get('rim', 1.2), field.deep < spec.get('rim', 1.2) + 1
    whole = 1 - spec.get('broken', 0) * np.clip(patchy(field.size, (3.4, 2.8), seed + 4) * 2.2, 0, 1)
    high = np.clip((field.lit - 0.15) * 1.5, 0, 1) * spec['edge'] * bold * whole
    low = np.clip(-field.lit * 1.4, 0, 1) * spec['low']
    tones = tones + np.where(first, high - low, np.where(second, high * 0.35 - low * 0.5, 0))
    gaps = spec['gap'] + patchy(field.size, (7, 5), seed + 3) * 0.4

    return np.where(field.labels < 0, gaps, tones)


def moss_caps(field, share, seed, light=3.3, least=4):
    """Moss on the sides of the stones that look up, in patches: cushions of `least` pixels or more, green
    in their light and dark along their foot. None on a side that looks away from the sky, and never a
    crumb by itself in a joint."""
    patch = patchy(field.size, (34, 24), seed) + patchy(field.size, (6, 5), seed + 1) * 0.4
    wet = patch - np.quantile(patch, 1 - share)
    under = rim(field.labels, UP, most=5) - 1
    # a stone's upper side is lit; its right one is not, though the sky is over that too
    up = (field.labels >= 0) & (under == 0) & (field.lit > 0.3) & (wet > 0)
    up &= widest(up) >= least
    thick = np.clip(1.6 + wet * 6, 1.6, 4.4) + patchy(field.size, (2.5, 2), seed + 3) * 0.9
    out = np.full(field.labels.shape, np.nan)
    for step in range(5):
        here = np.roll(up, step, 0) & (np.roll(np.where(up, thick, 0), step, 0) > step) & (field.labels >= 0)
        last = ~(np.roll(np.where(up, thick, 0), step, 0) > step + 1)
        out[here] = np.where(last, 1, light - step * 0.8 + patchy(field.size, (3, 2), seed + 2) * 0.8)[here]

    return out


def widest(mask):
    """How many pixels side by side each pixel of a mask is one of, a row up or down at every step."""
    joined = mask | np.roll(mask, 1, 0) | np.roll(mask, -1, 0)
    count = joined.astype(int)
    for shift in (1, -1):
        run = joined.copy()
        for by in range(1, 12):
            run &= np.roll(joined, shift * by, 1)
            count += run

    return np.where(mask, count, 0)
