"""The decks of the crossing, board by board: each laid by hand with a rhythm of its own, so neither the
raft nor its two landings show an even row of ends."""
import numpy as np

from bm_kit_matter import noise
from bm_props_matter import blank, put
from bm_props_parts import knot
from bm_props_wood import twist
from bm_sets_cut import LINE

# the rows of a deck's front: its walk line, its face, the dark under it; a proud board hangs lower
FACE, PROUD = 7, 2


def board_end(wide, seed, base, tall):
    """One board seen from its end: a lit lip, its grain, its foot in the shade."""
    grain = noise((16, 16), (5, 2), seed)[:tall, :1] * 0.12 + noise((16, 16), (2, 2), seed + 3)[:tall, np.arange(wide) % 16] * 0.06
    face = base + grain - np.linspace(-0.05, 0.16, tall)[:, None]
    face[0] = LINE
    face[1] = base + 0.27
    face[-1] = LINE
    face[1:-1, -1] = 0.16
    face[1:-1, 0] = np.minimum(face[1:-1, 0] + 0.1, 0.95)

    return face


def deck(boards, seed=0, ropes=(), gap_shows=0.3):
    """`boards` left to right: (its width, what it is). `-` is one like the others, `^` one that stands
    proud, `o` an old grey one, `_` a place where one is gone, `s` one split down its end."""
    wide = sum(width for width, _ in boards)
    out = blank(wide, FACE + PROUD)
    random = np.random.default_rng(seed)
    x = 0
    for i, (width, kind) in enumerate(boards):
        if kind == '_':
            # its bearer runs on: a foot finds that, and what is under the deck shows below it
            out.light[0:3, x:x + width] = np.array([LINE, gap_shows, LINE])[:, None]
            out.ink[0:3, x:x + width] = 'old_timber'
            x += width
            continue

        tall = FACE + (PROUD if kind == '^' else 0)
        base = {'^': 0.72, 'o': 0.56}.get(kind, 0.62) + random.uniform(-0.09, 0.07)
        put(out, board_end(width, seed * 31 + i, base, tall), 'old_timber' if kind == 'o' else 'new_timber', x, 0)
        if kind == 's':
            out.light[2:5, x + width // 2] = 0.12

        if width > 8 and random.uniform() < 0.6:
            out.light[3, x + width // 2], out.ink[3, x + width // 2] = 0.2, 'iron'

        x += width

    for at in ropes:
        put(out, twist(FACE + 1, 4).T, 'rope', at, 0)
        knot(out, at, 1)

    return out
