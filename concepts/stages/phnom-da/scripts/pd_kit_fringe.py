"""What hangs under a kit's undersides: teeth of the zone's own matter, long and short, whole stones
that thin out to a point, with roots and drips between them. A strip is wrapped sideways, clear
below, and its first five rows lie over the underside's own foot, so its top is as uneven."""
import numpy as np

from pd_kit_matter import cells, shaded


def teeth(width, spec, seed):
    """How far down the matter reaches in each column: long teeth and short ones, one in every so many
    pixels."""
    random = np.random.default_rng(seed)
    reach = np.full(width, float(spec['least']))
    for apart, long, half in spec['teeth']:
        count = round(width / apart)
        for i in range(count):
            x = (i + random.uniform(0.15, 0.85)) * width / count
            tall, wide = random.uniform(*long), random.uniform(*half)
            far = np.abs(np.arange(width) - x)
            far = np.minimum(far, width - far)
            reach = np.maximum(reach, tall * (1 - (far / wide) ** spec.get('blunt', 1.2)))

    return reach


def worn(stone, reach, seed):
    """The matter the teeth keep: down to their own line, give or take a pixel or two a stone, so
    the line follows the stones; at the top some stones stand up into the rim and some do not."""
    random = np.random.default_rng(seed)
    count = stone.max() + 1
    rows = np.arange(len(stone))[:, None]
    down = random.uniform(-1.8, 1.8, count)[stone]
    up = random.choice((0, 0, 1, 2, 3), count)[stone]

    # a stone the strip's edge cuts to a sliver goes
    whole = np.array([(stone == one).any(1).sum() > 2 for one in range(count)])[stone]

    return anchored((rows < reach[None] + down) & (rows >= up) & whole)


def laid(stone, reach):
    """Whole bricks and broken ones: a brick stays where more than half of it is in a tooth, as wide
    as the tooth is there, and only under one that stayed."""
    height, width = stone.shape
    rows = np.arange(height)[:, None]
    inside = rows < reach[None]
    keep = np.zeros_like(inside)
    firsts = {one: np.argwhere(stone == one)[0][0] for one in np.unique(stone)}
    for one in sorted(firsts, key=firsts.get):
        mine = stone == one
        top = mine & (rows == firsts[one])
        held = firsts[one] == 0 or (np.roll(keep, 1, 0) & top).sum() >= 3
        if held and inside[mine].mean() > 0.55:
            keep |= mine
        elif held and inside[mine].mean() > 0.3:
            keep |= mine & (inside.mean(0) * height > np.median(rows[mine[:, mine.any(0)].any(1)]))[None]

    return anchored(keep)


def anchored(keep):
    """Only what holds on to the strip's first rows: a stone with nothing over it would float."""
    held = np.zeros_like(keep)
    held[:5] = keep[:5]
    while True:
        near = held | np.roll(held, 1, 1) | np.roll(held, -1, 1)
        near[1:] |= held[:-1]
        near[:-1] |= held[1:]
        near &= keep
        if (near == held).all():
            return held

        held = near


def fallen(tones, reach, spec):
    """The teeth go into shade as they fall."""
    depth = np.arange(len(tones))[:, None] / np.maximum(reach, 10)[None]

    return rimmed(tones - depth * spec['fall'] - spec.get('shade', 0.6), spec)


def hung(size, spec, seed):
    """The teeth's tones, their line following the stones, lit on the left; `swell` is how much longer
    or shorter they hang column by column."""
    width, height = size
    field = cells((width, 64), spec['stone'], seed, spec.get('jitter', 0.38), spec.get('sizes', 0.3), spec.get('warp', 1.2))
    tones, stone = shaded(field, spec)[8:8 + height], field['stone'][8:8 + height]
    reach = teeth(width, spec, seed + 1) * spec.get('swell', 1)

    return fallen(np.where(worn(stone, reach, seed + 2), tones, np.nan), reach, spec)


def brick_teeth(field, spec):
    """The same teeth out of laid bricks, stepping back course by course as a broken wall does."""
    reach = teeth(field['stone'].shape[1], spec, spec['seed'])

    return fallen(np.where(laid(field['stone'], reach), shaded(field, spec), np.nan), reach, spec)


def rimmed(tones, spec):
    """A light left edge, a dark right edge and a dark foot, one pixel each."""
    out = tones.copy()
    solid = ~np.isnan(tones)
    clear_left, clear_right = ~np.roll(solid, 1, 1), ~np.roll(solid, -1, 1)
    clear_below = ~np.vstack([solid[1:], np.zeros((1, solid.shape[1]), bool)])
    out[solid & clear_left] += spec.get('lit', 0.8)
    out[solid & clear_right] = np.minimum(out[solid & clear_right], spec['outline'])
    out[solid & clear_below] = np.minimum(out[solid & clear_below], spec['outline'])
    out[solid] = np.maximum(out[solid], spec['outline'] - 0.3)

    return out
