"""The ferry and the raiders' boats, from the paintings on their own pixels: nothing is scaled, only
shortened where the wood runs on."""
import numpy as np

from pd_crossings_tools import (
    GLASS, bar, blank, cut, dot, few, graded, lamplit, lay, own, side_by_side, slanted,
    without_columns,
)

DARK = (22, 18, 24)
BEAM = [(108, 82, 56), (74, 54, 42)]


def lit_glass(pixels, box):
    """The lamp's pale glass, burning."""
    left, top, right, bottom = box
    part = pixels[top:bottom, left:right]
    light = part[..., :3].astype(int).sum(-1)
    glass = (part[..., 3] > 0) & (light > 520)
    rows = np.nonzero(glass.any(1))[0]
    middle = rows.mean()
    for y in rows:
        part[y][glass[y]] = (*GLASS[min(2, int(abs(y - middle) * 0.8))], 255)


# ferry: 124 x 77, the deck from column 6 to 118 on row 58, the rope's wheel round (60, 12)
FERRY_DECK = (6, 58)


def ferry():
    raw = own('ferry-r2b')
    hull_rows = (84, 96)
    left = cut(raw, 10, 79, 63, hull_rows[1])
    left[:5, 20:] = 0
    left = graded(without_columns(left, (28, 37)), (1.35, 1.25, 1.12), 1.05, 6)
    right = left[:, ::-1]

    canvas = blank(124, 78)
    deck_x, deck_y = FERRY_DECK
    hull_y = deck_y + 2
    lay(canvas, left, 0, hull_y)
    lay(canvas, right, 124 - right.shape[1], hull_y)

    bar(canvas, (deck_x + 3, deck_y + 5, deck_x + 109, deck_y + 6), DARK)
    bar(canvas, (deck_x + 3, deck_y + 5, deck_x + 38, deck_y + 7), DARK)
    bar(canvas, (deck_x + 74, deck_y + 5, deck_x + 109, deck_y + 7), DARK)
    for x in (deck_x + 6, deck_x + 17, deck_x + 28, deck_x + 81, deck_x + 92, deck_x + 103):
        bar(canvas, (x - 1, deck_y + 5, x + 5, deck_y + 8), DARK)
        bar(canvas, (x, deck_y + 5, x + 4, deck_y + 7), BEAM[1])
        bar(canvas, (x, deck_y + 5, x + 4, deck_y + 6), BEAM[0])

    deck = side_by_side(cut(raw, 30, 80, 86, 85), cut(raw, 140, 80, 196, 85))
    rail = side_by_side(cut(raw, 30, 68, 86, 80), cut(raw, 140, 68, 196, 80))
    straw = np.zeros(rail.shape[:2], bool)
    straw[8:, :] = True
    straw &= ~np.isin(np.arange(112), [*range(14, 20), *range(26, 31), *range(82, 87), *range(92, 98)])[None]
    rail[straw] = 0
    lay(canvas, rail, deck_x, deck_y - 12)
    lay(canvas, deck, deck_x, deck_y)

    mast = cut(raw, 100, 31, 120, 80)
    mast[37:41, 10:16] = mast[33:37, 10:16]
    mast[36:, :10] = 0
    mast[36:, 16:] = 0
    shaft = mast[28:35].copy()
    mast = np.concatenate([mast[:28], shaft, mast[28:]])
    lit_glass(mast, (0, 8, 10, 28))
    lay(canvas, mast, 49, deck_y - mast.shape[0])

    canvas = graded(canvas, (1.04, 1.0, 0.97), 0.95)
    lamp = (54, deck_y - mast.shape[0] + 19)
    canvas = few(lamplit(canvas, lamp, 44, 0.5), 24)
    burn(canvas, (lamp[0] - 2, lamp[1] - 1))

    return canvas, lamp


def burn(canvas, corner):
    """The flame inside the glass, five wide: white in its heart, amber at its rim."""
    x, y = corner
    for row, tones in enumerate(('21112', '10001', '21012')):
        for i, tone in enumerate(tones):
            dot(canvas, x + i, y + row, GLASS[int(tone)])


