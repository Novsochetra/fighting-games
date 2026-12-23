"""One frame of her: the hair behind, the face, the cap over the roots, the hair before."""
from dataclasses import dataclass, replace

import numpy as np
from scipy.ndimage import distance_transform_edt

from bm_ap_edges import joined, outlined, swept
from bm_ap_head import head
from bm_ap_heads import spec_of
from bm_ap_inks import CLEAR, FACE_INKS, GOLD_INKS, HAIR_INKS, LINE, WARM_INKS
from bm_ap_light import WARMED
from bm_ap_lock import PARTS, Lock
from bm_ap_locks import ALONG, EDGED, GLEAM, LOCKS, PALE, PAST, SPLIT, UNDER, WANING
from bm_ap_mass import beside, draw
from bm_ap_rim import rimmed
from bm_ap_shadow import shaded

# the locks that hang together as one broad one until they part
BEHIND = (('b1',), ('b9',), ('b8', 'b7'), ('b6', 'b5'), ('b4', 'b3', 'b2'))
BEFORE = (('f2', 'f1'), ('f5', 'f4'), ('f3',))
# thrown up, the hair over her brow is one sheaf, and what flies behind it a few loose tufts
SHEAF = (('b1',), ('b2',), ('b6', 'b5', 'b4', 'b3'))
# flying back from her crown, these carry on the light that lies on it
LIT = (BEHIND[4], BEHIND[3], BEFORE[0])
SHINES = 0.2
# how much later than her crown each broad lock takes the green-grey she goes home in
LATER = {'f3': 0, 'f2': 0.12, 'f4': 0.3, 'b3': 0.2, 'b2': 0.2, 'b9': 0.36, 'b8': 0.5, 'b6': 0.42, 'b1': 0.42}


@dataclass(frozen=True)
class Look:
    """`thrown` are the locks that spring up from behind her crown and `over` the ones that rise from the
    parting on top of it, `springs` the ones that rise from all along it and `lifts` the ones off the back of her
    head, each as one broad lock, `loose` the ones that leave her crown one by one, `parted` the ones that
    part from her nape one by one, `thin` the ones that leave her scalp as a hair's breadth, `pale` the ones as light
    as her front lock and `waning` the ones not quite so, `lit` the ones with a line of light along their upper edge,
    `short` the ones that end beside a longer one, `flashes` the ones that strike, each with where along it the light
    of the blow begins, where it is whole and its palest step, `parts` how wide the way between two locks may be
    before they part, `warm` how far down her hair the green-grey she goes home in has come, 0 to 1, `kindles` how far from her scalp the light on her crown first lies on them, `full` how much broader than at rest a lock is and `past` that her hair is thrown forward past her face,
    which lays its shade on it."""

    thrown: tuple = ()
    over: tuple = ()
    springs: tuple = ()
    lifts: tuple = ()
    loose: tuple = ()
    parted: tuple = ()
    thin: tuple = ()
    pale: tuple = ()
    waning: tuple = ()
    lit: tuple = ()
    short: tuple = ()
    flashes: tuple = ()
    parts: float = PARTS
    warm: float = 0
    kindles: float = 0
    full: float = 1
    past: bool = False


def lay(grid, picture, at):
    left, top = at
    high, wide = picture.shape
    part = grid[top : top + high, left : left + wide]
    part[:] = np.where(picture != CLEAR, picture, part)


def crowned(grid, picture, at):
    """Her head over the locks thrown up behind it, the round of her skull closed with her line."""
    whole = np.full(grid.shape, CLEAR)
    lay(whole, picture, at)
    lay(grid, picture, at)
    grid[beside(whole != CLEAR, (-1, 0), (0, -1), (0, 1)) & (grid != CLEAR)] = LINE


def lock_of(name, look):
    lock = EDGED if name in look.parted else LOCKS['f1' if name in look.lifts else name]
    streaks = {**dict.fromkeys(look.pale, PAST if look.past else PALE), **dict.fromkeys(look.waning, WANING),
               **dict.fromkeys(look.lit, ALONG)}

    return replace(lock, wide=lock.wide * look.full, streak=streaks.get(name, lock.streak), short=name in look.short,
                   flashes=dict(look.flashes).get(name, ()), parts=look.parts,
                   lifted=name in (*look.thrown, *look.over, *look.springs, *look.lifts, *look.loose, *look.thin))


def warmth(names, look):
    later = min((LATER[name] for name in names if name in LATER), default=0.3)

    return float(np.clip(look.warm * 1.7 - later, 0, 1)) if look.warm else 0


def hang(grid, broad_locks, hair, at, look, shines):
    for names in broad_locks:
        if names:
            draw(grid, [hair[name].points() + at for name in names], [lock_of(name, look) for name in names],
                 (look.kindles, SHINES) if shines and names in LIT else 0, warmth(names, look))


def lines_warmed(grid):
    """Her line and the dark between two locks go with the hair beside them."""
    hair = np.isin(grid, (*HAIR_INKS[2:], *WARM_INKS[1:], *GOLD_INKS))
    dark = np.isin(grid, HAIR_INKS[:2])
    down, along = distance_transform_edt(~hair, return_distances=False, return_indices=True)
    follows = dark & np.isin(grid[down, along], (*WARM_INKS, *GOLD_INKS))

    return np.where(follows, WARMED[grid], grid)


def dressed(size, middle, hair, picture, look=Look(), shines=False, under=UNDER['calm']):
    """The hair of a frame before and behind a head: its `picture`, and where in it the middle of her face is;
    `under` is what lies close to her skull whichever way the rest flies."""
    grid = np.full(size[::-1], CLEAR)
    face, (ahead, up) = picture
    at = np.array(middle)
    for curves, wide in under:
        draw(grid, [np.array(points) + at for points in curves],
             [Lock(wide, 1, (SPLIT, GLEAM))] * len(curves), 0, warmth(('b8',), look))

    alone = (*look.thrown, *look.over, *look.springs, *look.lifts, *look.loose, *look.parted)
    hang(grid, [look.lifts], hair, at, look, False)
    hang(grid, [tuple(name for name in names if name not in alone) for names in BEHIND], hair, at, look, shines)
    hang(grid, [(name,) for name in look.parted], hair, at, look, False)
    corner = at[0] - ahead, at[1] - up
    hang(grid, [tuple(name for name in names if name in look.thrown) for names in SHEAF], hair, at, look, False)
    if look.past:
        grid = shaded(grid, face, corner, at)

    (crowned if look.thrown else lay)(grid, face, corner)
    hang(grid, [tuple(name for name in names if name not in alone) for names in BEFORE], hair, at, look, shines)
    # the cap once more, over their roots
    lay(grid, face, corner)
    hang(grid, [(name,) for name in look.loose], hair, at, look, False)
    hang(grid, [*[tuple(name for name in names if name in look.over) for names in BEHIND], look.springs], hair, at, look, False)
    grid = rimmed(swept(outlined(joined(grid, middle))))

    return lines_warmed(grid) if look.warm else grid


def figure(size, middle, hair, turn, face='calm', look=Look(), sways=None, tilt=0):
    """`turn` is a head's name, `face` what it shows, `middle` where the middle of her face goes on the frame and
    `sways` which rows of her fringe have swung aside; her head is tipped to its side by `tilt` degrees."""
    picture, at = head(turn, face, sways, tilt)
    if look.warm:
        picture = np.where(np.isin(picture, FACE_INKS), picture, WARMED[picture])

    spec = spec_of(turn)

    return dressed(size, middle, hair, (picture, at), look, bool(spec.get('fades')), UNDER.get(turn, ()))
