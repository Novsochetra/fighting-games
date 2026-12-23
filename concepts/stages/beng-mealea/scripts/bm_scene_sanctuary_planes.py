"""The play plane apart from what is behind it by value alone: whatever holds a ledge up is a step darker than the
ledge, with the hour's silver only along the edges that look up or to the left."""
import numpy as np
from PIL import Image

from bm_inks import MOSS, OUTLINE, STONE
from bm_kit_heap_light import patchy
from bm_light import shifted
from bm_scene_sanctuary_inks import BLUES

INKS = np.concatenate([[OUTLINE['heap']], STONE['heap'], BLUES, MOSS['heap']]).astype(float)
# where each ink goes a step down its own ramp
FIRSTS = (1, 1 + len(STONE['heap']), 1 + len(STONE['heap']) + len(BLUES))
SILVER = STONE['heap'][5]
# the moon itself, along an edge that looks at it
MOON = np.array([201, 239, 221.])


def named(pixels):
    return ((pixels[..., None, :3].astype(float) - INKS) ** 2).sum(-1).argmin(-1)


def stepped_down(names, by):
    first = np.zeros(names.shape, int)
    for start in FIRSTS:
        first[names >= start] = start

    return np.maximum(names - by, first)


def in_shade(image, by=1, under=0, rim=0.7):
    """`by` steps down; `under` rows from its top one more, in the shade of what lies on it. `rim`: how far down it
    the silver goes on its left edge."""
    pixels = np.asarray(image).copy()
    solid = pixels[..., 3] > 0
    names = named(pixels)
    dark = names == 0
    rows = np.arange(len(pixels))[:, None]
    lower = stepped_down(names, by)
    lower = np.where(rows < under, stepped_down(lower, 1), lower)
    pixels[solid, :3] = INKS[lower][solid]

    body = solid & ~dark
    # an edge is a face beside its own line or the air, and only one that was light already takes the silver
    beside = shifted(body, 0, 1) | shifted(body, 0, 2)
    lit = body & ~shifted(body, 0, 1) & ~beside & (rows >= under) & (rows < len(pixels) * rim)
    pixels[lit, :3] = SILVER

    return Image.fromarray(pixels)


def turned_away(image, share=0.6, deepest=3):
    """The night's own blue on the side of every stone the moon leaves: in each row the far end of a face, from dark
    line to dark line, goes to the bluer ramp wherever it is no lighter than `deepest`."""
    pixels = np.asarray(image).copy()
    names = np.where(pixels[..., 3] > 0, named(pixels), 0)
    stone = (names >= FIRSTS[0]) & (names < FIRSTS[1])
    # no two courses turn at one place, or the line between the two blues is ruled
    turns = share + patchy(image.size, (9, 9), image.width)[:, 0] * 0.12
    for row, held in enumerate(stone):
        edges = np.flatnonzero(np.diff(np.concatenate([[0], held.astype(int), [0]])))
        for first, last in zip(edges[::2], edges[1::2]):
            away = np.arange(first + round((last - first) * turns[row]), last) if last - first > 4 else []
            for x in away:
                step = names[row, x] - FIRSTS[0]
                if step <= deepest:
                    pixels[row, x, :3] = BLUES[min(step, 2)]

    return Image.fromarray(pixels)


def unblued(image, mask):
    """What the night made blue there is plain stone again: the moon has found it."""
    pixels = np.asarray(image).copy()
    names = named(pixels)
    blue = mask & (pixels[..., 3] > 0) & (names >= FIRSTS[1]) & (names < FIRSTS[2])
    pixels[blue, :3] = STONE['heap'][(names - FIRSTS[1])[blue]]

    return Image.fromarray(pixels)


def lit_up(image, mask, by):
    """Whatever lies under `mask` as many steps up its own ramp; the lines stay dark."""
    pixels = np.asarray(image).copy()
    solid = pixels[..., 3] > 0
    names = named(pixels)
    last = np.array([0] + [FIRSTS[0] + 7] * 8 + [FIRSTS[1] + 7] * 8 + [FIRSTS[2] + 6] * 7)[: len(INKS)]
    higher = np.minimum(names + np.where(names > 0, by, 0), last[names])
    here = solid & mask & (names > 0)
    pixels[here, :3] = INKS[higher][here]

    return Image.fromarray(pixels)


def moon_edged(image, right=0.6, top=0.4, down=1.0):
    """A thin line of the moon along the right side and the top of a thing that stands to the left of it, in lengths and never
    ruled: only on its own outer edge, and no farther `down` it than that share."""
    pixels = np.asarray(image).astype(float)
    solid = pixels[..., 3] > 0
    body = solid & (pixels[..., :3] @ np.array([0.299, 0.587, 0.114]) > 46)
    rows = np.arange(len(pixels))[:, None]
    worn = patchy(image.size, (3, 7), image.width + 3) > -0.42
    outer = lambda y, x: body & ~shifted(body, y, x) & ~(shifted(solid, y, x) & shifted(solid, 2 * y, 2 * x))
    side = outer(0, -1) & worn & (rows < len(pixels) * down)
    for where, share in ((outer(1, 0) & ~side, top), (side, right)):
        pixels[where, :3] += (MOON - pixels[where, :3]) * share

    return Image.fromarray(pixels.round().astype(np.uint8))
