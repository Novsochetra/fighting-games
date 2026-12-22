"""What stands under the washed-out dikes where the engine leaves a square post of the kit: clay that
slumped as the water took it, every one of its own width and shape. Laid over the post, a little
wider, so none of its ruled sides shows: stepped clods down its sides, narrower at the waist,
spreading at the foot into slumped lumps and a mud apron, dark and wet under the water's mark."""
import numpy as np
from PIL import Image

from pd_kit_fields import CLAY
from pd_kit_matter import calmed, paint
from pd_zone_fields_clay import (body_tones, flecks, lit_edges, mossed, ragged_top, ringed_dark, roots, runnels, shape_mask,
                                 wet)

MARGIN = 14


def stepped(height, seed, low=0, high=4, every=(4, 9)):
    """How far out an edge stands, row by row: whole clods, so it steps rather than wobbles."""
    random = np.random.default_rng(seed)
    out, row = np.zeros(height, int), 0
    while row < height:
        run = int(random.integers(*every))
        out[row:row + run] = int(random.integers(low, high + 1))
        row += run

    return out


def outline_rows(post, height, spec, seed):
    """Left and right edge of each row, in the canvas whose post starts at `MARGIN`."""
    share = np.arange(height) / max(1, height - 1)
    spread = np.clip((share - spec.get('knee', 0.55)) / (1 - spec.get('knee', 0.55)), 0, 1) ** 1.6 * spec.get('foot', 6)
    waist = -np.sin(np.clip(share, 0, 0.6) / 0.6 * np.pi) * spec.get('waist', 1)
    flare = np.clip(5 - np.arange(height), 0, None) * spec.get('flare', 0.9)
    base = 2 + spread + waist + flare
    left = MARGIN - np.round(base + stepped(height, seed, 0, spec.get('step', 3)))
    right = MARGIN + post + np.round(base + stepped(height, seed + 1, 0, spec.get('step', 3)))

    return np.minimum(left, MARGIN).astype(int), np.maximum(right, MARGIN + post).astype(int)


def apron(left, right, height, spec, seed):
    """The mud the water washed down off it, a low mound at its foot wider than the post."""
    random = np.random.default_rng(seed)
    rows = spec.get('apron', 8)
    out_left, out_right = left.copy(), right.copy()
    for i, row in enumerate(range(height - rows, height)):
        rise = np.sin((i + 1) / rows * np.pi / 2)
        out_left[row] -= int(round(rise * spec.get('mud', (6, 4))[0] + random.integers(0, 2)))
        out_right[row] += int(round(rise * spec.get('mud', (6, 4))[1] + random.integers(0, 2)))

    return np.maximum(out_left, 0), out_right


def clay_post(post, height, spec, seed):
    """One washed-out post of clay `post` pixels wide over the kit's, `height` rows from the
    underside down past the lowest water; `spec` sets its knee, foot, waist, steps and mud."""
    width = post + 2 * MARGIN
    left, right = apron(*outline_rows(post, height, spec, seed), height, spec, seed + 2)
    mask = ragged_top(shape_mask(width, left, right), seed + 3)
    tones = lit_edges(body_tones(width, height, seed + 4), left, right)
    tones = runnels(tones, mask, height - spec.get('mark', 22), seed + 9)
    tones = wet(tones, height - spec.get('mark', 22), seed + 5)
    pixels = paint(np.where(mask, calmed(tones), np.nan), CLAY)
    pixels = flecks(pixels, mask, seed + 6)
    pixels = mossed(pixels, height - spec.get('mark', 22), seed + 7)
    pixels = roots(pixels, spec.get('roots', ((MARGIN + 4, 14), (MARGIN + post - 6, 9))), seed + 8)

    return ringed_dark(pixels)


# each post: how wide the kit's post under it is, how tall from just over its underside to under the
# lowest water, how it slumped, and its seed
POSTS = {
    'fields-post-stage': (32, 44, dict(foot=5, waist=1.5, step=3, knee=0.5, mark=20, apron=14), 11),
}


def pier_pieces():
    from pd_zone_fields_piers_kinds import KINDS

    posts = {name: Image.fromarray(clay_post(*spec)) for name, spec in POSTS.items()}

    return {**posts, **{name: Image.fromarray(made()) for name, made in KINDS.items()}}
