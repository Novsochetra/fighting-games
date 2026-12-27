"""What one walks on in the dry baray: a crust of plates 1024 long out of three painted strips, dead reeds and
shells standing on it, and the course of sunken clods under it, which ends clod by clod as it was painted.
"""
import numpy as np

from pk_bed_fill import cleaned, piece_of
from pk_bed_quilt import Quilt
from pk_bed_sheet import blades, mud, painted, redness, straw
from pk_bed_torn import LINE_INK
from pk_sheet import clear, cut, light, regions, solid
from pk_sheet_runs import CELL, LIP, over
from pk_sheet_stones import is_dark

LONG = 1024
# the painter's strip, the front of the crust on his block, that crust whole and the front of his curled plates; the
# first row of each is the one walked on
STRIP, FRONT, WHOLE, CURLED = (108, 21, 248, 31), (8, 20, 97, 31), (9, 14, 96, 30), (22, 111, 98, 119)
# which of them lies where, so that no screen shows one alone
RICH = [(STRIP, 80), (WHOLE, 170), (FRONT, 70), (WHOLE, 120), (STRIP, 90), (CURLED, 50), (WHOLE, 150), (FRONT, 80), (STRIP, 70), (WHOLE, 144)]
# a ledge and a tread have no room for the crust whole
THIN = [(STRIP, 300), (FRONT, 100), (STRIP, 220), (CURLED, 90), (STRIP, 230), (FRONT, 84)]
CLODS, CLODS_FROM = (7, 28, 98, 44), 1
# a tuft's box, a cell wide at most, and how many rows the ground under it climbs from its left end to its right
TUFTS = [((117, 9, 133, 21), 0), ((108, 13, 119, 21), 0), ((166, 13, 179, 21), 0), ((201, 12, 217, 21), 0), ((228, 10, 244, 21), 0),
         ((134, 37, 150, 53), 2), ((202, 38, 218, 52), 0)]


def brownness(values):
    return redness(values.reshape(-1, 4)[:, :3]).reshape(values.shape[:2])


def long_run(sources, width, height, random, spans=(30, 60)):
    """Stretches of several strips, one after the other, each quilted out of pieces of its own."""
    quilt, laid, x = Quilt(width, height), [], 0
    is_near = lambda one, other: min((one - other) % width, (other - one) % width) < 330
    for name, source, length in sources:
        end = x + length
        while x < end:
            found = []
            for turn in range(24):
                piece, place = piece_of(source, spans, random)
                returns = any(name == other and abs(place - at) < 20 and is_near(x, there) for other, at, there in laid)
                found.append((quilt.cost(x, 0, piece) + 500 * returns, turn, place, piece))
            _, _, place, piece = min(found, key=lambda one: one[:2])
            quilt.lay(x, 0, piece)
            laid.append((name, place, x))
            x += int(piece.shape[1] * 0.72)

    return quilt.canvas


def unflecked(run, least=7):
    """The plates without the painter's flecks: only a line long enough to be a crack stays."""
    out, dark = run.copy(), light(run) < 140
    for left, top, right, bottom, count in regions(dark & solid(run)):
        if count < least and bottom < len(run) - 3:
            for x in range(left, right):
                lit = np.flatnonzero(light(run[:, x]) >= 140)
                for y in range(top, bottom) if len(lit) else ():
                    out[y, x] = run[lit[np.abs(lit - y).argmin()], x] if dark[y, x] else out[y, x]

    return out


def opened(feet, wide=3):
    """A front edge without its hairs: nothing hangs lower than its neighbours that is narrower than `wide`."""
    ringed = np.pad(feet, wide, mode='wrap')
    low = np.array([ringed[x:x + wide].min() for x in range(len(ringed) - wide + 1)])

    return np.array([low[x - wide + 1:x + 1].max() for x in range(wide, wide + len(feet))])


def feet_of(run):
    """The row of the line under the plates' front faces, column by column: what is lower is another mud."""
    face = ~is_dark(run) & (light(run) > 74) & (brownness(run) < 0.5)
    feet = []
    for x in range(run.shape[1]):
        low = np.flatnonzero(light(run[:, x]) > 150).max(initial=4)
        broken = np.flatnonzero(~face[low:, x])
        feet.append(low + (broken[0] if len(broken) else len(run) - low))

    return np.minimum(opened(np.array(feet)), len(run) - 1)


def crust(random, stretches=RICH):
    """The plates down to the line under their broken front faces, and nothing below. Their first row is whole, since
    it is walked on: a crack starts under it."""
    sheet = painted()
    tall = max(box[3] - box[1] for box, _ in stretches)
    run = unflecked(long_run([(box, cut(sheet, box), length) for box, length in stretches], LONG, tall, random))
    out = mud(run)
    for x, foot in enumerate(feet_of(run)):
        lit = np.flatnonzero(light(run[1:foot, x]) > 150) + 1
        if light(run[0, x]) < 150 and len(lit):
            out[0, x] = out[lit[0], x] * [0.86, 0.86, 0.86, 1]
        # the painter's plates are thick: under the lit top a front of two rows
        front = [y for y in (foot - 2, foot - 1) if light(run[y, x]) > 150]
        out[front, x, :3] *= 0.76
        out[foot:, x] = 0
        out[foot, x] = [*LINE_INK, 255]

    return out


def clods(random):
    """The course the crust lies on: every clod down to its own foot and the line under it, air below."""
    sheet = cleaned(painted())
    run = long_run([('clods', cut(sheet, CLODS), LONG)], LONG, CLODS[3] - CLODS[1], random, spans=(50, 86))
    tan = ~is_dark(run) & (brownness(run) < 0.5)
    tan[:9] = True
    out = mud(run)
    feet = opened(np.array([np.flatnonzero(tan[:, x]).max() + 1 for x in range(LONG)]))
    for x, foot in enumerate(feet):
        out[foot:, x] = 0
        if foot < len(out):
            out[foot, x] = [*LINE_INK, 255]

    return np.concatenate([out[2 - CLODS_FROM:], clear(CELL, LONG)])[:CELL]


def tuft(box, climb):
    """A tuft of dead reed lifted off the ground it was painted on, its foot brought level."""
    band = straw(blades(box))
    out = clear(*band.shape[:2])
    for x in range(band.shape[1]):
        ground = len(band) - round(climb * x / band.shape[1])
        out[len(band) - ground:, x] = band[:ground, x]

    return out


def on_top(run, piece, cell, inward=0):
    """A piece standing on the walk line, whole in one cell: at the end of a run the drawer lays another cell, which
    would cut through whatever reached into it."""
    rows, wide = min(len(piece), LIP), piece.shape[1]
    x = cell * CELL + min(inward, CELL - wide)
    at = np.s_[LIP - rows:LIP, x:x + wide]
    run[at] = over(run[at], piece[len(piece) - rows:])
