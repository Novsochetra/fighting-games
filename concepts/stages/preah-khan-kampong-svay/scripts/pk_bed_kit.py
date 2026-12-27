"""The Dry Baray's ground, `pk-bed`, out of ChatGPT's `pk-ground-bed`: a crust of pale curled plates on sunken
clods, old floods of mud under it, a line of shells, dead reeds.

    python3 pk_bed_kit.py
"""
import numpy as np

from pk_bed_edges import banks, clodded, ended, low_corner, underfoot
from pk_bed_fringe import rooted, teeth
from pk_bed_fill import SHELLS, WIDTH, thing
from pk_bed_ground import ground
from pk_bed_sheet import painted, shelly
from pk_bed_torn import LINE_INK
from pk_bed_tops import LONG, THIN, TUFTS, clods, crust, on_top, tuft
from pk_sheet import clear, light, onto, palette_of, solid
from pk_sheet_crest import edged, edged_ends
from pk_sheet_runs import CELL, LIP, before, over, shadowed
from pk_sheet_save import save_kit

# the colours are the bed's own already
GRADE = {'saturation': 1, 'brightness': 1, 'dusk': 0}
# what stands on the crust, a cell each: (which tuft, cell, in the mirror), then (which shell, cell, columns in)
STANDING = [(1, 1, False), (0, 2, False), (2, 7, False), (5, 12, False), (4, 13, False), (3, 16, True), (6, 23, False), (4, 25, True),
            (1, 29, True), (5, 30, True), (6, 31, False), (2, 37, False), (0, 40, True), (1, 41, True), (6, 46, True), (4, 47, False),
            (2, 51, True), (5, 56, False), (3, 57, False), (0, 62, False)]
STRAY = [(2, 5, 3), (3, 10, 4), (1, 20, 6), (0, 27, 2), (2, 28, 1), (1, 35, 5), (0, 43, 4), (2, 44, 2), (1, 53, 3), (3, 60, 1)]


def laid_on(plate):
    """The crust as a run of two cells: air over the walk line, the plates under it."""
    return np.concatenate([clear(LIP, LONG), plate, clear(CELL - len(plate), LONG)])


def plate_ends(run, which=0):
    """A cell of the run for each hand to end on: one with a crack or two and a whole plate at the air, its outer
    edge rounded off, with the line of the drawing down it."""
    dark = light(run[LIP + 1:LIP + 6]) < 140
    is_whole = lambda x: not dark[:, x:x + 5].any()
    fit = sorted(filter(is_whole, range(CELL, LONG - 2 * CELL)), key=lambda x: abs(dark[:, x:x + CELL].sum() - 9))
    chosen = []
    for x in fit:
        chosen += [x] if all(abs(x - other) > 60 for other in chosen) else []
    # the right one is another stretch turned round, or a ledge of two cells would be its own mirror
    return {'l': rounded_off(run[:, chosen[which]:][:, :CELL]), 'r': rounded_off(run[:, chosen[which + 3]:][:, :CELL])[:, ::-1]}


def rounded_off(plate):
    out = plate.copy()
    for x, up in enumerate((3, 1, 1)):
        foot = np.flatnonzero(solid(out[:, x])).max() - up
        out[foot:, x] = 0
        out[foot, x] = [*LINE_INK, 255]
    out[LIP + 1:np.flatnonzero(solid(out[:, 0])).max(), 0] = [*LINE_INK, 255]

    return out


def in_palette(parts, hung, muds=31, straws=5):
    """One palette for the kit, a few of its colours kept for the straw and the shells, which are too small to win any
    by themselves."""
    dry = np.concatenate([tuft(*one).reshape(-1, 1, 4) for one in TUFTS])
    palette = np.concatenate([palette_of([parts['fill'], parts['top'], parts['sides']['r'], hung], muds), palette_of([dry], straws)])
    fold = lambda part: {key: fold(one) for key, one in part.items()} if isinstance(part, dict) else (
        [fold(one) for one in part] if isinstance(part, list) else onto(part, palette))

    return fold(parts), fold(hung)


def dressed(run):
    """Dead reeds in tufts and a shell here and there on the walk line, never two alike on one screen."""
    for which, cell, is_turned in STANDING:
        art = tuft(*TUFTS[which])
        on_top(run, art[:, ::-1] if is_turned else art, cell)
    for which, cell, inward in STRAY:
        on_top(run, thing(shelly(painted(calm=False)), SHELLS[which])[:-2], cell, inward)


def main():
    random = np.random.default_rng(4)
    fill = ground(random).canvas
    mat, thin, course = laid_on(crust(random)), laid_on(crust(random, THIN)), clods(random)
    top = over(shadowed(np.concatenate([clear(LIP, LONG), course]), mat), mat)
    top = edged(top, 9, apart=(5, 22), wide=(3, 10))
    dressed(top)
    texture = clodded(WIDTH, 48, random)
    foot = np.concatenate([underfoot(texture[16:32], random), underfoot(clodded(WIDTH, 32, random)[8:24], random)], axis=1)
    ledge = over(shadowed(np.concatenate([clear(LIP, LONG), foot]), thin), thin)
    tread = thin[LIP:LIP + 8].copy()
    tread[7, solid(tread)[7]] = [*LINE_INK, 255]
    sides = banks(random)
    ends, low_ends, lower_ends = (plate_ends(thin, which) for which in range(3))
    # a right side is laid one cell on from a left one
    stones = {'l': sides['l'][:CELL], 'r': sides['r'][CELL:2 * CELL]}
    feet = {hand: low_corner(texture[at:], hand) for hand, at in (('l', 14), ('r', 30))}
    low_feet = {hand: low_corner(texture[at:], hand, tall=8) for hand, at in (('l', 3), ('r', 24))}
    worn = edged_ends({
        'ends': {hand: ended(stones[hand], ends[hand]) for hand in 'lr'},
        'risers': {hand: [ended(stones[hand], other[hand]) for other in (low_ends, lower_ends)] for hand in 'lr'},
    })
    half = lambda one, other: np.concatenate([one[:, :8], other[:, 8:]], axis=1)
    parts = {
        'fill': np.roll(fill, -8, axis=0), 'mat': mat, 'top': top, 'ledge': ledge, 'foot': foot, 'tread': tread, 'sides': sides,
        **worn,
        'feet': feet,
        'tread_ends': {hand: ended(low_feet[hand], ends[hand])[CELL:CELL + 8] for hand in 'lr'},
        'lone': ended(half(feet['l'], feet['r']), half(worn['ends']['l'], worn['ends']['r'])),
    }
    # a throw of its own, so the teeth stay as deep whatever is changed above
    thrown = np.random.default_rng(105)
    hung = rooted(teeth(texture[:36], thrown), thrown)
    parts, hung = in_palette(parts, before(hung, np.roll(hung, -210, axis=1)))
    save_kit('pk-bed', parts, hung, GRADE)


if __name__ == '__main__':
    main()
