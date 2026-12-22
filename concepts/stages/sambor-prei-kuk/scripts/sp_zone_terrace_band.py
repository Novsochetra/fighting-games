"""The carved band under the Lion Terrace's flags (sp_zone_terrace_face.py): runs of lotus petals,
of lozenges and of a plain roll, each carved in relief and lit from the upper left, broken off here and
there to the wall behind it.
"""
from sp_zone_terrace_stone import STONE

ROWS = 7
# each motif: its period, and a mask per row of the five carved rows (1 raised, 0 sunk)
PETALS = (6, ['001000', '011100', '111110', '111110', '111110'])
LOZENGES = (8, ['00010000', '00111001', '01101111', '00111001', '00010000'])
ROLL = (24, ['1' * 23 + '0'] * 5)
MOTIFS = {'petals': PETALS, 'lozenges': LOZENGES, 'roll': ROLL}
# the roll's half-round, row by row
ROLL_TONES = [1, 1, 2, 3, 5]


def raised_tone(mask, row, column, motif):
    """lit where the carving faces the sun, dark where it turns away"""
    period = len(mask[0])
    above = row == 0 or mask[row - 1][column] == '0'
    left = mask[row][(column - 1) % period] == '0'
    right = mask[row][(column + 1) % period] == '0'
    below = row == len(mask) - 1 or mask[row + 1][column] == '0'
    if motif == 'roll':
        return STONE[ROLL_TONES[row] + (2 if right else 0)]

    if above or left:
        return STONE[1]

    if right or below:
        return STONE[5]

    if motif == 'petals' and column == 2:
        return STONE[4]

    return STONE[2]


def carve(paint, x, top, length, motif, wear):
    """a run of one motif from `x`, its fillet over it and its undercut under it"""
    period, mask = MOTIFS[motif]
    for column in range(length):
        at = x + column
        paint.put(at, top, STONE[1] if column % 31 else STONE[3])
        for row, line in enumerate(mask):
            raised = line[column % period] == '1'
            tone = raised_tone(mask, row, column % period, motif) if raised else STONE[6 + (row == 0)]
            paint.put(at, top + 1 + row, tone)

        paint.put(at, top + ROWS - 1, STONE[4] if column % 17 else STONE[6])

    for column, rows in wear:
        for row in range(rows):
            paint.put(x + column, top + 1 + row, STONE[6] if row < rows - 1 else STONE[4])


def broken(paint, x, top, length, rng):
    """where the band has fallen: the rough core behind it in its own shade, a lit sill under it"""
    for column in range(length):
        bite = int(rng.integers(0, 2)) if column in (0, length - 1) else 0
        for row in range(bite, ROWS):
            tone = STONE[8] if row == bite else STONE[7] if row < ROWS - 2 else STONE[5]
            paint.put(x + column, top + row, tone)

        if rng.random() < 0.3:
            paint.put(x + column, top + ROWS - 2, STONE[4])


def band(paint, spans, top_of, rng):
    """`spans` of (from, to, motif or None for broken); `top_of(x)` the band's top row there"""
    for start, end, motif in spans:
        runs = split_by_top(start, end, top_of)
        for run_start, run_end in runs:
            top = top_of(run_start)
            length = run_end - run_start
            if motif is None:
                broken(paint, run_start, top, length, rng)
                continue

            wear = [(int(rng.integers(0, length)), int(rng.integers(1, 4))) for _ in range(length // 12)]
            carve(paint, run_start, top, length, motif, wear)


def split_by_top(start, end, top_of):
    runs, run_start = [], start
    for x in range(start + 1, end):
        if top_of(x) != top_of(run_start):
            runs.append((run_start, x))
            run_start = x

    return [*runs, (run_start, end)]
