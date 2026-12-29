"""What the Sangker bridge is built of beyond its kit: rails, tall poles, the bridge's gate, the posts
under its treads. Drawn with the kit's own poles, so that no joint shows between the two."""
import numpy as np
from PIL import Image

from pb_art import BACKDROPS
from pb_fit import folded
from pb_kit_day_bamboo import drawn, soaked
from pb_kit_day_poles import blank, cross, cut_end, lashing, pole, put, sag, weeds

ROAD = 184
GOLD, POLE, CORD, FAR = 0, 1, 2, 6


def keep(name, picture, folder='dress'):
    if not isinstance(picture, Image.Image):
        picture = Image.fromarray(picture)
    (BACKDROPS / folder).mkdir(parents=True, exist_ok=True)
    picture = folded(picture, 16)
    picture.save(BACKDROPS / folder / f'{name}.png', optimize=True)

    return picture


def standing(sheet, x, top, foot, spec, random, tie=None):
    """A post with its cut head, and the cord that ties it to the deck at its foot."""
    thick = spec[0]
    pole(sheet, ((x, top), (x, foot)), spec, random)
    for column in range(thick):
        put(sheet, (x + column, top), 6.6 - column * 0.6, spec[2])
        put(sheet, (x + column, top + 1), 1.6 + column * 0.3 if 0 < column < thick - 1 else 4, spec[2])
    if tie is not None:
        lashing(sheet, (x - (thick < 4), tie, thick + 1, 4), random, tail=int(random.integers(0, 4)))


def rail(width, seed, tall=()):
    """Posts at uneven steps with two ropes slung from one to the next, both ends of the rope on a post;
    `tall` says which posts run up over head height, as the ones that carry the deck do."""
    random = np.random.default_rng(seed)
    high = 58 if tall else 26
    sheet = blank((width + 8, high))
    count = max(2, round(width / 27) + 1)
    spots = [round(i * (width - 4) / (count - 1)) + int(0 < i < count - 1) * int(random.integers(-3, 4)) for i in range(count)]
    tops = [int(random.integers(2, 12)) if i in tall else high - int(random.integers(17, 22)) for i in range(count)]
    ties = [high - 15 + int(random.integers(-1, 2)) for _ in spots]
    for (x, y), (after, below) in zip(zip(spots, ties), list(zip(spots, ties))[1:]):
        sag(sheet, ((x + 2, y), (after + 1, below)), 4 + int(random.integers(0, 2)), 5.6, CORD)
        sag(sheet, ((x + 2, y + 8), (after + 1, below + 8)), 2, 3.6, CORD)
    for i, (x, top) in enumerate(zip(spots, tops)):
        thick = 4 if i in tall else 3
        standing(sheet, x, top, high - 1, (thick, 0.2 if i in tall else 0, POLE if i % 3 else GOLD), random)
        lashing(sheet, (x - 1, ties[i] - 1, thick + 2, 3), random, tail=int(random.integers(0, 5)))
        lashing(sheet, (x - 1, high - 4, thick + 2, 3), random)

    return drawn(sheet)[:, :width]


def tread_posts(rises, seed, brace=True):
    """Under a flight of treads, a block wide each: a pair of posts from every tread into the river, one
    long lean across them all. Its first row is the walk line of the highest tread."""
    random = np.random.default_rng(seed)
    high = max(rises)
    sheet = blank((len(rises) * 16, high + 32))
    low = high + 12

    for i, rise in enumerate(rises):
        x, top = i * 16 + 3, high - rise + 7
        pole(sheet, ((x + 7, top), (x + 7, high + 31)), (2, -1.8, FAR), random)

    if brace:
        first, last = high - rises[0] + 14, high - rises[-1] + 14
        pole(sheet, ((2, max(first, last) + 6), (len(rises) * 16 - 6, low - 5)), (3, -1, POLE), random)

    for i, rise in enumerate(rises):
        x, top = i * 16 + 2, high - rise + 7
        pole(sheet, ((x, top), (x, high + 31)), (4, -0.4, POLE), random)
        lashing(sheet, (x - 1, top + 2, 6, 3), random)
        weeds(sheet, (x, low - 3), 9, random)

    soaked(sheet, ROAD - high)

    return drawn(sheet)


def gate(seed=5):
    """The head of the bridge: two tall poles with one long pole across, cords and krama on it."""
    random = np.random.default_rng(seed)
    wide, tall = 76, 78
    sheet = blank((wide, tall))
    standing(sheet, 8, 6, tall - 1, (5, 0.2, POLE), random)
    standing(sheet, 62, 0, tall - 1, (5, 0, POLE), random)
    pole(sheet, ((0, 17), (wide - 2, 14)), (4, 0.4, GOLD), random)
    cut_end(sheet, (0, 17), 4, 5)
    for x, y in ((10, 17), (64, 14)):
        cross(sheet, (x, y), random)
    sag(sheet, ((13, 21), (63, 19)), 7, 4.6, CORD)
    for x in (4, 58):
        lashing(sheet, (x + 3, tall - 5, 7, 4), random)

    return drawn(sheet)


def mark(seed=9):
    """A lone tall pole over the deck: the boats' mark for the way under the bridge, a krama tied to it."""
    random = np.random.default_rng(seed)
    sheet = blank((16, 74))
    standing(sheet, 3, 0, 73, (4, 0.1, POLE), random)
    lashing(sheet, (2, 69, 6, 4), random)

    return drawn(sheet)


def build():
    keep('br-gate', gate())
    keep('br-mark', mark())
    keep('br-rail-96', rail(96, 15, tall=(2,)))
    keep('br-rail-128', rail(128, 21, tall=(1, 3)))
    keep('br-treads-up', tread_posts((24, 32), 6))
    keep('br-treads-down', tread_posts((32,), 8, brace=False))


if __name__ == '__main__':
    build()
