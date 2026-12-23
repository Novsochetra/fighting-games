"""Who is about in the court, as the hour shows them: the
fruit bat under the fig's bough gone brown to slate, moths that have the lamps' light on their wings, and the
bats that go out over the hollow."""
import numpy as np
from PIL import Image

from bm_art import BACKDROPS, home_of
from bm_kit_matter import ramp
from bm_pieces import WEIGHTS

FUR = ramp('#13292f', '#22393a', '#3d4a40', '#61604a', '#8d8159', '#bdb084')


def in_ink(path, colours, lights, keeps=60):
    """The picture on another ramp, step for step; what is much redder than green keeps its colour, dimmed."""
    pixels = np.asarray(Image.open(home_of(BACKDROPS / f'{path}.png')).convert('RGBA')).copy()
    rgb = pixels[..., :3].astype(float)
    solid = pixels[..., 3] > 0
    steps = np.interp(rgb @ WEIGHTS, lights, np.arange(len(lights)))
    kept = rgb[..., 0] > rgb[..., 1] + keeps
    pixels[solid, :3] = np.where(kept[..., None], rgb * 0.8, colours[steps.round().astype(int)])[solid]

    return Image.fromarray(pixels)


def bat(frame):
    return in_ink(f'dress/bat-hang-{frame}', FUR, (30, 50, 72, 100, 135, 180), 90)


# a moth from its wings' highest to their lowest and back: b its own dark body, w a wing with the flame on it, v the
# wing behind that
MOTHS = (('w.v', 'wbv', '.b.'), ('...', 'wbv', '.b.'), ('.b.', 'wbv', 'w.v'), ('...', 'wbv', '.b.'))
MOTH = dict(b='#241c1a', w='#f0cf86', v='#a8713a')


def moth(frame):
    return from_rows(MOTHS[frame], {key: ramp(ink)[0] for key, ink in MOTH.items()})


def from_rows(rows, inks):
    out = np.zeros((len(rows), max(map(len, rows)), 4), np.uint8)
    for y, row in enumerate(rows):
        for x, key in enumerate(row):
            if key in inks:
                out[y, x] = (*np.asarray(inks[key]).astype(int), 255)

    return Image.fromarray(out)


# one bat from the wings' highest to their lowest: w a wing, b its body with the last light on it
WINGS = (
    ('w.......w', 'ww..b..ww', '.wwbbbww.', '..wbbbw..', '....b....'),
    ('.........', '.ww.b.ww.', 'wwwbbbwww', 'w..bbb..w', '....b....'),
    ('.........', '....b....', '.wwbbbww.', 'wwwbbbwww', 'w...b...w'),
    ('....b....', '..wbbbw..', '.wwbbbww.', '.w..b..w.', '.w.....w.'),
)
FLIGHT = dict(w='#0c2c3a', b='#2f6473')
# (column, row, where in its beat it starts), at no even distance and in no line
FLOCK = ((2, 9, 0), (15, 2, 3), (29, 14, 1), (38, 5, 4), (57, 11, 2), (70, 1, 5), (83, 16, 3))
BEATS = (0, 1, 2, 3, 2, 1)
AIRY = (94, 24)


def flock(frame):
    out = Image.new('RGBA', AIRY)
    inks = {key: ramp(ink)[0] for key, ink in FLIGHT.items()}
    for i, (x, y, start) in enumerate(FLOCK):
        beat = BEATS[(frame + start) % len(BEATS)]
        out.alpha_composite(from_rows(WINGS[beat], inks), (x, y + (beat == 3) - (beat == 0)))

    return out


LIFE = {
    **{f'dress/heap-bat-{i}': (lambda i=i: bat(i)) for i in range(5)},
    **{f'fx/heap-moth-{i}': (lambda i=i: moth(i)) for i in range(4)},
    **{f'fx/heap-flock-{i}': (lambda i=i: flock(i)) for i in range(len(BEATS))},
}
