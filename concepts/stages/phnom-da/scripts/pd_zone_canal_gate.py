"""The old brick water gate the ferry passes in mid-canal, ruined and half drowned, flat from the side:
the springer of a lost arch, its bricks left like teeth, one whole arch between two piers under a stone
kerb, the stub of the next broken off over the water, and past the gap the tall pier with a fig out of its side.
Its bricks are the sluice's own, washed to a wet rose-grey, a step of rain haze over them, for it stands
beyond the lane: dark only in its arches and at the water. Light from the left; OFF columns lie left of the
kerb, row 0 is the world's row TOP."""
import numpy as np
from PIL import Image

from pd_art import BACKDROPS, graded
from pd_back_water_kit import picture_of
from pd_zone_canal_fig import gripped
from pd_zone_canal_gate_bricks import (COURSE, HEIGHT, HIGH, LINE, LOW, WIDTH, capped, inside, kerb, lit_faces,
                                      ringed_arch)
from pd_zone_canal_gate_foot import fallen_blocks, in_the_water, rooted
from pd_zone_canal_gate_growth import grown_over, root
from pd_zone_canal_gate_watch import LAMP, clay_lamp, watch_pole
from pd_zone_canal_gate_wear import hazed, lichen, weeps
from pd_zone_canal_glow import in_lamplight, west_lit

DARK = (46, 34, 38)
OFF = 22

# the bricks' outline: each stretch's columns, and the row it starts at
PIERS = [((OFF + 4, OFF + 100), LOW), ((OFF + 143, OFF + 171), HIGH)]
# broken courses going down past the second pier, in steps
STEPS = [((OFF + 100, OFF + 106), LOW + 4), ((OFF + 106, OFF + 113), LOW + 8), ((OFF + 113, OFF + 119), LOW + 16)]
# arches: middle column, half their width, the row they spring from, how high they rise
ARCH = (OFF + 52, 22, 98, 24)
STUB = (OFF + 128, 20, 100, 22)
LOST = (OFF - 18, 22, 98, 24)
# the lost arch's bricks still hang from the first pier, a course further out or in each time
TEETH = {LOW: 1, LOW + 4: -4, LOW + 8: -2, LOW + 12: -9, LOW + 16: -6, LOW + 20: -11, LOW + 24: -4, LOW + 28: 0}
# the ends of the courses at each pier's outer side, worn or standing proud
WORN = [0, 0, -1, 0, 1, 0, 0, -1, 1, 0]


def lost_springer(rows, columns):
    out = np.zeros((HEIGHT, WIDTH), bool)
    for top, reach in TEETH.items():
        course = (rows >= top) & (rows < top + COURSE)
        out |= course & (columns >= OFF + 4 + reach) & (columns < OFF + 8)

    return out & ~inside(LOST)


