"""The landing's causeway: boards the farmers laid on bamboo piles where the water took the first bund
away, so the flood is seen going through under the path. The walk line, dead level, is row `LINE`; the far
piles stand over it, a slack rope from one to the next."""
import numpy as np

from pd_dress_water_bamboo import BAMBOO
from pd_kit_fields import CLAY
from pd_kit_matter import noise, ramp
from pd_zone_fields_piers import stepped
from pd_zone_fields_tools import INK, blank, picture

PLANK = ramp('#3a322a', '#5c5044', '#7d6f5c', '#9d8d74', '#bba98a', '#d2c3a2')
# still water behind the path, in the paddies' own pewter
STILL = ramp('#5c6656', '#7d8874', '#a0aa98', '#bcc4b2', '#d8dcc8')
LINE, WIDE, DEEP = 22, 86, 15
# the gap between the bund's two ends, and the boards: from, to, rows under the walk line, tone
GAP = (8, 78)
BOARDS = ((2, 37, 0, 0.3), (33, 60, 1, -0.5), (56, 84, 0, 0.6))
# the far piles: column, rows over the walk line; and the near ones: column, rows its head stands over the
# boards, how far it leans
FAR = ((13, 15), (31, 11), (52, 17), (71, 12))
NEAR = ((20, 0, 0), (38, 2, 1), (59, 0, -1), (73, 1, 0))
CANE = [BAMBOO[letter] for letter in 'hmsd']
HEMP = ((176, 148, 104), (120, 96, 66))


def tone_of(ramp, tone):
    return (*ramp[int(np.clip(round(tone), 0, len(ramp) - 1))].round().astype(int), 255)


def seen_through(out, beat):
    """Under the boards: their shade first, then the paddy's still water with the day on it, between two
    ragged ends of clay."""
    left, right = GAP
    ends = [stepped(DEEP, 71 + side, 0, 4, (2, 5)) for side in (0, 1)]
    shine = noise((96, 32), (8, 1.4), 73)
    for down in range(1, DEEP):
        first, last = left + ends[0][down], right - ends[1][down]
        for x in range(first - 1, last + 1):
            if x in (first - 1, last):
                out[LINE + down, x] = tone_of(CLAY, 0)
                continue
            tone = shine[down, (x + beat) % 96] * 1.5 + 2.2 - (down < 4) * 1.5 - (down < 5) * 0.7
            out[LINE + down, x] = tone_of(STILL, tone)
            if down < 4:
                out[LINE + down, x, :3] = (out[LINE + down, x, :3] * (0.5, 0.55, 0.68)[down - 1]).astype(np.uint8)

    return out


def pile(out, column, rows, lean=0, wide=3):
    """One cane driven into the bed, from its cut head down, a joint every so often."""
    first, last = rows
    for row in range(first, last):
        x = column + round(lean * (row - first) / max(1, last - first))
        for i in range(wide):
            joint = (row - first) % 9 == 6
            shade = min(3, i + 1 + joint) if wide > 2 else 1 + i + joint
            out[row, x + i] = (*CANE[min(3, shade)], 255)
        out[row, x + wide] = (*INK, 255)
    out[first, column:column + wide] = (*CANE[0], 255)

    return out


def railed(out, sway):
    """The far piles and the rope between them, hanging deeper where they stand wider apart."""
    for column, high in FAR:
        pile(out, column, (LINE - high, LINE + 9), wide=2)
    for (start_x, high), (end_x, other) in zip(FAR, FAR[1:]):
        start, end = LINE - high + 3, LINE - other + 3
        for x in range(start_x, end_x + 1):
            share = (x - start_x) / (end_x - start_x)
            hang = 4 * share * (1 - share) * ((end_x - start_x) * 0.24 + sway)
            out[round(start + (end - start) * share + hang), x] = (*HEMP[x % 3 == 0], 255)
        out[start:start + 2, start_x:start_x + 2] = (*HEMP[0], 255)

    return out


def boarded(out):
    """The boards along their edge, no two level, and the ends of the bearers they lie on."""
    for index, (start, end, under, pale) in enumerate(BOARDS):
        grain = noise((96, 16), (9, 1.4), 81 + index)
        for x in range(start, end):
            for i, tone in enumerate((4.3, 3.0, 2.1, 0.3)):
                worn = tone + pale + grain[i, x] * 0.8 - (x > end - 3) * 1.1
                out[LINE + under + i, x] = tone_of(PLANK, worn)
    for column, over, lean in NEAR:
        for x in range(column - 2, column + 6):
            out[LINE + 4:LINE + 6, x] = [tone_of(PLANK, 2.4 if row == 0 else 0.8) for row in range(2)]
        pile(out, column, (LINE + 1 - over, LINE + DEEP), lean)

    return out


def causeway(beat):
    return picture(boarded(seen_through(blank(WIDE, LINE + DEEP), beat)))


def rail(sway):
    return picture(railed(blank(WIDE, LINE + DEEP), sway))


def rings(beat):
    """On the flood: each near pile's own reflection, broken, and a ring going out from its foot."""
    out = blank(WIDE, 12)
    for index, (column, _, lean) in enumerate(NEAR):
        middle = column + lean + 1
        for row in range(1, 11):
            if (row * 3 + beat + index) % 5 < 3 - (row > 7):
                shift = (0, 1, 0, -1)[(row + beat) % 4]
                out[row, middle + shift - 1:middle + shift + 1] = (*CANE[2 + row % 2], 200 - row * 13)
        for side in (-1, 1):
            for step in range(2 + beat):
                at = middle + side * (3 + beat * 2 + step)
                if 0 <= at < WIDE:
                    out[int(beat > 1), at] = (214, 214, 198, 220 - beat * 40)

    return picture(out)


def causeway_pieces():
    return {
        **{f'fields-causeway-{beat}': causeway(beat) for beat in range(4)},
        **{f'fields-rail-{sway}': rail(sway) for sway in range(3)},
        **{f'fields-piles-{beat}': rings(beat) for beat in range(4)},
    }
