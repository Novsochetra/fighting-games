"""The locks her hair is made of, each with its own width, tone and strands, and what lies close to her skull."""
from bm_ap_lock import Lock

SPLIT = (-0.25, 0.12, 0.7, -1)
GLEAM = (0.3, 0.08, 0.6, 1)
PALE = ((0.12, 0, 0.72, 6),)
# in the hair thrown past her face it begins clear of that, and a line of light runs along the locks under it
PAST = ((0.12, 0.2, 0.82, 6),)
ALONG = ((0.75, 0.24, 0.9, 5),)
# the same strand as the blow is spent
WANING = ((0.12, 0, 0.66, 4),)
# a lock with nothing beside it: shade under it, a lighter strand in it and one line of light along its upper edge
EDGED = Lock(6, 2, ((0.05, 0.1, 0.8, 1),), ((0.8, 0.12, 1, 5),))
LOCKS = {
    'b1': Lock(1.6, 1),
    'b2': Lock(4, 2),
    'b3': Lock(6, 2, (SPLIT, GLEAM)),
    'b4': Lock(5, 2, (SPLIT,)),
    'b5': Lock(5, 2, (SPLIT,)),
    'b6': Lock(6, 2, (SPLIT, GLEAM)),
    'b7': Lock(6, 1, (GLEAM,)),
    'b8': Lock(5, 1, (GLEAM,)),
    'b9': Lock(3, 1),
    'f1': Lock(5, 2, (GLEAM,)),
    'f2': Lock(4, 2),
    'f3': Lock(5.6, 2, (), PALE),
    'f4': Lock(7.5, 2, ((-0.42, 0.05, 0.8, -1), (0.36, 0.1, 0.7, 1))),
    'f5': Lock(4.6, 2, (SPLIT,)),
}

# the hair at her nape, close behind her cheek and jaw whichever way the rest of it flies; the middle is hers
NAPE = ([(12, -18), (13, -4), (12, 9), (8, 20)], [(9, -6), (10, 8), (7, 20), (2, 29)], [(4, 2), (4, 14), (1, 24), (-5, 32)],
        [(-3, 2), (-4, 14), (-7, 24), (-13, 30)], [(-12, 0), (-13, 12), (-16, 21), (-21, 26)])
# and the hair that lies on the back of her skull, drawn together at her nape: with the rest of it afloat it is all
# that closes her head behind her temple
SKULL = ([(-13, -24), (-17, -9), (-16, 6), (-9, 19)], [(-18, -27), (-24, -13), (-23, 3), (-14, 18)],
         [(-22, -28), (-30, -15), (-30, 0), (-20, 16)])
UNDER = {'calm': ((NAPE, 6),), 'lifted': ((NAPE, 6), (SKULL, 9))}
