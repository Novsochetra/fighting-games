"""The rope bridge from the village to the hill, 256 long, drawn as one: its hand rope hangs in one
curve from post to post, its planks (`pd-bridge-rope`, their ends only) lie level on two ropes. It is
cut in four places of 64, as it falls: each place whole, slack, coming apart (3 frames), and what is
left hanging from the bank beside it (3, swinging)."""
import numpy as np

from pd_crossings_tools import (
    ROPE, blank, cut, dot, few, hang_rope, lay, lay_rope, own, sag_row, side_by_side, slanted,
)

LONG = 256
PLACE = 64
PLACES = 4
# one frame: a pixel of margin on both sides, the walk line on row 30
FRAME = (66, 84)
DECK = 30
HAND = 26
SAG = 12
DROPPERS = range(16, LONG, 32)
TIMBER = [(22, 20, 30), (54, 48, 46), (84, 74, 62), (118, 104, 82), (160, 142, 110), (204, 184, 144)]
MOSS = [(104, 112, 58), (78, 88, 48), (54, 62, 38)]
# (column, length, moss or rope) of what hangs under the planks
LOOSE = (
    (9, 9, 0), (37, 5, 1), (61, 13, 1), (88, 6, 0), (103, 8, 1), (141, 11, 0), (166, 6, 1),
    (187, 14, 1), (209, 7, 0), (238, 10, 1),
)


def deck():
    """256 columns of plank ends and where each starts and ends: every plank of its own age, its
    grain the painting's, a few a row lower than the rest."""
    row = cut(own('bridge-rope'), 4, 75, 4 + LONG, 80)
    grey = row[..., :3].astype(float) @ np.array([0.3, 0.59, 0.11])
    seams = [x for x in range(1, LONG) if grey[1, x] < 32 <= grey[1, x - 1]]
    boards = list(zip([0, *seams], [*seams, LONG]))
    out = blank(LONG, 7)
    for i, (start, end) in enumerate(boards):
        part = grey[:, start:end]
        base = np.array([5, 3, 2, 2, 0])[:, None] - (i * 5 % 7 in (1, 4))
        grain = (part > np.median(part[1:4]) + 5).astype(int) - (part < np.median(part[1:4]) - 5)
        tone = np.clip(base + grain * np.array([0, 1, 1, 1, 0])[:, None], 0, 5)
        tone[:, 0] = 0
        board = np.dstack([np.array(TIMBER)[tone], np.full(tone.shape, 255)]).astype(np.uint8)
        lay(out, board, start, 1 if i % 9 == 4 else 0)

    return out, boards


def hand_rope():
    """The row of the hand rope over each column."""
    return np.array([DECK - HAND + sag_row(x, (0, 0), (LONG, 0), SAG) for x in range(LONG)])


def knot(canvas, x, y):
    for step, tone in ((-1, 3), (0, 4), (1, 3), (2, 1)):
        dot(canvas, x + step, y - 1, ROPE[tone])
        dot(canvas, x + step, y + 1, ROPE[max(0, tone - 1)])


def dropper(canvas, x, top, foot):
    hang_rope(canvas, x, top + 2, foot)
    knot(canvas, x, top)
    knot(canvas, x, foot - 2)


