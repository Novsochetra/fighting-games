"""The plinth under the great wall of the Garuda Court left of the fight's screen (`court/plinth-way`): its ledge out of the slabs of the
terrace of `court-more-2`, and under it slabs of the scene's own plinth. Terrace and left base stand before most of it.

    ~/flux3-env/bin/python pk_court_painted_way_plinth.py
"""
from pk_court_painted_cut import of_the_scene, screen
from pk_court_painted_floor import stone
from pk_court_painted_plinth import DULL, PLINTH, SLAB_LIGHT
from pk_court_painted_save import kept
from pk_court_painted_soft import boxed, worn
from pk_court_painted_way import END, FIRST, own
from pk_hall_painted_roof_stones import JOINT
from pk_wall_painted_cut import keyed, lay_on
from pk_wall_painted_fitted import fitted

ROW, FOOT = 147, 184
# the terrace's slabs by their columns, their kind, how many columns wider, and the offset each begins at, in the order they lie in
LEDGE_ROWS = (157, 169)
LEDGE = (((8, 37), 'sand', 0, -141), ((129, 157), 'honey', 0, -112), ((37, 77), 'sand', 0, -84), ((77, 129), 'honey', -8, -44))
LOWER = -3
# the wide stones of the plain wall under it, as beside the pedestal of the fight: number, kind, offset, row, wider; and the last columns
# of the slab that the scene's own edge cuts
UNDER = (('21', 'sand', -126, 155), ('13', 'honey', -58, 156, -14))
CUT = ((0, 157, 4, 184), 'honey', -4)
# from this row on the arch of the terrace is open there
OPEN, OPEN_ROW = (-140, -68), 162
# the ledge is no floor: its corners are gone, at its end and at the joints
OUTER = ((-141, 147, -138, 149), (-141, 149, -140, 150))
CORNERS = ((-86, 147, -82, 148), (-113, 147, -110, 148), (-45, 147, -43, 149))


def ledge(on):
    for (left, past), kind, wider, offset in LEDGE:
        box = (left, LEDGE_ROWS[0], past, LEDGE_ROWS[1])
        slab = boxed(keyed(own(END), box), ((*box, kind),), box[:2], SLAB_LIGHT, dull=DULL)
        lay_on(on, fitted(slab, wider, LOWER), FIRST + offset, ROW)

    return on


def plinth():
    on = screen()
    on[ROW + 4:FOOT, FIRST + UNDER[0][2]:FIRST] = (*JOINT[0], 255)
    for number, kind, offset, row, *longer in UNDER:
        lay_on(on, stone(number, kind, *longer, lighter=SLAB_LIGHT), FIRST + offset, row)
    box, kind, offset = CUT
    lay_on(on, boxed(of_the_scene(box), ((*box, kind),), box[:2], SLAB_LIGHT), FIRST + offset, box[1] - PLINTH[1] + ROW)
    left, past = OPEN
    on[OPEN_ROW:, FIRST + left:FIRST + past] = 0

    for boxes, behind in ((OUTER, 0), (CORNERS, (*JOINT[0], 255))):
        on = worn(ledge(on) if boxes is OUTER else on, [(FIRST + x0, y0, FIRST + x1, y1) for x0, y0, x1, y1 in boxes], behind)

    return on


if __name__ == '__main__':
    kept('plinth-way', plinth(), 60, anchor='left', first=FIRST)
