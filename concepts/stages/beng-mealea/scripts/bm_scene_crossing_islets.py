"""The two islets of the open water: the sugar palms off the far landing, and a low mound off the
fishers' stage, with a tussock of seeding grass on it. What the wind moves of them is in frames."""
import numpy as np

from bm_art import trimmed
from bm_scene_crossing_crowns import leaves
from bm_scene_crossing_parts import RAMPS, aired, clear, lay, parts_of, picture
from bm_scene_crossing_sugar import sugar_heads, sugar_stems
from bm_scene_crossing_things import afloat

# the palms frame the great tower and hide nothing: their left edge, their waterline, how far their heads go
PALMS, LEAN = (912, 179), 3
# the low islet: its left edge and its waterline, and how tall its tussock is
LOW, TALL = (314, 177), 30


def mound():
    """A low back of bushes in the water, small enough to leave air between the fishers' net and the raft."""
    out = clear(48, 26)
    for x, wide, tall, seed, ramp in ((0, 30, 13, 58, 'leaf'), (21, 17, 6, 66, 'leaf')):
        lay(out, leaves(wide, tall, seed, ramp, size=4), x, out.height - 1)

    return aired(trimmed(out), 0.34)


def islets(out):
    """Both on their strip, without what the wind moves."""
    afloat(out, mound(), *LOW, 0.0, 6)

    return afloat(out, sugar_stems(), *PALMS, 0.0, 2, deep=0.3)


def bent(piece, lean, power=1.6, late=0):
    """A row at a time down the wind, the top the furthest, what hangs from it a beat later."""
    rgb, solid = parts_of(piece)
    out = clear(piece.width + LEAN * 2, piece.height)
    for row in range(piece.height):
        up = (piece.height - row) / piece.height
        shift = round(lean * up ** power + late * (up > 0.5) * np.sin(row * 0.7) * 0.7)
        out.paste(picture(rgb[row:row + 1], solid[row:row + 1]), (LEAN + shift, row))

    return out


def palms_in_the_wind():
    """Four pictures of the palms' heads: they go a pixel or two, their under leaves later than the rest."""
    heads = sugar_heads()

    return [bent(heads, lean, late=late) for lean, late in ((0, 0), (1.4, 0), (1.8, 1), (0.8, 1))]


def tussock():
    """Blades from one root, the outer ones bent over, every third gone to seed."""
    tall, wide = TALL + 4, 40
    pixels, random = np.asarray(clear(wide, tall)).copy(), np.random.default_rng(14)
    leaf = RAMPS['leaf']
    for number in range(15):
        way = (number * 4 % 15) / 7 - 1
        long = TALL * (1 - 0.4 * abs(way)) * random.uniform(0.74, 1)
        for up in np.arange(0, long, 0.5):
            share = up / long
            row, x = tall - 1 - round(up * (1 - 0.3 * abs(way) * share)), round(wide / 2 + way * (2 + 16 * share ** 1.5))
            seeded = number % 3 == 0 and share > 0.7
            pixels[row, x] = (*leaf[2 if share < 0.12 else 5 if seeded else (4, 2, 3)[number % 3]], 255)
            if seeded and row % 2:
                pixels[row, x + (1 if way > 0 else -1)] = (*leaf[4], 255)

    return aired(picture(pixels[..., :3].astype(float), pixels[..., 3] > 0), 0.3)


def tussock_in_the_wind():
    """Grass gone to seed on the low islet, in frames on a loop of its own (beng-mealea-crossing-air.js)."""
    return [bent(tussock(), lean, 1.3) for lean in (0, 1.2, 2.2, 1)]