def strand(canvas, x, y, length, tones, lean):
    for step in range(length):
        dot(canvas, x + step * lean // 5, y + step, tones[min(len(tones) - 1, step * 3 // length)])


def whole():
    canvas = blank(LONG, FRAME[1])
    rows = [DECK + 5 + (1 if 3 < x % 17 < 13 else 0) for x in range(LONG)]
    lay_rope(canvas, rows, 0, 1)
    for x in range(6, LONG, 17):
        for step in range(3):
            dot(canvas, x + step % 2, DECK + 4 + step, ROPE[3 - step])

    for x, length, moss in LOOSE:
        strand(canvas, x, DECK + 7, length, MOSS if moss else ROPE[3:0:-1], 1 if x % 2 else -1)

    lay(canvas, deck()[0], 0, DECK)
    rope = hand_rope().round().astype(int)
    lay_rope(canvas, rope, 0, 2)
    for x in DROPPERS:
        dropper(canvas, x, rope[x], DECK + 3)

    return canvas


def framed(part):
    canvas = blank(*FRAME)

    return lay(canvas, part, 1, 0)


def whole_place(place):
    return framed(whole()[:, place * PLACE : (place + 1) * PLACE])


def own_boards(place):
    """The planks of one place, each with its first column in the place."""
    row, boards = deck()
    left = place * PLACE
    found = []
    for start, end in boards:
        start, end = max(start, left), min(end, left + PLACE)
        if end - start > 1:
            found.append((start - left, row[:, start:end]))

    return found


def slack_place(place):
    """Its lashings going: planks out of line, and the hand rope parted where the last place was."""
    canvas = blank(*FRAME)
    lay_rope(canvas, [DECK + 7 + (x // 9) % 2 for x in range(PLACE)], 1, 1)
    for i, (x, board) in enumerate(own_boards(place)):
        lay(canvas, slanted(board, (1, -1, 2, 0, -2, 1)[i % 6]), x + 1, DECK + (0, 1, 0, 2, 0)[i % 5])

    rope = hand_rope().round().astype(int)[place * PLACE : (place + 1) * PLACE] + 1
    if place == 0:
        lay_rope(canvas, rope, 1, 2)
    else:
        lay_rope(canvas, rope[16:], 17, 2)
        lay_rope(canvas, [rope[16] + 2 + (16 - x) for x in range(9, 16)], 10, 2)
        strand(canvas, 10, rope[16] + 10, 9, ROPE[3:0:-1], -1)

    for x in (17, 49):
        dropper(canvas, x, rope[x - 1], DECK + 3)

    return canvas


def apart(place, step):
    """Falling: every plank goes its own way, the ropes trail after them, a length still knotted."""
    canvas = blank(*FRAME)
    boards_here = own_boards(place)
    for i, (x, board) in enumerate(boards_here):
        off = (i - len(boards_here) / 2) * 0.35 * step
        drop = ((i * 5) % 7 - 2) * step
        turn = ((i * 3) % 7 - 3) * step
        lay(canvas, slanted(board[:5], turn), int(x + 1 + off), DECK + drop - max(0, turn) // 2)

    wave = [DECK - 14 - step * 3 + 4 * np.sin(x / 9 + step * 1.3 + place) - x * 0.1 for x in range(46)]
    lay_rope(canvas, wave, 8 + place * 2 % 5, 2)
    for x, long in ((18, 12), (40, 9)):
        strand(canvas, x, int(wave[x - 8]) + 2, long - step, ROPE[3:0:-1], (-1) ** x)

    return canvas


def stub(place, swing):
    """What is left at a bank: the hand rope hanging from its post, and the deck's rope with one
    plank still in it. Nothing at the places that lie between the others."""
    canvas = blank(*FRAME)
    if place not in (0, PLACES - 1):
        return canvas

    hand = DECK - HAND
    for step in range(38):
        lean = round(1 + swing * (step / 38) ** 1.4 * 3)
        dot(canvas, lean, hand + step, ROPE[4 if step % 4 < 2 else 2])
        dot(canvas, lean + 1, hand + step, ROPE[1])

    for step in range(26):
        lean = round(3 + swing * (step / 26) ** 1.2 * 5)
        dot(canvas, lean, DECK + 5 + step, ROPE[3 if step % 3 else 1])
        dot(canvas, lean + 1, DECK + 5 + step, ROPE[0])

    foot = round(3 + swing * 5)
    lay(canvas, slanted(own_boards(0)[1][1][:5], 3 + swing), foot - 2, DECK + 29)
    knot(canvas, foot + 1, DECK + 30)
    strand(canvas, foot + 3, DECK + 35, 8, ROPE[3:0:-1], swing)

    return canvas if place == 0 else canvas[:, ::-1]


def bridge_sheet():
    frames = []
    for place in range(PLACES):
        frames += [whole_place(place), slack_place(place)]
        frames += [apart(place, step) for step in (1, 2, 3)]
        frames += [stub(place, swing) for swing in (0, 1, -1)]

    return few(side_by_side(*frames), 32)
