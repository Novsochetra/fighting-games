"""The landing's own banks: what is left of the first bund past the causeway, a low turfed lip of clay over
the flood that the hero walks dead level, and before the path low ledges in the water, planted with young
rice. In the bund the walk line is row `LINE`."""
import numpy as np

from pd_kit_atlas import WALK, lay
from pd_kit_fields import CLAY, GRASS, STUBBLE, top
from pd_kit_matter import noise
from pd_zone_fields_dike import dike, toned
from pd_zone_fields_ledge import ledge
from pd_zone_fields_piers import stepped
from pd_zone_fields_shore import PEWTER
from pd_zone_fields_tools import blank, picture

LINE = 9
# the world column its left end lies on, how wide it is, how far its clay goes down under the lowest flood
WORLD, WIDE, DEEP = 212, 96, 14
# the flood's own line under the walk line, where the clay is dark with wet
WET = 6
# last year's rice, cut a hand over the ground: each clump's column and how many stalks
STALKS = ((9, 3), (21, 4), (30, 2), (47, 4), (58, 3), (66, 2), (81, 4))
# tufts that nobody cut: column, how tall
TUFTS = ((15, 4), (39, 5), (53, 3), (74, 5), (89, 4))


def clay_lip():
    """The bund's face over the water: clods lit along their tops, washed in under the turf here and there,
    dark where the flood wets it, its left end lost behind the causeway's last pile."""
    height = LINE + DEEP
    down = np.arange(height)[:, None] - LINE
    clods = stepped(WIDE, 311, 0, 2, (5, 11))
    lit = np.select([down == 3 + clods[None], down < 3 + clods[None], down >= WET], [0.3, -0.42, -0.4], 0.06)
    out = toned(dike((WORLD, 184 - LINE), (WIDE, height), 184), lit + noise((96, 32), (6, 3), 312)[:height, :WIDE] * 0.1)
    ends = np.minimum(np.arange(WIDE), 99)[None]
    out[(down < 1) | (ends < 3 - (down > 4) * 2)] = 0
    # what parts one clod from the next runs aslant, never straight down
    for i, column in enumerate(np.flatnonzero(np.diff(clods))):
        for step in range(4 + i % 3):
            x = column + round(step * (0.7, -0.6, 1)[i % 3])
            if 0 <= x < WIDE:
                out[LINE + 3 + step, x, :3] = CLAY[1 if step < 3 else 2]

    return out


def tuft(out, spec, lean, seed):
    """Blades fanned from one root, straw at their tips, bent right by `lean`."""
    (column, tall), random = spec, np.random.default_rng(seed)
    for side in (-1, -0.4, 0.3, 1):
        long = tall - (abs(side) > 0.9) + int(random.integers(0, 2))
        for step in range(long):
            share = step / long
            x = round(column + side * (1 + share * 1.6) + lean * share ** 2)
            if 0 <= x < WIDE:
                out[LINE - step, x] = (*GRASS[int(np.clip(2 + share * 4, 1, 6))].round().astype(int), 255)

    return out


def stalks(out, spec, seed):
    """One clump of cut stalks, two or three pixels of straw, pale where the knife went."""
    (column, count), random = spec, np.random.default_rng(seed)
    for i in range(count):
        x, tall = column + i * 2, int(random.integers(2, 4))
        for step in range(tall):
            out[LINE - step, x] = (*STUBBLE[3 if step == tall - 1 else 2 - (step == 0)].round().astype(int), 255)

    return out


def worn_mat(mat):
    """The path's turf is trodden: thin where feet go, a longer lock of it let down here and there."""
    long = 5 + stepped(WIDE, 316, -2, 3, (2, 6))

    return np.arange(len(mat))[:, None] < long[None]


def bund(lean):
    out = clay_lip()
    mat = top(WIDE, 313)[WALK - 2:WALK + 11]
    out[LINE - 2:LINE + 11] = lay(out[LINE - 2:LINE + 11], np.where((mat[..., 3:] > 0) & worn_mat(mat)[..., None], mat, 0))
    for i, spec in enumerate(STALKS):
        out = stalks(out, spec, 320 + i)
    for i, spec in enumerate(TUFTS):
        out = tuft(out, spec, lean, 340 + i)

    return picture(out)


def bund_foam(beat):
    """The flood against the bund's foot: a broken lip of foam that shifts, and what it lets go."""
    out = blank(WIDE, 3)
    broken = noise((96, 16), (6, 3), 315)[0]
    for x in range(2, WIDE):
        if broken[(x + beat) % 96] > 0.12:
            out[0, x] = (*PEWTER, 230)
        if broken[(x + 9 - beat) % 96] > 0.5:
            out[1, x] = (*PEWTER, 150)
        if broken[(x + 40 + beat * 2) % 96] > 0.62:
            out[2, x] = (*PEWTER, 90)

    return picture(out)


def landing_pieces():
    out = {f'fields-bund-{i}': bund(lean) for i, lean in enumerate((0, 1, 2))}
    out.update({f'fields-bund-foam-{beat}': bund_foam(beat) for beat in range(4)})
    out.update({f'fields-ledge-{name}-{frame}': ledge(name, frame, 300 + i) for i, name in enumerate(('long', 'mid')) for frame in range(3)})

    return out
