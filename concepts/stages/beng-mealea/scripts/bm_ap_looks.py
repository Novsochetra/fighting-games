"""How the locks of her hair lie, are lit and are cut short in the strips that throw it."""
from dataclasses import replace

from bm_ap_figure import Look

# two by two the locks of a mass that swings as one run out in one tip
GATHERED = Look(short=('b1', 'b4', 'b6', 'b8', 'f5'))


def striking(furthest, others, thin=()):
    """Which locks the light of a blow runs out along, and how: the ones that reach the `furthest` are the brightest,
    and what flies loose over them only gleams at its end."""
    reach = dict.fromkeys(('b2', 'b3', 'b4', 'b5'), furthest)

    return tuple({**dict.fromkeys(('b6', 'b7', 'b8', 'b9', 'f4', *thin), others), **reach}.items())


# out of her parting and over her brow it comes, and past her face
RISEN = Look(over=('b1', 'b2', 'b3'), past=True, flashes=striking((0.3, 0.84, 7), (0.4, 0.94, 6), ('b1', 'f5')), parts=3)
LEVEL = Look(full=1.15, over=('b1', 'b2', 'b3'), pale=('b4',), lit=('b5', 'b6', 'b7'), past=True)
STRUCK = replace(LEVEL, lit=(), flashes=striking((0.36, 0.86, 7), (0.44, 0.94, 6), ('b1',)), parts=4)
# the same as the light goes out of it again, the ends the last
EBBING = replace(LEVEL, lit=(), flashes=striking((0.5, 1, 7), (0.6, 1.1, 6), ('b1',)), parts=4)
THROWN = Look(thrown=('b1', 'b2', 'b3', 'b4', 'b5'), pale=('b4',))
# struck, the hair over her brow springs up out of her parting, broader than it lies, and the back of it lifts
BLOWN = Look(springs=('b6', 'b5', 'b4', 'b3', 'b2'), lifts=('f2', 'b7', 'b8', 'b9'), loose=('b1',), pale=('b4',), full=1.15)
FLUNG = Look(springs=('b4', 'b3', 'b2'), loose=('b1',), full=1.2)
CURTAINS = Look(short=('b2', 'b9', 'b5', 'f2'))
WANING = Look(waning=('b3',))