def solid():
    """Where there are bricks: the piers wider toward their feet, less the openings, less what fell."""
    rows, columns = np.mgrid[0:HEIGHT, 0:WIDTH]
    worn = np.array(WORN)[rows // COURSE % len(WORN)]
    out = np.zeros((HEIGHT, WIDTH), bool)
    for (left, right), top in [*PIERS, *STEPS]:
        batter = np.maximum(0, (rows - LINE + 22) // 8) * (top != LOW + 4)
        out |= (columns >= left - batter + worn) & (columns < right + batter - worn) & (rows >= top)

    # the second arch: a third of it still hangs from each pier, its bricks gone in the middle
    ring = inside(STUB, 9) & ~inside(STUB) & (rows < STUB[2])
    hangs = (columns < OFF + 125 - rows // COURSE % 3 * 2) | (columns > OFF + 138 + rows // COURSE % 2 * 2)
    out |= ring & hangs & (rows > LOW + 14)
    out |= lost_springer(rows, columns)
    out &= ~worn_jambs(inside(ARCH), ARCH)
    out &= ~(inside(STUB) & (columns > OFF + 108) & (columns < OFF + 148))
    # the steps' worn ends leave slits of sky between them and the pier
    out[:, 1:-1] |= out[:, :-2] & out[:, 2:]
    out[LINE:] = False

    return out


# how far each course at the arch's jambs has worn back or stands out into the opening
JAMBS = (0, 1, 1, 0, -1, 0, 1, 0, 0, -1)


def worn_jambs(opening, arch):
    """The opening, its two straight sides under the spring as uneven as the piers' other ends."""
    out = opening.copy()
    for row in range(arch[2] + 2, LINE):
        by = JAMBS[row // COURSE % len(JAMBS)]
        columns = np.flatnonzero(opening[row])
        out[row] = False
        out[row, columns[0] - by:columns[-1] + 1 + JAMBS[(row // COURSE + 4) % len(JAMBS)]] = True

    return out


def rosy(pixels):
    """The fill's grey bricks lie side by side in one course and draw a line across a whole pier: low down most of
    them take the rose of the rest."""
    for left, right, top, foot in ((OFF + 70, OFF + 104, LOW + 40, LINE - 14), (OFF + 143, OFF + 172, LOW + 38, LINE)):
        part = pixels[top:foot, left:right, :3].astype(int)
        grey = (np.abs(part[..., 0] - part[..., 2]) < 14) & (part.sum(-1) > 250)
        pixels[top:foot, left:right, :3][grey] = (part[grey] * (0.97, 0.82, 0.83)).astype(np.uint8)


def missing(chance, mask):
    """A brick gone here and there, its bed dark."""
    holes = np.zeros_like(mask)
    for _ in range(12):
        x, y = int(chance.integers(OFF + 6, WIDTH - 12)), int(chance.integers(LOW + 12, LINE - 8)) // COURSE * COURSE
        holes[y:y + 3, x:x + int(chance.integers(4, 8))] = True

    return holes & mask


def bricks(mask):
    fill = np.array(graded(Image.open(BACKDROPS / 'fill-pd-sluice.png').convert('RGBA'), (1.08, 1.08, 1.17), 0.64, 7))
    pixels = np.zeros((HEIGHT, WIDTH, 4), np.uint8)
    # a stretch of the wall with few pale bricks, laid so that a course starts under each kerb
    pixels[:] = np.roll(np.tile(fill, (2, 1, 1)), (2, OFF - 196), (0, 1))[:HEIGHT, :WIDTH]
    pixels[~mask] = 0

    return pixels


def gate():
    chance = np.random.default_rng(52)
    mask = solid()
    pixels = bricks(mask)
    rosy(pixels)
    for arch in (ARCH, STUB, LOST):
        ringed_arch(pixels, mask, arch)
    lit_faces(pixels, mask)
    pixels[missing(chance, mask), :3] = DARK
    spans = [((OFF + 2, OFF + 102), LOW), ((OFF + 141, OFF + 173), HIGH)]
    lichen(pixels, mask, chance)
    weeps(pixels, mask, spans, chance)
    hazed(pixels, mask)
    for span, top in spans:
        kerb(pixels, span, top, chance)
    capped(pixels, (OFF + 2, LOW))
    gripped(pixels[:, OFF:], HIGH, root)
    grown_over(pixels[:, OFF:], mask[:, OFF:], (LOW, HIGH), chance)
    fallen_blocks(pixels, OFF, chance)
    in_the_water(pixels)
    rooted(pixels, OFF, chance)
    watch_pole(pixels[:, OFF:])
    west_lit(pixels, 0.5, (0, LOW, OFF + 30, LINE - 3))
    west_lit(pixels, 0.3, (OFF + 60, LOW, OFF + 100, LINE - 3))
    west_lit(pixels, 0.24, (OFF + 120, HIGH, WIDTH, LINE - 3))
    in_lamplight(pixels, (OFF + LAMP[0], LAMP[1]), 22, 0.4, LOW + 20)
    clay_lamp(pixels[:, OFF:])

    return picture_of(pixels)