RIM = [(214, 168, 104), (190, 142, 86), (126, 82, 52)]
RAG = [(188, 74, 56), (150, 50, 44), (108, 34, 36), (70, 24, 30)]


def deeper(hull, by):
    """The hull `by` rows deeper amidships and less toward its ends, so its curve stays whole."""
    out = np.zeros((hull.shape[0] + by, *hull.shape[1:]), np.uint8)
    for x in range(hull.shape[1]):
        rows = np.nonzero(hull[:, x, 3])[0]
        if len(rows) == 0:
            continue

        top, height = rows[0], len(rows)
        taller = height + min(by, round(height / 3))
        out[top : top + taller, x] = hull[top + np.arange(taller) * height // taller, x]

    return out


def dugout():
    """The ferry's near hull on its own, an upswept end at each side, nothing standing in it: its rim
    runs on where the planks lay over it, and it is deeper, as it sits in the water by them."""
    raw = own('ferry-b')
    hull = cut(raw, 5, 80, 243, 100)
    for x in range(42, 196):
        hull[:7, x] = 0
        hull[7:9, x] = hull[7:9, 30 + (x - 42) % 11]

    for x in range(1, 42):
        gold = np.nonzero(hull[:, x, 0] > 190)[0]
        if len(gold) == 0:
            hull[:, x] = hull[:, x - 1]
        else:
            hull[: gold[0] if x < 18 else 7, x] = 0

    end = hull[:, :42]
    hull = side_by_side(end, hull[:, 59:106], end[:, ::-1])
    hull = deeper(graded(hull, (1.35, 1.25, 1.15), 1.0, 5), 5)

    return rimmed(hull)


def rimmed(hull):
    """One row of worn, lit wood along the hull's edge, a duller one under it."""
    for x in range(hull.shape[1]):
        top = np.nonzero(hull[:, x, 3])[0][0]
        tone = RIM[(x * 7 // 5) % 3 == 0]
        hull[top, x] = (*tone, 255)
        hull[top + 1, x] = (*RIM[2], 255)
        if hull[top + 2, x, 0] > 150:
            hull[top + 2, x] = hull[top + 3, x]

    return hull


def standard():
    """The pole at the stern with a rag round it, dyed the raiders' red."""
    pole = cut(own('raider-boats-r2'), 40, 1, 54, 28)
    pole = graded(pole, (1.5, 1.2, 0.95), 1.0, 8)
    pale = pole[..., :3].max(-1) > 118
    pale[:9] = False
    pale &= pole[..., 3] > 0
    tone = np.digitize(pole[..., :3].max(-1), [150, 190, 225])
    shade = pole[..., 3] > 0
    shade[:, 4:] = False
    shade[:14] = False
    pole[shade & ~pale] = (*RAG[3], 255)
    pole[pale] = [(*RAG[3 - step], 255) for step in tone[pale]]

    return pole


def longboat():
    hull = dugout()
    canvas = blank(hull.shape[1], 52)
    lay(canvas, standard(), 21, 3)
    lay(canvas, hull, 0, 23)

    return few(canvas, 24)


def punt():
    hull = cut(own('raider-boats-r2'), 14, 74, 162, 93)
    hull = without_columns(hull, (52, 66), (84, 98))

    return few(graded(hull, (1.12, 1.05, 0.95), 1.1), 16)


# a raiders' boat going down: broken through at `at`, both halves tipping into the breach
SPLINTER = [(206, 164, 108), (158, 112, 70), (96, 66, 46)]


def broken(boat, at, tip=8):
    """The break is a ragged wedge, wide at the rim, its edges fresh wood."""
    left, right = boat[:, :at].copy(), boat[:, at:].copy()
    rim = np.nonzero(boat[:, at, 3])[0][0]
    for row in range(rim, boat.shape[0]):
        gone = max(0, 5 - (row - rim) // 3) + (row * 7) % 4
        left[row, at - gone :] = 0
        right[row, :gone] = 0
        if left[row, at - gone - 1, 3]:
            left[row, at - gone - 1, :3] = SPLINTER[row % 3]

        if right[row, gone, 3]:
            right[row, gone, :3] = SPLINTER[(row + 1) % 3]

    return few(side_by_side(slanted(left, tip), slanted(right, -tip)), 24)
