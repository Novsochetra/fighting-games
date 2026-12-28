"""The open ends of a kit's hanging strip (`ends-<name>.png`): the strip again three times over, each
16 px block of it painted as the left end of a run, as its right end, and as a run of its own. A tooth
that an end cuts gets a new worn edge, and nothing is left hanging from empty air. The fourth strip is
the stone that fills an arch's spandrels, where a step stands over the curve."""
import numpy as np

from bc_kit_shade_matter import stacked

CELL = 16
# how far past its own block an end looks for what a stone holds on to
BESIDE = 32
# the corner over an end is round, so its first columns hang nothing
GAP = 2


def reach_in(height, inward, seed):
    """How far down the strip may hang so many columns in from an end: quickly at first, then all of it."""
    ragged = np.random.default_rng(seed).integers(-2, 3, len(inward))
    share = np.clip((inward - GAP + 1) / (CELL - GAP - 1), 0, 1) ** 0.62

    return np.where(inward < GAP, 0, np.where(share >= 1, height, share * height + ragged)).astype(int)


def held(solid, rows=6):
    """What still holds on, corner to corner, to the strip's first rows."""
    out = solid & (np.arange(len(solid))[:, None] < rows)
    while True:
        near = np.pad(out, 1)
        near = np.any([np.roll(near, step, (0, 1)) for step in ((0, 0), (0, 1), (0, -1), (1, 0), (-1, 0), (1, 1), (1, -1), (-1, 1), (-1, -1))], 0)
        near = near[1:-1, 1:-1] & solid
        if (near == out).all():
            return out
        out = near


def beside(gone):
    """The pixels with one that has gone to their left, to their right or under them."""
    wide = np.pad(gone, 1)

    return (np.roll(wide, 1, 1) | np.roll(wide, -1, 1) | np.roll(wide, -1, 0))[1:-1, 1:-1]


def cut(layers, reach, edge):
    """The layers of a stretch, stones first cut to `reach` with a dark new edge, then whole again."""
    rows = np.arange(len(layers[0][0]))[:, None]
    made = []
    for picture, is_stone in layers:
        out, over = picture.copy(), rows >= reach[None]
        gone = over & (picture[..., 3] > 0)
        out[over] = 0
        if is_stone:
            out[beside(gone) & (out[..., 3] > 0), :3] = edge
        made.append(out)

    whole = stacked(*made)
    whole[~held(whole[..., 3] > 0)] = 0

    return whole


def ends(layers, edge, spandrel):
    height, width = layers[0][0].shape[:2]
    out = np.zeros((height * 4, width, 4), np.uint8)
    out[height * 3:] = spandrel[:height]
    for left in range(0, width, CELL):
        near = np.arange(CELL)
        wider = np.arange(-BESIDE, CELL + BESIDE)
        columns = (left + wider) % width
        part = [(picture[:, columns], is_stone) for picture, is_stone in layers]
        inward = dict(left=wider, right=CELL - 1 - wider, lone=np.minimum(wider, CELL - 1 - wider))
        for band, (name, steps) in enumerate(inward.items()):
            reach = reach_in(height, np.maximum(steps, 0), left + band)
            if name == 'lone':
                reach = np.minimum(reach, height * 3 // 4)
            made = cut(part, reach, edge)
            out[band * height:(band + 1) * height, left + near] = made[:, BESIDE:BESIDE + CELL]

    return out


def cropped(layers):
    """The layers and the strip they make, down to its lowest tip, without what holds on to nothing."""
    strip = stacked(*(picture for picture, _ in layers))
    turned = np.concatenate([strip[:, -BESIDE:], strip, strip[:, :BESIDE]], 1)
    strip[~held(turned[..., 3] > 0)[:, BESIDE:-BESIDE]] = 0
    tall = np.flatnonzero((strip[..., 3] > 0).any(1))[-1] + 1
    solid = strip[:tall, :, 3:] > 0

    return strip[:tall], [(picture[:tall] * solid, is_stone) for picture, is_stone in layers]
