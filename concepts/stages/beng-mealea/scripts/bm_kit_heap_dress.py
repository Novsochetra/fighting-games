"""What lies on the heap and hangs in its hollow, for the zone's builder to set by hand at uneven
distances: dry grass that stands, moss that comes over an edge, a root and a glint of wet for the
hollow under the hoist.

    python bm_kit_heap_dress.py          # into the game, dress/heap-kit-<name>.png
"""
import numpy as np
from PIL import Image

from bm_art import save
from bm_inks import ROOT, STRAW, WATER, in_light
from bm_kit_bank_roots import strand
from bm_kit_heap import GREEN, STONES, ZONE
from bm_kit_heap_straw import clump
from bm_kit_matter import paint

ROOTS = in_light(ROOT, ZONE)
# dry grass at the blue hour: a step darker than by day, green where it bends over, pale at its tips
STRAWY = in_light(STRAW, ZONE)
DRY = np.vstack([STRAWY[:4], GREEN[4:5], STRAWY[5:]])
STRAWS = ('fan', 'tuft', 'bent', 'mound', 'swept')
# moss over an edge, row by row from three over the walk line down: its light, its body, its dark foot
PADS = {
    'moss-0': (
        '...4433..44....',
        '.443334433344..',
        '33323332333333.',
        '2322.2232.22322',
        '.21...21...21.1',
        '..1...1....1...',
    ),
    'moss-1': (
        '....444...',
        '..44333443',
        '3333233332',
        '22.2322.21',
        '1...21...1',
        '....1.....',
    ),
    'moss-2': (
        '.....4443.....444......',
        '..44433333444433334....',
        '3333323333333233333333.',
        '232233223.2332.22322232',
        '.21.22.21..21...21.2.1.',
        '.1..21..1..2....1..1...',
        '....1......1...........',
    ),
}


def pixels(rows):
    art = np.array([list(row) for row in rows])

    return np.where(art == '.', np.nan, np.where(art == '.', '0', art).astype(float))


def hanging_root(seed=5):
    """One stout root and two thin ones, down out of a ceiling."""
    out, random = np.full((30, 26), np.nan), np.random.default_rng(seed)
    for x, long, wide, tone in ((6, 19, 1, 2.6), (19, 24, 1, 2.8), (11, 30, 3, 3.6)):
        strand(out, (0, x), long, wide, dict(tone=tone, fades=1.3), random)

    return paint(out, ROOTS)


def glint():
    """Water that lies on the floor of the hollow and has the last of the sky in it."""
    rows = ('..2223333222....', '.334566543322222', '..1223445433221.')

    return paint(pixels(rows), WATER['blue'])


def lying():
    """One pale stone fallen in from the edge, in front of the dark."""
    rows = (
        '....555......', '..5544433....', '.554443333...', '54444333322..', '4444333322211', '3443333222110', '1222222111100',
    )

    return paint(pixels(rows), STONES)


def pieces():
    made = {f'straw-{i}': paint(clump(kind), DRY) for i, kind in enumerate(STRAWS)}
    made |= {name: paint(pixels(rows), GREEN) for name, rows in PADS.items()}

    return {**made, 'root': hanging_root(), 'glint': glint(), 'stone': lying()}


def trimmed(art):
    rows, columns = np.nonzero(art[..., 3])

    return Image.fromarray(art[rows.min():rows.max() + 1, columns.min():columns.max() + 1])


if __name__ == '__main__':
    for name, art in pieces().items():
        picture = trimmed(art)
        save(picture, f'backdrops/beng-mealea/dress/heap-kit-{name}.png', 16)
        print(name, picture.size)
