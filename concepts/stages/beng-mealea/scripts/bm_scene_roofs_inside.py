"""What one sees of the forest through the open galleries of the roofs: not its crowns but the room under them.
Boughs hang over it, trunks lean in the gold haze, bushes stand between them with the evening on their upper
left, and ferns are dark along its foot. All of it is a third paler than what stands before it."""
import numpy as np
from PIL import Image

from bm_art import BACKDROPS, home_of, shrunk
from bm_kit_matter import noise, ramp
from bm_scene_roofs_glade import AIR, FAR, HEAD, MID, NEAR, lianas, rays, stems
from bm_scene_roofs_tones import flipped, rounded, toned
from bm_scene_roofs_trees import calm, gust, lay, leaning, paintings

FERN = ramp('#35626f', '#447479', '#5b887f', '#859e7a')
TALL = 216
# the row the ferns stand on: they come up over the sill of every opening
FOOT = 198


CROWNS = ('round', 'fig_crown', 'pale_crown', 'green_crown', 'last_crown')
FERNS = ('pass-fern-0', 'roof-fern', 'field-fern-0', 'pass-fern-1', 'field-fern-1', 'heap-fern-1')


def leaves(which, wide, tones, form):
    """A crown of the paintings in the haze's own few tones, `form` of it round and the rest leaf by leaf."""
    source = paintings()[CROWNS[which % len(CROWNS)]]
    picture = rounded(flipped(source) if which % 2 else source, tones, form, 1.05)

    return calm(shrunk(picture, width=wide) if wide < picture.width else picture, 2)


def bough(which, wide):
    """What hangs into the room from over it: a crown from below, in its own shade, its foot in tatters."""
    picture = leaves(which, wide, NEAR[[0, 0, 1, 1, 2, 2, 3, 4]], 0.1)
    pixels = np.asarray(picture).copy()
    y, x = np.mgrid[0:picture.height, 0:picture.width]
    worn = noise((max(wide, 24), 24), (7, 24), which + 40)[:1, :picture.width] * 5 + noise((max(wide, 24), 24), (3, 24), which)[:1, :picture.width] * 3
    pixels[y > picture.height - 5 + worn - (2 * x / picture.width - 1) ** 2 * 9] = 0

    return Image.fromarray(pixels)


def fern(which):
    picture = Image.open(home_of(BACKDROPS / f'dress/{FERNS[which % len(FERNS)]}.png')).convert('RGBA')

    return toned(flipped(picture) if which % 3 == 1 else picture, FERN)


def air(width):
    """The haze, gold under the boughs and greener to the ground, in bands that wander."""
    y, x = np.mgrid[0:TALL, 0:width]
    step = (y - HEAD - 12) / 13 + noise((width, TALL), (46, 9), 3) * 0.7
    out = np.zeros((TALL, width, 4), np.uint8)
    out[..., :3] = AIR[np.clip(step.round(), 0, 3).astype(int)]
    # and the dark the ferns stand in
    out[y > FOOT - 1] = (*FERN[0].astype(int), 255)
    out[..., 3] = np.where(y >= HEAD + noise((width, 24), (6, 24), 8)[:1] * 3, 255, 0)

    return out


def inside(width, beat, most):
    """All of it on one beat of the wind; `most` is how far that may move a thing at a column."""
    out = air(width)
    stems(out, 4, (15, 38), (1.6, 2.6), FAR, 196)
    picture = Image.fromarray(out)
    bushes(picture, 5, (24, 44), FAR, (184, 192), (0.8, 1.5))

    near = np.asarray(picture).copy()
    stems(near, 21, (24, 46), (2.6, 3.8), MID, 198, 0.6)
    picture = Image.fromarray(near)
    bushes(picture, 33, (28, 50), MID, (157, 170), (0.9, 1.9), beat, most)
    near = np.asarray(picture).copy()

    rays(near, 196)
    stems(near, 9, (38, 66), (4.4, 6.6), NEAR, 203, 0.9)
    picture = Image.fromarray(near)
    hung(picture)
    picture = lianas(picture, 6, beat, most)
    bushes(picture, 14, (28, 45), NEAR, (199, 206), (0.8, 1.7), beat, most)

    random = np.random.default_rng(15)
    x = -14
    while x < width:
        one = fern(int(random.integers(0, 24)))
        lay(picture, leaning(one, gust(x, beat, most(x))), x, FOOT + int(random.integers(0, 5)) - one.height)
        x += int(random.integers(13, 31))

    return picture


def hung(picture):
    """The boughs over the room, close side by side: nothing of them over the row it begins on."""
    random = np.random.default_rng(12)
    over = Image.new('RGBA', picture.size)
    x, number = -30, 0
    while x < picture.width:
        one = bough(number, int(random.integers(46, 78)))
        lay(over, one, x, int(random.integers(153, 168)) - one.height)
        x += int(one.width * random.uniform(0.4, 0.72))
        number += 1

    pixels = np.asarray(over).copy()
    pixels[np.arange(TALL)[:, None] < HEAD + noise((picture.width, 24), (5, 24), 2)[:1] * 4] = 0
    picture.alpha_composite(Image.fromarray(pixels))


def bushes(picture, seed, widths, tones, feet, every, beat=0, most=lambda x: 0):
    """Bushes side by side, some close and some with the haze between them, each on its own foot."""
    random = np.random.default_rng(seed)
    x, number = -10, seed
    while x < picture.width:
        wide = int(random.integers(*widths))
        one = leaves(number, wide, tones, 0.66)
        lay(picture, leaning(one, gust(x, beat, most(x))), x, int(random.integers(*feet)) - one.height)
        x += int(wide * random.uniform(*every))
        number += 1
