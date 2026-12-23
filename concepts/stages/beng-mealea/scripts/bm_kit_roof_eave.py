"""The eave: the ribs end in a band of lotus petals that stand on a cornice, each touching the next at
its foot, the tips of a second row between them. They were cut by hand and have had their own bad luck,
so no two side by side are as high, as upright or as worn."""
import numpy as np

from bm_kit_matter import noise

PETALS, CORNICE = 10, 5
EAVE = PETALS + CORNICE
# tones of a petal's own stone, a dot is the ground behind it: a raised rim round a sunk face, a rib up
# its middle, a dark line before the next. Whole, narrow, stout, its tip off, split down the middle, worn
# flat, all but its foot gone
SHAPES = (
    ('.....6.....', '....653....', '....654....', '...64543...', '..6445434..', '.644454334.', '64344543341', '64334543341', '64334543341', '54334533341'),
    ('........', '...6....', '...64...', '..6453..', '..6454..', '.644543.', '64345341', '64345341', '64345341', '54345341'),
    ('............', '............', '.....664....', '...6645543..', '..644455434.', '.64444554334', '643444554331', '643344554331', '643344554331', '543344553331'),
    ('...........', '...........', '....3......', '..664.3....', '..6445434..', '.644454334.', '64344543341', '64334543341', '64334543341', '54334533341'),
    ('...........', '....6......', '....65.4...', '...645.43..', '..6445.434.', '.64445.1334', '643445.1341', '6434451.341', '64334513341', '54334513341'),
    ('...........', '...........', '...........', '....554....', '..5444443..', '.544444433.', '54444444331', '54444444331', '54444444331', '44444443331'),
    ('.........',) * 6 + ('.64......', '6434..4..', '643451341', '543453341'),
)
ODDS = (0.3, 0.14, 0.16, 0.15, 0.06, 0.07, 0.12)
# how wide a petal may be cut, and the lengths of the eave that lie in light and in shade by turns
WIDES, TURNS = (9, 15), (26, 58)
GROUND, BETWEEN = 1.5, (2, ('...4...', '..442..', '..4331.', '.443321', '4433321'))
# a fillet that takes the light, a round, a groove, a fascia, its foot
MOULDING = (5.0, 3.8, 1.2, 3.1, 1.6)


def cut(rows, own=0.0):
    return np.array([[np.nan if mark == '.' else float(mark) + own for mark in row] for row in rows])


def set_in(out, art, left, top):
    """A carved piece over the band, cut where the band ends."""
    part = out[top:top + art.shape[0], max(0, left):max(0, left + art.shape[1])]
    art = art[:, max(0, -left):][:, :part.shape[1]]
    part[:] = np.where(np.isnan(art), part, art)


def one_petal(kind, own, random):
    """A shape at its own width, now and then leaning on its neighbour."""
    art = cut(SHAPES[kind], own)
    wide = int(random.integers(*WIDES)) if kind != 1 else art.shape[1]
    art = art[:, np.round(np.linspace(0, art.shape[1] - 1, wide)).astype(int)]
    if random.random() < 0.16:
        lean = int(random.choice((-1, 1)))
        for row in range(PETALS):
            art[row] = np.roll(art[row], lean * ((PETALS - 1 - row) // 4))

    return art


def petals(wide, random):
    """The band as tones, and which of its columns lie in shade: a length in the light, the next out of it."""
    out, shade = np.full((PETALS, wide), GROUND), np.zeros(wide, bool)
    out[:2] = 0.8
    feet, x, last, turn, until = [], int(random.integers(-4, 1)), -1, random.random() < 0.5, 0
    while x < wide:
        kind = int(random.choice(len(SHAPES), p=ODDS))
        kind = 0 if kind == last and kind else kind
        if x >= until:
            turn, until = not turn, x + int(random.integers(*TURNS))

        own = float(random.uniform(-0.3, 0.5)) - 0.5 * turn
        art = one_petal(kind, own, random)
        feet.append((x, art, own))
        shade[max(0, x):x + art.shape[1]] = turn
        x, last = x + art.shape[1], kind

    for x, _, own in feet:
        set_in(out, cut(BETWEEN[1], own * 0.5 - 1.2), x - 4, BETWEEN[0])

    for x, art, own in feet:
        set_in(out, art, x, 0)

    return out, shade


def moulding(wide, seed):
    """The cornice, in lengths that end at joints of their own, its light worn off in places."""
    random = np.random.default_rng(seed)
    rough = noise((max(wide, 32), 32), (8, 2), seed)[:CORNICE, :wide]
    out = np.repeat(np.array(MOULDING)[:, None], wide, 1) + rough * 0.9
    x = 0
    while x < wide:
        long = int(random.integers(22, 52))
        out[:, x:x + long] += random.uniform(-0.5, 0.3)
        out[:, x] = 0.6
        out[:-1, (x + 1) % wide] += 0.8
        if random.random() < 0.35:
            first = x + int(random.integers(4, 16))
            out[:2, first:first + int(random.integers(3, 8))] -= 1.8

        x += long

    return out
