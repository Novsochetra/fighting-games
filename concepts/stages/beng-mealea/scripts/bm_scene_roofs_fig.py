"""The giant fig that stands astride the second roof: its trunk out of the top of the screen, a leg on
each side of the ridge, its roots down over the eave and into the gallery below."""
import numpy as np
from PIL import Image

from bm_art import snapped, trimmed, without_specks
from bm_kit_matter import noise, ramp
from bm_scene_roofs_fig_foot import BARK, LEGS, NEARER, creeper, grown, let_go
from bm_scene_roofs_tones import CROWN_LEAF, bark_of, lightness, toned
from bm_scene_roofs_trees import calm, paintings

WIDE, TALL = 200, 190
MIDDLE = WIDE // 2
# the rows of the screen: the ridge he walks on, the roof's underside
RIDGE, EAVE = 104, 136
MOSS = ramp('#24494f', '#3f6250', '#6b7d43', '#a8953f', '#e2bd54')


def trunk():
    """The painting's tree on its own pixels, gold on its left and blue on its right; its moss kept."""
    tree = trimmed(snapped('fig-astride'))
    pixels = np.asarray(tree)
    x = np.arange(tree.width)[None] / tree.width
    light = np.clip((lightness(pixels) - 26) / 168, 0, 1)
    share = np.clip(light * 0.86 + 0.2 - x * 0.24, 0, 1)
    solid = pixels[..., 3] > 0
    step = ridged(in_the_grain(share, solid), solid)

    out = np.zeros_like(pixels)
    out[solid, :3] = BARK[step][solid]
    out[solid, 3] = 255
    clean = np.asarray(calm(Image.fromarray(out), 2)).copy()

    rgb = pixels[..., :3].astype(int)
    green = (rgb[..., 1] > rgb[..., 0] + 14) & (rgb[..., 1] > rgb[..., 2] + 14) & (pixels[..., 3] > 0)
    # a wash of moss, and not the painting's single green sparks
    grown = green & (sum(np.roll(green, way, (0, 1)) for way in ((0, 1), (0, -1), (1, 0), (-1, 0))) > 1)
    clean[grown] = np.asarray(toned(tree, MOSS, 40, 170))[grown]

    return Image.fromarray(clean)


def in_the_grain(share, solid):
    """The light of the wood drawn along its fibres, which go the way it changes least: what was speckle is a
    few long folds."""
    y, x = np.mgrid[0:share.shape[0], 0:share.shape[1]]
    ways = []
    for lean in (-1.4, -1, -0.6, -0.3, 0, 0.3, 0.6, 1, 1.4):
        line = [(np.clip(y + step, 0, y.shape[0] - 1), np.clip(np.round(x + step * lean).astype(int), 0, x.shape[1] - 1)) for step in range(-5, 6)]
        there, light = (np.stack([picture[spot] for spot in line]) for picture in (solid, share))
        count = np.maximum(there.sum(0), 1)
        mean = (light * there).sum(0) / count
        ways.append((((light - mean) ** 2 * there).sum(0) / count, mean))

    spread, mean = (np.stack(each) for each in zip(*ways))

    return np.where(solid, np.take_along_axis(mean, spread.argmin(0)[None], 0)[0], 0)


def ridged(share, solid):
    """Its folds in the bark's own tones, the evening unbroken down its left, its right edge in the dark."""
    step = np.clip((share * 1.12 - 0.05) * (len(BARK) - 1), 0, len(BARK) - 1).round().astype(int)
    from_left = np.where(solid, np.cumsum(solid & ~np.pad(solid, ((0, 0), (1, 0)))[:, :-1], 1), 0)
    first = from_left == 1
    inward = np.cumsum(first, 1) * first
    step = np.where((inward > 0) & (inward < 3), np.maximum(step, 6 - (inward == 1)), step)
    for reach, tone in ((2, 1), (1, 0)):
        edge = solid & ~np.pad(solid, ((0, 0), (0, reach)))[:, reach:]
        step = np.where(edge, np.minimum(step, tone), step)

    return step


def fig():
    """The painting down to its legs, and from there every root by hand (bm_scene_roofs_fig_foot.py)."""
    whole = Image.new('RGBA', (WIDE, TALL))
    tree = trunk()
    left, top = MIDDLE - 58, 3
    whole.alpha_composite(tree, (left, top))
    # up out of the screen
    whole.alpha_composite(tree.crop((0, 0, tree.width, 3)), (left, 0))
    out = let_go(whole)
    for number, (points, widths, turn) in enumerate((*NEARER, *LEGS)):
        grown(out, points, widths, turn, number + 9)

    creeper(out)

    return cast(Image.fromarray(out))


def cast(picture):
    """The shade it lays on the roof just right of each root."""
    solid = np.asarray(picture)[..., 3] > 0
    out = np.zeros((TALL, WIDE, 4), np.uint8)
    beside = np.zeros_like(solid)
    for step in (1, 2):
        beside[:, step:] |= solid[:, :-step]

    rows = np.arange(TALL)[:, None]
    laid = beside & ~solid & (rows >= RIDGE) & (rows < EAVE)
    out[laid] = (28, 52, 74, 130)
    shaded = Image.fromarray(out)
    shaded.alpha_composite(picture)

    return shaded


def boughs():
    """Its crown over the top of the screen in three, each swaying by itself: the sun comes in under it
    from the left."""
    whole = paintings()['fig_crown']
    pixels = np.asarray(whole)
    solid = pixels[..., 3] > 0
    y, x = np.mgrid[0:whole.height, 0:whole.width]
    light = np.clip((lightness(pixels) - 24) / 150, 0, 1)
    low_sun = np.clip(1 - x / 118, 0, 1) * 0.34 + np.clip((y - 60) / 60, 0, 1) * 0.14
    share = np.clip(light * 0.74 + low_sun, 0, 1)

    out = np.zeros_like(pixels)
    out[solid, :3] = CROWN_LEAF[(share * (len(CROWN_LEAF) - 1)).round().astype(int)][solid]
    out[solid, 3] = 255

    # the painting's own boughs are the trunk's: here they are in its shade
    wood = bark_of(pixels) & (y > 84)
    out[wood, :3] = BARK[1]
    crown = Image.fromarray(out).crop((0, 62, whole.width, 112))

    return [part(crown, middle, reach) for middle, reach in ((38, 46), (98, 44), (158, 44))]


def part(crown, middle, reach):
    """One bough of it, ragged where it lies over the next."""
    pixels = np.asarray(crown).copy()
    x = np.arange(crown.width)[None]
    edge = noise((crown.width, crown.height), (6, 5), middle) * 7
    pixels[np.abs(x - middle) + edge > reach] = 0

    return trimmed(without_specks(Image.fromarray(pixels), 12))
