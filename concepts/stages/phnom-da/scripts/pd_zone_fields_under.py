"""Clay the water has cut in under: posts wide at the crest that go in toward the waterline, with a
clod still hanging from the overhang and roots let down past it into the air. The kit's own post
under each is one block or two, and lies wholly behind the narrow part."""
import numpy as np
from PIL import Image

from pd_kit_fields import CLAY
from pd_kit_matter import calmed, noise, paint, ramp
from pd_zone_fields_clay import body_tones, flecks, lit_edges, mossed, ragged_top, ringed_dark, runnels, wet
from pd_zone_fields_piers import stepped
from pd_zone_fields_tools import bezier
from pd_zone_fields_wear import cracked, soaked, sunk_in

STRAND = ramp('#2f251d', '#4c3b2a', '#6d5840', '#92795a')


def edges(size, sides, seed, step=2):
    """Left and right edge of every row: through the points of each side ([row, column]), broken into
    clods up to `step` deep, always outward, so nothing of the kit's post shows."""
    rows = np.arange(size[1])
    left, right = (np.interp(rows, *zip(*side)) for side in sides)

    return (np.maximum(0, np.round(left - stepped(size[1], seed, 0, step))).astype(int),
            np.minimum(size[0], np.round(right + stepped(size[1], seed + 1, 0, step))).astype(int))


def hanging(size, clods, seed):
    """Clods that still hang from the overhang: each ([middle, top, foot, half as wide]) a blunt tooth."""
    width, height = size
    y, x = np.mgrid[0:height, 0:width]
    rough = noise((max(width, 16), max(height, 16)), (4, 5), seed)[:height, :width] * 1.4
    mask = np.zeros((height, width), bool)
    for middle, top, foot, half in clods:
        share = np.clip((y - top) / (foot - top), 0, 1)
        reach = half * np.sqrt(np.clip(1 - share ** 1.7, 0, 1)) + rough * (share > 0.1)
        mask |= (np.abs(x - middle - share * 1.5) <= reach) & (y >= top) & (y <= foot)

    return mask


def strand(pixels, start, bend, end, thick):
    """One root: lit on its left, as thick at its start as it says and one pixel at its tip."""
    path = bezier(start, bend, end, 120)
    for i, (x, y) in enumerate(path):
        row, column = int(round(y)), int(round(x))
        wide = max(1, round(thick * (1 - i / len(path)) + 0.35))
        for across in range(wide):
            if 0 <= row < pixels.shape[0] and 0 <= column + across < pixels.shape[1]:
                tone = 3 if across == 0 and wide > 1 else 1 if across == wide - 1 and wide > 1 else 2
                pixels[row, column + across] = (*STRAND[tone].astype(int), 255)

    return pixels


def bundle(pixels, strands):
    for spec in strands:
        strand(pixels, *spec)

    return pixels


def undercut(size, spec, seed):
    """One post cut in under: `sides` its two edges, `clods` what hangs, `mark` the water's mark,
    `bundles` its roots."""
    width, height = size
    left, right = edges(size, spec['sides'], seed, spec.get('step', 2))
    columns = np.arange(width)[None]
    mask = (columns >= left[:, None]) & (columns < right[:, None])
    teeth = hanging(size, spec.get('clods', ()), seed + 1)
    mask = ragged_top(mask | teeth, seed + 2)
    tones = lit_edges(body_tones(width, height, seed + 3), left, right)
    inward = np.clip(np.arange(height)[:, None] - spec.get('deep', 10), 0, None) * 0.022
    tones -= inward * (columns > width * 0.45)
    tones = np.where(teeth & ~((columns >= left[:, None]) & (columns < right[:, None])), body_tones(width, height, seed + 5) - 0.5, tones)
    tones = runnels(tones, mask, spec['mark'], seed + 6)
    tones = wet(tones, spec['mark'], seed + 7)
    pixels = paint(np.where(mask, calmed(tones), np.nan), CLAY)
    pixels = flecks(pixels, mask, seed + 8, 6)
    pixels = mossed(pixels, spec['mark'], seed + 9, spec.get('patches', 3))
    pixels = soaked(cracked(pixels, spec.get('cracks', ())), spec) if 'cracks' in spec else pixels

    pixels = bundle(ringed_dark(pixels), spec.get('bundles', ()))
    if 'crown' in spec:
        pixels = sunk_in(pixels, spec['crown'], seed + 11)

    return let_in(pixels, seed + 10) if spec.get('ends') else pixels


