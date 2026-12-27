"""The Garuda Court's ground, `pk-court`: worn sandstone paving on a kerb and a wall of one laterite, which
`pk_court_mural.py` lays for the court's very columns.

    python3 pk_court_kit.py
"""
from pk_court_ends import nook, slab_end
from pk_court_fringe import hanging
from pk_court_inks import GRADE
from pk_court_mural import KERB, WIDTH, kerb, layer, wall
from pk_court_paving import paved, slab_of
from pk_court_sand import drift_of
from pk_sheet import clear, sheet
from pk_sheet_edges import foot_corner, side, thin_course
from pk_sheet_runs import CELL, LIP, mirrored, planted
from pk_sheet_save import save_kit
from pk_sheet_stones import INK

# left to right over 512: how many cells wide each slab is, its tone and wear. A slab begins wherever the drawer sets the
# end of a step (cells 2, 18, 27)
SLABS = (
    (2, 'paving', ''), (4, 'paving-old', 'crack'), (3, 'paving', ''), (4, 'paving-old', 'trodden'), (3, 'paving', 'flake'), (2, 'paving', ''),
    (4, 'paving-old', ''), (3, 'paving', 'trodden'), (2, 'paving', ''), (2, 'paving-old', 'chip-l'), (3, 'paving', ''),
)
# sand in the wall's joints: (row under its line, (from, to)) on the sheet, then (which, column, course)
DRIFTS = [(30, (184, 206)), (79, (33, 50)), (30, (137, 156))]
LYING = [(2, 352, 2), (1, 486, 1), (5, 128, 4), (3, 300, 6), (2, 170, 8)]
# the hanging strip from left to right: a corbel, or a cluster of broken stones so wide; then its roots.
# None from column 384 to 448: they fall in the raiders' tunnel, where a root's tips would hang over the brazier's fire
HANGING = [38, 'long', 30, 'small', 44, 'plain', 34, 'long', 26, 'small', 46, 'plain', 32, 'small', 40, 'long', 36, 'plain', 24, 'small', 0]
ROOTS = [(0, 20), (3, 74), (1, 118), (2, 170), (0, 214), (3, 262), (2, 318), (1, 366), (3, 470)]


def edges():
    """The sides, corners and ends: slabs cut whole to a cell, over quoins and kerb stones of the wall's own laterite."""
    low = layer('dusk', 23)

    def end(i, hands):
        return slab_end(slab_of(CELL, 'paving' if i % 2 else 'paving-old', seed=70 + i), low.finished(None, (13, KERB)), hands)

    ends = {hand: end(i, hand) for i, hand in enumerate('lr')}

    return {
        'sides': {hand: side(layer('dusk', 31 + i, {3: 'pits'}), [None], hand) for i, hand in enumerate('lr')},
        'ends': ends,
        'risers': {'l': [end(2, 'l'), end(3, 'l')], 'r': [end(4, 'r'), end(5, 'r')]},
        'feet': {hand: foot_corner(layer('foot', 41), None, hand) for hand in 'lr'},
        'tread_ends': {hand: ends[hand][LIP:LIP + CELL // 2] for hand in 'lr'},
        'lone': end(6, 'lr'),
        'nooks': {hand: nook(low.finished(None, (6, KERB)), hand) for hand in 'lr'},
    }


def sand_in_joints(picture):
    drifts = [drift_of(picture, walk, span) for walk, span in DRIFTS]
    drifts += [mirrored(drift) for drift in drifts]

    return [(drifts[which], x, course, False) for which, x, course in LYING]


def main():
    picture = sheet('pk-ground-court')
    top = paved([slab_of(cells * CELL, tone, wear, seed=i) for i, (cells, tone, wear) in enumerate(SLABS)], kerb())
    joint = clear(2 * CELL, WIDTH)
    joint[LIP:, [0, -1]] = [*INK, 255]
    parts = {
        'fill': planted(wall(), sand_in_joints(picture)),
        'mat': joint,
        'top': top,
        'ledge': top,
        'foot': thin_course(layer('foot', 15), WIDTH, tall=10, first=1),
        'tread': top[LIP:LIP + CELL // 2],
        **edges(),
    }

    save_kit('pk-court', parts, hanging(layer('foot', 63), HANGING, WIDTH, ROOTS), GRADE, colours=56)


if __name__ == '__main__':
    main()
