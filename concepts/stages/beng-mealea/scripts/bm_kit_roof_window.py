"""A blind window under the eave: a moulded frame, and two or three turned bars in its shade, one of them (`gone`) broken off."""
import numpy as np

# a turned bar's rows: (how far in from its widest, tone); it comes round every eight rows
BAR = ((0, 4.2), (0, 3.4), (1, 2.4), (1, 3.8), (0, 3.9), (0, 3.2), (1, 2.6), (1, 3.4))
ROUND = (0.9, 0.5, 0.0, -0.6, -1.2)
FRAME = 4


def bar(rows, broken_from=None):
    out = np.full((rows, 5), 0.6)
    for row in range(rows):
        if broken_from is not None and broken_from <= row < rows - 3:
            continue

        inward, tone = BAR[row % len(BAR)]
        out[row, inward:5 - inward] = (tone + np.array(ROUND))[inward:5 - inward]

    return out


def window(wide, tall, gone):
    out = np.full((tall, wide), 0.6)
    for i, tone in enumerate((4.4, 3.2, 3.6, 1.0)):
        out[i, i:wide - i] = tone + 0.5
        out[i:tall - i, i] = tone + 0.2
        out[tall - 1 - i, i:wide - i] = tone - (0.7 if i < 3 else -0.4)
        out[i:tall - i, wide - 1 - i] = tone - 1.1 if i < 3 else 0.6

    inside = tall - 2 * FRAME
    for i in range((wide - 2 * FRAME) // 7):
        left = FRAME + 1 + i * 7
        out[FRAME:FRAME + inside, left:left + 5] = bar(inside, 6 if i == gone else None)

    out[FRAME:FRAME + 2, FRAME:wide - FRAME] -= 1.3

    return np.maximum(out, 0)