def let_in(pixels, seed):
    """Its left side goes on into the dike: worn away in clods, with no line down it."""
    width, height = pixels.shape[1], pixels.shape[0]
    worn = 3 + stepped(height, seed, 0, 6, (3, 7))
    pixels[np.arange(width)[None] < worn[:, None]] = 0

    return pixels


# over a post one block wide at columns 16 to 32: the knoll's, held by the rick's two root bundles, a
# long one that leans down to the water on its left and a short one that hangs free on its right
ROOTED = dict(
    sides=(((0, 6), (8, 9), (22, 14), (36, 15), (44, 10), (50, 6)), ((0, 62), (8, 56), (16, 45), (26, 38), (38, 35), (45, 40), (50, 46))),
    clods=((56, 4, 19, 5), (47, 8, 24, 3.5)), mark=30, deep=12, crown=(30, 0),
    cracks=(((12, 8), (17, 12), (21, 19), (28, 23)), ((36, 6), (31, 13), (32, 20)), ((18, 27), (24, 31), (33, 32))),
    bundles=(((21, 0), (12, 18), (17, 46), 2.4), ((24, 0), (19, 16), (12, 34), 1.8), ((23, 6), (27, 20), (20, 29), 1),
             ((44, 2), (50, 16), (46, 33), 1.8), ((47, 3), (55, 12), (56, 25), 1), ((42, 6), (40, 18), (42, 27), 1)),
)
# over a post two blocks wide at columns 8 to 40: the sack ledge's end, cut in under the road's dike
LEDGE = dict(
    sides=(((0, 5), (20, 6), (36, 5), (50, 2)), ((0, 77), (7, 72), (14, 60), (22, 50), (34, 43), (44, 45), (50, 50))),
    clods=((69, 3, 23, 6), (57, 8, 29, 4)), mark=30, deep=10, crown=(52, 16),
    cracks=(((9, 11), (15, 14), (19, 21), (27, 25), (31, 32)), ((41, 4), (36, 10), (37, 17), (33, 21)), ((50, 7), (45, 15), (40, 19)), ((12, 28), (18, 32), (22, 31))),
    bundles=(((63, 4), (66, 20), (62, 37), 1.8), ((60, 6), (56, 20), (57, 31), 1), ((35, 0), (30, 10), (32, 19), 1), ((20, 0), (16, 14), (21, 30), 1.6), ((23, 2), (29, 12), (25, 22), 1)),
)

# the end of the first low field, whose left goes on into it: over the kit's own face at column 26
SHELF = dict(
    sides=(((0, 0), (27, 0)), ((0, 36), (4, 35), (9, 31), (15, 30), (20, 33), (27, 39))),
    mark=13, deep=6, patches=2, ends=True, bundles=(((26, 0), (31, 6), (30, 14), 1.4), ((14, 1), (13, 5), (17, 11), 1)),
)


# over the one block between the boat's arch and the landing, at columns 19 to 35: wide where it carries the
# levee, slumped into the water on its left; its right goes down into the landing, whose floor is `FLOOR`
PILLAR = dict(
    sides=(((0, 8), (6, 14), (16, 17), (28, 16), (38, 10), (47, 4), (58, 0)), ((0, 48), (5, 43), (12, 39), (22, 37), (58, 37))),
    clods=((45, 0, 9, 4),), mark=36, deep=12, patches=3,
    bundles=(((26, 0), (20, 12), (23, 30), 1.8), ((29, 2), (33, 12), (30, 23), 1)),
)
FLOOR = 26


def swayed(spec, by):
    """Its roots with their ends taken `by` pixels to the right by the wind."""
    ropes = tuple((start, (bend[0] + by * 0.5, bend[1]), (end[0] + by, end[1]), thick) for start, bend, end, thick in spec['bundles'])

    return {**spec, 'bundles': ropes}


def pillar(by):
    pixels = undercut((52, 58), swayed(PILLAR, by), 171)
    worn = 34 - stepped(58, 176, 0, 4, (3, 6))
    pixels[(np.arange(52)[None] >= worn[:, None]) & (np.arange(58)[:, None] >= FLOOR)] = 0

    return pixels


def under_pieces():
    out = {'fields-post-shelf': Image.fromarray(undercut((44, 28), SHELF, 181))}
    for beat in range(3):
        by = beat * 0.9
        out[f'fields-post-rooted-{beat}'] = Image.fromarray(undercut((66, 50), swayed(ROOTED, by), 151))
        out[f'fields-post-ledge-{beat}'] = Image.fromarray(undercut((80, 50), swayed(LEDGE, by), 161))
        out[f'fields-post-levee-{beat}'] = Image.fromarray(pillar(by))

    return out
