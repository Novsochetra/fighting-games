"""The bats asleep in the chimney: hundreds of them, hung in ranks under every shelf and down the dark of
the wall, and the frames in which now these, now those turn their heads to the hoist going by."""
import numpy as np

from pb_kit_cave_matter import ramp
from pb_rides_draw import from_letters, stamp

COAT = ramp('#14242b', '#22333a', '#33454a', '#4d5a55', '#6f6a52', '#9a7a4a', '#d9a85c')
# the nearer and larger, its head straight down, to the left, to the right
BODY = ['....k....', '...kwk...', '..kwswk..', '..kwssk..', '.kwsbswk.', '.kwsbbsk.', '.kwsbbsk.', '.kwsbbsk.', '..kwbsk..']
HEADS = {
    'asleep': ['..khhhk..', '...khk...', '...a.a...'],
    'left': ['.khhhk...', '.kehhk...', '..aka....'],
    'right': ['...khhhk.', '...khhek.', '....aka..'],
    'front': ['..khhhk..', '..kehek..', '..a.k.a..'],
}
SMALL = ['..k..', '.kwk.', '.wsk.', 'kwbsk', 'kwbsk', 'kwbsk', '.khk.']
SMALL_HEADS = {'asleep': ['.a.a.'], 'left': ['ea.a.'], 'right': ['.a.ae'], 'front': ['.e.e.']}


def inks(lit):
    """Each bat a little lighter or darker than the next, warmer near a flame."""
    tone = lambda step: COAT[int(np.clip(round(step + lit), 0, 6))]

    return dict(k=COAT[0], w=tone(2.1), s=tone(1.7), b=tone(3.5), h=tone(3.2), a=tone(4.8), e=np.array((255, 236, 170)))


def sleeper(look, lit, small):
    rows = SMALL + SMALL_HEADS[look] if small else BODY + HEADS[look]

    return from_letters(rows, inks(lit))


def ranks(random, left, right, row, deep, small=False):
    """A colony under a shelf: thick in its middle and thin at its ends, the hindmost first, packed as
    close as they get, never in rows."""
    half, middle = (right - left) / 2, (right + left) / 2
    tall, wide = (5, 4.4) if small else (7, 6)
    spots = []
    for rank in range(deep, -1, -1):
        x = left + random.uniform(0, 4)
        while x < right:
            share = 1 - ((x - middle) / half) ** 2
            if rank <= deep * share * random.uniform(0.7, 1.25):
                spots.append((round(x), round(row + rank * tall + random.uniform(-3.4, 3.4) - 4 * (1 - share)), small))
            x += random.uniform(wide * 0.8, wide * 1.7)

    return spots


def colonies(random, places):
    return [bat for left, right, row, deep, small in places for bat in ranks(random, left, right, row, deep, small)]


def drawn(size, bats, light, turned, seed):
    """All of them; `turned` is the share awake in this frame. Those by a flame are lit by it."""
    random = np.random.default_rng(seed)
    picture = np.zeros((size[1], size[0], 4), np.uint8)
    for number, (x, row, small) in enumerate(bats):
        awake = random.random() < turned
        look = random.choice(('left', 'right', 'front', 'front')) if awake else 'asleep'
        own = np.random.default_rng(number).normal(0, 0.45)
        lit = light[np.clip(row, 0, size[1] - 1), np.clip(x, 0, size[0] - 1)] * 1.6 + own - small * 0.5
        stamp(picture, sleeper(look, lit, small), x, row)

    return picture
