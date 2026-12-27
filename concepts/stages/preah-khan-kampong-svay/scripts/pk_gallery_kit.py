"""The Fallen Galleries' ground and the moat's quays, `pk-gallery`, out of ChatGPT's `pk-ground-gallery`: coursed
sandstone under worn paving on a band of lotus petals, corbels and fig roots under every ledge.

    python3 pk_gallery_kit.py
"""
import numpy as np

from pk_gallery_broken import broken, seated
from pk_gallery_ends import beam_end, halves, paving_end, topped_end, tread_end
from pk_gallery_litter import litter
from pk_gallery_mortar import settled
from pk_gallery_paving import paved, slab_of
from pk_gallery_tone import aged, all_aged
from pk_gallery_under import DEEP, ROOT, TALL, beam, corbel, fig_roots, hung, rooted
from pk_gallery_wall import WIDTH, gallery_wall, low_corner, low_course, painted_stones, sides
from pk_sheet import clear, sheet
from pk_sheet_crest import edged, edged_ends
from pk_sheet_runs import CELL, LIP, over
from pk_sheet_save import save_kit
from pk_sheet_stones import is_dark, toned

HALF = CELL // 2
# how much of its stone's light a crack in the paving keeps
CRACKED = 0.86
GRADE = {'saturation': 0.98, 'brightness': 0.92, 'dusk': 0.3}

# the painter's slabs on the halved sheets, his galleries' and his court's: (sheet, the arris's row, columns)
SLABS = [
    *[('gallery', 20, (147, 167)), ('gallery', 20, (167, 194)), ('gallery', 20, (194, 212))],
    *[('court', 33, (134, 167)), ('court', 33, (167, 212)), ('court', 82, (33, 71)), ('court', 82, (71, 129))],
]
# (which slab, cells long, brightness) from left to right, 32 cells in all
PAVING = [
    *[(1, 2, 1.0), (4, 3, 0.95), (0, 2, 1.02), (6, 4, 0.98), (2, 1, 0.92), (3, 2, 1.0), (5, 3, 0.94)],
    *[(1, 2, 0.95), (6, 3, 1.02), (2, 1, 1.0), (4, 3, 1.0), (3, 2, 0.93), (2, 2, 1.0), (5, 2, 0.98)],
]
# the columns of each painted corbel's steps
CORBELS = [
    *[((117, 131), (120, 129), (122, 127)), ((156, 172), (159, 169), (161, 167))],
    *[((197, 212), (200, 211), (202, 209)), ((232, 247), (235, 245), (236, 243))],
]
# (cell, which corbel, how many steps are left of it)
HANGING = [(1, 0, 3), (4, 1, 3), (7, 3, 3), (11, 2, 3), (14, 0, 3), (18, 3, 3), (21, 1, 2), (25, 2, 3), (28, 0, 3)]
# (which root, its mirror from 2 on; its left column)
ROOTED = [(1, 22), (2, 52), (0, 101), (1, 236), (0, 280), (3, 334), (2, 362), (2, 399), (1, 440), (1, 480)]

# what lies on the paving: (kind, which, its cell, columns in, rows over the edge)
LITTER = [
    *[('leaves', 0, 2, 0, 2), ('tuft', 0, 5, 1, 0), ('sand', 0, 8, 0, 0), ('leaves', 1, 10, 0, 1), ('leaves', 2, 13, 1, 3)],
    *[('sand', 1, 16, 1, 0), ('tuft', 1, 19, 0, 0), ('leaves', 3, 21, 0, 2), ('leaves', 6, 22, 1, 1), ('sand', 0, 25, 1, 0)],
    *[('leaves', 4, 28, 0, 1), ('tuft', 0, 30, 0, 0)],
]


def crack_healed(slab):
    """The painter's cracks run in from a joint as black scribbles: they stay, as a shade of the stone they are in. The slab's
    last row and last column are its line, and beside its joints a corner may be gone."""
    face = np.zeros(slab.shape[:2], bool)
    face[1:-1, 2:-2] = True
    crack = face & is_dark(slab)
    out = slab.copy()
    for y in np.flatnonzero(crack.any(1)):
        stone = np.median(slab[y, ~is_dark(slab)[y], :3], axis=0)
        out[y, crack[y], :3] = stone * CRACKED

    return out


def slabs_of(pictures):
    slabs = []
    for which, cells, brightness in PAVING:
        name, edge, span = SLABS[which]
        slabs.append(toned(crack_healed(slab_of(pictures[name], edge, span, cells * CELL)), brightness))

    return slabs


def underside(picture, stones):
    """What hangs under every ceiling: corbels in the middle of their cells, broken stones between them, fig roots."""
    pieces = [(broken(stones, [cell for cell, _, _ in HANGING], WIDTH, DEEP - ROOT), 0, ROOT)]
    pieces += [(corbel(picture, CORBELS[which][:steps]), cell * CELL, ROOT) for cell, which, steps in HANGING]
    under = hung(pieces, WIDTH, TALL)
    # only now, as a corbel leaves a slit on either side of it too
    under[ROOT:] = seated(under[ROOT:])

    return rooted(under, fig_roots(picture), ROOTED)


def ends_of(slabs, seed):
    """A cell of air over a cell of rounded paving, a hand, off slabs with no joint in that cell."""
    out = {}
    for i, hand in enumerate('lr'):
        slab = slabs[(seed + i) % len(slabs)][:, 3:3 + CELL]
        out[hand] = topped_end(paving_end(slab, hand), clear(LIP, CELL))

    return out


def edges(slabs, stones, beams):
    wide = [slab for slab in slabs if slab.shape[1] > CELL * 2]
    worn = edged_ends({'ends': ends_of(wide, 1), 'risers': {hand: [ends_of(wide, seed)[hand] for seed in (2, 4)] for hand in 'lr'}})
    ends = worn['ends']
    feet = {
        hand: np.concatenate([low_corner(stones, hand), beam_end(beams[:, at:at + CELL], hand)])
        for hand, at in (('l', 100), ('r', 180))
    }

    return {
        'sides': sides(stones),
        **worn,
        'ledge_ends': ends,
        'feet': feet,
        'tread_ends': {hand: tread_end(wide[at][:, 3:3 + CELL], hand) for hand, at in (('l', 0), ('r', 3))},
        'lone': halves(ends['l'], ends['r']),
    }


def main():
    pictures = {name: sheet(f'pk-ground-{name}') for name in ('gallery', 'court', 'road')}
    picture = pictures['gallery']
    stones, slabs = painted_stones(), slabs_of(pictures)

    top = edged(np.concatenate([clear(LIP, WIDTH), paved(slabs, 3)]), 6)
    lying = litter(pictures, LITTER, WIDTH)
    beams = beam(np.concatenate(slabs, axis=1), 4)
    # where lower ground meets a wall there is only the joint between them
    meeting = clear(LIP + CELL, WIDTH)
    parts = {
        'fill': settled(aged(gallery_wall(stones)), wraps=True),
        'mat': meeting,
        'top': over(aged(top), lying),
        'ledge': over(aged(top), lying),
        'foot': aged(np.concatenate([low_course(stones, 17), beams])),
        'tread': aged(top)[LIP:LIP + HALF],
        **all_aged(edges(slabs, stones, beams)),
    }

    save_kit('pk-gallery', parts, aged(underside(picture, stones)), GRADE)


if __name__ == '__main__':
    main()
