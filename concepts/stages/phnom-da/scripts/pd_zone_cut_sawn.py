"""Where the quarrymen worked the road's own faces: wide planes of wet laterite cut into the rubble, from
under the gravel of a top down into the flood, stepping with the treads over them. Their stones are the
back walls' own (`pd_zone_cut_masonry`), in the laterite's red. Columns are offsets
in the zone, rows rows of the screen."""
import numpy as np

from pd_hill_kit import HEIGHT, picture_of, rgba
from pd_zone_cut_ground import surface
from pd_zone_cut_masonry import masonry
from pd_zone_cut_quarry import settled
from pd_zone_cut_stone import tops_of

# the laterite's tones, as the shaft's buried blocks have them too
STONE = np.array([(38, 14, 16), (62, 21, 17), (86, 30, 19), (110, 40, 21), (133, 52, 25), (156, 67, 30), (180, 88, 38), (204, 120, 66)], float)
SAWN = np.array([(38, 14, 16), (80, 28, 19), (112, 41, 22), (136, 53, 26), (160, 70, 32), (196, 104, 52)], float)
# the gravel of a top reaches this far down its face, and throws its shade on the rows under it
GRAVEL = 6
SHADE = (0.55, 0.7, 0.85)
FOOT = 188
# how far a stain may reach past either end of a face
MARGIN = 8
# one pit of laterite's own to so many pixels of a face, as thick as on the blocks of the stack
PITS = 20


def steps_over(left, right):
    """The tops of the ground between two columns, block by block, under their gravel."""
    edges = [left, *range(left // 16 * 16 + 16, right, 16), right]

    return [(start - left, end - left, surface(start // 16) + GRAVEL) for start, end in zip(edges, edges[1:])]


def bitten(solid, seed, spots):
    """The face's two ends as the rubble leaves them: at so many `spots` a side a stone of the
    wall lies over the cut, and between them the cut runs a pixel in or out every few rows."""
    rng = np.random.default_rng(seed)
    kept = solid.copy()
    rows = np.flatnonzero(solid.any(1))
    top, foot = rows[0] + GRAVEL, rows[-1]
    down, across = np.mgrid[0:HEIGHT, 0:solid.shape[1]]
    for side in (0, solid.shape[1] - 1):
        lie = np.repeat(rng.integers(0, 3, HEIGHT // 4 + 1), 4)[:HEIGHT, None]
        kept &= np.abs(across - side) >= lie
        for spot in range(spots):
            row = top + (foot - top) * (spot + rng.uniform(0.2, 0.8)) / spots
            tall, wide = rng.uniform(4, 6.5), rng.uniform(5, 9)
            kept &= ((down - row) / tall) ** 2 + ((across - side) / wide) ** 2 > 1

    return kept


def outlined(pixels, solid, seed):
    """A dark joint where the rubble lies over the face, let go here and there, lit on its right side."""
    rng = np.random.default_rng(seed)
    held = np.repeat(rng.random(HEIGHT // 3 + 1) < 0.72, 3)[:HEIGHT, None]
    left = solid & ~np.pad(solid, ((0, 0), (1, 0)))[:, :-1]
    right = solid & ~np.pad(solid, ((0, 0), (0, 1)))[:, 1:]
    pixels[(left | right) & held, :3] = SAWN[0]
    after = np.pad(left & held, ((0, 0), (1, 0)))[:, :-1] & solid & ~right
    pixels[after, :3] = SAWN[4]


def sawn(span, seed, light=0.2, spots=3):
    """The face between two columns."""
    left, right = span
    tops = tops_of(steps_over(left, right), right - left)
    # laid right up to the highest tread and cut to the treads, which the heroes walk on
    stones, _ = masonry(np.full_like(tops, tops.min()), HEIGHT, seed)
    rows = np.arange(HEIGHT)[:, None]
    solid = bitten((rows >= tops[None]) & (rows < FOOT), seed + 2, spots)

    # the darkest tone is kept for joints and cuts: a patch of it on a sheer face would read as a hole
    index = np.maximum(settled(2.6 + light + stones * 0.95, solid), 1)
    pixels = np.dstack([SAWN[index], solid * 255.0])
    outlined(pixels, solid, seed)

    for down, share in enumerate(SHADE):
        for column, top in enumerate(tops):
            pixels[top + down, column, :3] = SAWN[2] * share

    return picture_of(pixels)


def joined(picture, left, stains, seed):
    """The run-off that crosses from a face (`left`, its first column in the zone) onto the rubble beside
    it, so the two are one wet rock: `(column, row, wide, long)`. The picture grows by `MARGIN` on both
    sides."""
    pixels = np.zeros((picture.height, picture.width + MARGIN * 2, 4))
    pixels[:, MARGIN:-MARGIN] = rgba(picture)
    rng = np.random.default_rng(seed)
    for start, top, wide, long in stains:
        for i in range(wide):
            side = 1 - abs((i + 0.5) / wide * 2 - 1)
            first = max(top, surface((start + i) // 16) + GRAVEL)
            for row in range(first, first + round(long * (0.3 + 0.7 * side) * rng.uniform(0.6, 1.05))):
                wet(pixels, row, start + i - left + MARGIN, 0.55 if side > 0.4 else 0.35)

    return picture_of(pixels)


def wet(pixels, row, column, share):
    """One pixel wetter: darker where the face is, a thin dark film where only the rubble will be."""
    if row >= FOOT:
        return

    if pixels[row, column, 3]:
        pixels[row, column, :3] *= 1 - share * 0.6
    else:
        pixels[row, column] = (*SAWN[0], round(share * 210))


def cropped(picture):
    left, top, right, foot = picture.getchannel('A').getbbox()

    return picture.crop((0, top, picture.width, foot))
