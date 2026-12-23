"""The sea of treetops round the Gallery Roofs: crowns taken from the paintings' own trees, each laid in
the tones of its plane, then set row behind row."""
from functools import lru_cache

import numpy as np
from PIL import Image

from bm_art import labelled, pieces, shrunk, snapped, trimmed
from bm_kit_matter import noise
from bm_scene_roofs_tones import bark_of, flipped, lightness, rounded, tree

def largest(image):
    pixels = np.asarray(image.convert('RGBA')).copy()
    labels, count = labelled(pixels[..., 3] > 0)
    sizes = np.bincount(labels.ravel(), minlength=count + 1)
    sizes[0] = 0
    pixels[labels != sizes.argmax()] = 0

    return trimmed(Image.fromarray(pixels))


def crown_only(image, rows, keep_wood=False):
    """The top of a tree down to `rows`, its leaves' own ragged lower edge kept, its trunk gone."""
    pixels = np.asarray(image.crop((0, 0, image.width, rows)).convert('RGBA')).copy()
    rgb = pixels[..., :3].astype(int)
    pale = (rgb.max(-1) - rgb.min(-1) < 52) & (lightness(pixels) > 96) & (np.arange(rows)[:, None] > rows * 0.6)
    if not keep_wood:
        pixels[pale] = 0

    return largest(Image.fromarray(pixels))


def inside(image, middle, reach, trunk=None):
    """One tree of a painted row of them: what lies in its own round crown, ragged as leaves are, and in
    the box of its trunk."""
    pixels = np.asarray(image.convert('RGBA')).copy()
    y, x = np.mgrid[0:image.height, 0:image.width]
    far = np.hypot((x - middle[0]) / reach[0], (y - middle[1]) / reach[1])
    kept = far + noise((image.width, image.height), (5, 4), 3) * 0.1 < 1
    if trunk:
        left, top, right, bottom = trunk
        kept[top:bottom, left:right] |= bark_of(pixels)[top:bottom, left:right]

    pixels[~kept] = 0

    return largest(Image.fromarray(pixels))


def calm(image, times=1):
    """Each pixel as most of its neighbours are, so a small far crown is a few clumps and not sparks."""
    for _ in range(times):
        pixels = np.asarray(image.convert('RGBA'))
        kinds, where = np.unique(pixels.reshape(-1, 4), axis=0, return_inverse=True)
        place = np.pad(where.reshape(pixels.shape[:2]), 1, mode='edge')
        near = [np.roll(place, step, (0, 1))[1:-1, 1:-1] for step in ((0, 0), (0, 1), (0, -1), (1, 0), (-1, 0))]
        votes = np.stack([sum((each == kind).astype(int) for each in near) for kind in range(len(kinds))])
        image = Image.fromarray(kinds[votes.argmax(0)].astype(np.uint8))

    return image


@lru_cache(maxsize=None)
def paintings():
    """Whole trees and lone crowns, the light on each from the upper left."""
    mid = pieces(snapped('roofs-mid'))
    fig = flipped(mid[0][1] if mid[0][0][2] - mid[0][0][0] > 180 else next(piece for box, piece in mid if box[2] - box[0] > 180))
    ring = snapped('heap-skyline')
    near = snapped('roofs-near')

    pale, green, last = (ring.crop((left, 0, left + 131, 186)) for left in (36, 181, 392))

    return dict(
        fig=fig,
        fig_crown=crown_only(fig, 112),
        round=crown_only(near.crop((0, 80, 82, 162)), 66),
        pale=inside(pale, (62, 50), (56, 49), (44, 80, 84, 152)),
        pale_crown=crown_only(inside(pale, (62, 50), (56, 49)), 92),
        green_crown=crown_only(inside(green, (64, 48), (59, 47)), 90),
        last_crown=crown_only(inside(last, (66, 58), (58, 48)), 90),
    )


@lru_cache(maxsize=None)
def crown(name, width, leaf, flip=False):
    """One crown `width` across in a ramp, given by the ramp's name in bm_scene_roofs_tones."""
    import bm_scene_roofs_tones as tones

    source = flipped(paintings()[name]) if flip else paintings()[name]
    picture = rounded(source, getattr(tones, leaf), 0.62 if width < 70 else 0.5, 1 if width < 70 else 1.25)
    small = shrunk(picture, width=width) if width < picture.width else picture

    return calm(small) if width < 70 else small


@lru_cache(maxsize=None)
def whole(name, height, leaf, wood, flip=False):
    import bm_scene_roofs_tones as tones

    picture = tree(paintings()[name], getattr(tones, leaf), getattr(tones, wood), 0.3, gamma=0.9)
    picture = flipped(picture) if flip else picture

    return shrunk(picture, height=height) if height < picture.height else picture


# the wind goes over the trees from the left in long waves: how far a crown at `x` leans on each beat
BEATS, WAVE = 3, 118


def gust(x, beat, most=1.5):
    return most * np.sin(2 * np.pi * (beat / BEATS - x / WAVE))


def leaning(picture, reach):
    """Bent by the wind: its top goes `reach` pixels over, its foot stays."""
    pixels = np.asarray(picture)
    out = np.zeros((picture.height, picture.width + 4, 4), np.uint8)
    for row in range(picture.height):
        across = 2 + int(round(reach * (1 - row / picture.height) ** 0.7))
        out[row, across:across + picture.width] = pixels[row]

    return Image.fromarray(out)


CROWNS = ('fig_crown', 'round', 'pale_crown', 'green_crown', 'last_crown')


def sea(canvas, seed, crest, widths, leaf, every, beat=0, wander=5, most=lambda x: 1.5):
    """A row of crowns whose tops wander about the row `crest`, the taller ones laid first, on one beat of
    the wind."""
    random = np.random.default_rng(seed)
    spots = []
    x = -widths[1] // 2
    while x < canvas.width:
        width = int(random.integers(*widths))
        name = CROWNS[int(random.integers(len(CROWNS)))]
        spots.append((crest + int(random.integers(-wander, wander + 1)), x, name, width, bool(random.random() < 0.4)))
        x += int(width * random.uniform(*every))

    for top, x, name, width, flip in sorted(spots):
        lay(canvas, leaning(crown(name, width, leaf, flip), gust(x + width / 2, beat, most(x + width / 2))), x - 2, top)


def lay(canvas, picture, x, y):
    """Laid with its left top corner at (x, y), which may be off the canvas."""
    left, top = max(0, -x), max(0, -y)
    if left < picture.width and top < picture.height and x < canvas.width and y < canvas.height:
        canvas.alpha_composite(picture, (max(x, 0), max(y, 0)), (left, top))


def stand(canvas, picture, middle, foot):
    lay(canvas, picture, middle - picture.width // 2, foot + 1 - picture.height)
