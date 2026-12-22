"""The plank cover over the old shaft in the quarry's yard, seen from the side: new boards, pale so the trap is
seen a beat before it gives, of unequal length laid end to end over it, two of them warped and one split, lashed to the two beams
across the shaft whose ends show under them, and the shaft open under it. Whole; wet and sagging,
the flood coming through; giving way; and gone, its boards falling with him."""
import numpy as np
from PIL import Image

from pd_art import BACKDROPS
from pd_fx_tools import SPILL
from pd_kit_matter import ramp
from pd_rides_fall_water import pictures as fall_water
from pd_rides_loose import WET, debris, loose, put_on, tipped
from pd_rides_pit import JOINT, lit_by_candle, rooted, shaft_back
from pd_rides_planks import GAP, LIP, MIDDLE, PLANKS, SNAPPED, WIDE, beam, coiled, nailed, plank, snapped

PLANK = ramp('#22150e', '#584027', '#83633d', '#a88354', '#c4a16e', '#dcc092', '#eedcb8')
PIT = 64
# the flood on the boards, from its top down; a board's lit top is brighter than this (red, green and blue)
POOL = [(150, 112, 78), (112, 76, 56), (88, 60, 46)]
BOARD_TOP = 270
# how much of its edge is foam as it only seeps over the boards, and as it pours in on them
FOAM = (0.28, 0.55)
# its near sides, in shade and open to the storm's light
SIDES = ((38, 17, 18), (104, 46, 27))


def pit():
    """The shaft's first rows under the boards: its near sides a step nearer the light than its far one, the
    dark that gathers under the boards and below, and the day that falls in where a board is gone."""
    hole = np.asarray(Image.open(BACKDROPS / 'ride/fall-hole.png').convert('RGBA'))
    left = MIDDLE - hole.shape[1] // 2
    mask = hole[:, max(-left, 0) : max(-left, 0) + WIDE, 3] > 0
    stone = rooted(lit_by_candle(shaft_back(PIT, WIDE)))
    stone *= np.interp(np.arange(PIT), (0, 4, 8, 28, 60), (0.6, 0.8, 1, 0.86, 0.5))[:, None, None]
    for row in range(PIT):
        first, last = np.flatnonzero(mask[row])[[0, -1]]
        stone[row, first : first + 4] = SIDES[0]
        stone[row, last - 4 : last + 1] = SIDES[1]
        stone[row, last - 5] = JOINT
        lit = slice(GAP[0] - row // 7, GAP[1] + row // 5)
        stone[row, lit] *= 1 + 0.6 * max(0, 1 - row / 24)
    canvas = np.zeros((LIP + PIT, WIDE, 4), np.uint8)
    canvas[LIP:] = np.dstack([np.clip(stone, 0, 255), mask * 255]).astype(np.uint8)

    return canvas


def poured(canvas, x, top, long, wide, seed):
    """Water coming through between two boards, thinner as it falls."""
    random = np.random.default_rng(seed)
    for row in range(long):
        if top + row >= canvas.shape[0]:
            break
        share = row / long
        for step in range(max(1, round(wide * (1 - share * 0.6)))):
            if random.random() > share * 0.75:
                tone = SPILL[int(random.integers(2, 5)) if step == 0 else int(random.integers(1, 4))]
                canvas[top + row, min(x + step, WIDE - 1)] = (*tone, 255)

    return canvas


def pooled(canvas, sag):
    """The flood that has come in over sagging boards lies on them up to the walk line, so whoever stands on
    them stands in water and never over a black gap: its bright broken edge first, the silt under it."""
    random = np.random.default_rng(sag)
    ends = MIDDLE + PLANKS[0][0], MIDDLE + PLANKS[-1][0] + PLANKS[-1][1]
    for x in range(*ends):
        if sag == 1 and GAP[0] - 1 <= x < GAP[1]:
            continue

        board = canvas[LIP:LIP + sag + 2, x, :3].astype(int).sum(-1) > BOARD_TOP
        # over a gap between two boards it lies as deep as they hang there
        deep = int(np.argmax(board)) if board.any() else round(sag * (1 - abs(x - MIDDLE) / MIDDLE) ** 1.1)
        for row in range(deep):
            foam = row == 0 and random.random() < FOAM[sag > 1]
            tone = SPILL[4 if x % 5 == 0 else 3] if foam else POOL[min(row, len(POOL) - 1)]
            canvas[LIP + row, x] = (*tone, 255)

    return canvas


def cover(sag, colours, leans, streams, broken=False):
    canvas = pit()
    for i, (across, long, warp, split) in enumerate(PLANKS):
        middle = (across + long / 2) / MIDDLE
        drop = round(sag * (1 - abs(middle)) ** 1.1)
        slope = warp + (leans * (1 if middle < 0 else -1) if leans else 0)
        piece = plank(long, 40 + i, colours, split)
        piece = snapped(piece) if i == SNAPPED else piece
        put_on(canvas, tipped(piece, slope) if slope else piece, MIDDLE + across, LIP + drop)
    canvas = beam(nailed(canvas, sag), sag, colours, broken)
    if sag:
        canvas = pooled(canvas, sag)
    canvas = coiled(canvas, sag)
    for i, (x, long, wide) in enumerate(streams):
        drop = round(sag * (1 - abs(x - MIDDLE) / MIDDLE) ** 1.1)
        poured(canvas, x, LIP + drop - 1, long, wide, 70 + i)

    return canvas


def pictures():
    # no two gaps or lengths alike, or they read as the teeth of a comb
    drips = ((14, 9, 1), (31, 24, 1), (36, 12, 1), (63, 30, 1), (84, 14, 1), (101, 20, 1))
    jets = ((12, 16, 1), (31, 46, 3), (37, 24, 1), (54, 62, 2), (62, 34, 2), (72, 62, 8), (83, 52, 3), (103, 28, 2))
    out = {
        'ride/cover': cover(1, PLANK, 0, ()),
        'ride/cover-wet': cover(1, WET, 0, drips),
        'ride/cover-sag': cover(6, WET, 2, jets, True),
        'ride/fall-debris': debris(),
    }
    for name, size, seed in (('boards-a', (104, 70), 5), ('boards-b', (128, 84), 8)):
        for frame, canvas in enumerate(loose((29, 18, 34, 13, 24), size, seed)):
            out[f'ride/{name}-{frame}'] = canvas
    out['ride/cover-gone'] = np.zeros((1, 1, 4), np.uint8)
    out = {name: Image.fromarray(pixels) for name, pixels in out.items()}
    out.update(fall_water())

    return out
