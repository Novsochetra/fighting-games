"""The raiders' boat at the court's lower right corner, close to the eye and almost a silhouette: its
prow in from the right, half sunk, its nose up out of the water, a rag on it, and the slack rope to
the post it was tied to. Seen flat from the side, the low sun only along its upper edge."""
import random

import numpy as np

HULL = ((16, 17, 25), (25, 24, 32), (37, 33, 38), (54, 45, 43))
RIM = ((236, 188, 98), (170, 118, 66))
ROPE = ((44, 34, 34), (150, 112, 66))
RAG = ((60, 26, 34), (96, 38, 40), (176, 84, 58))
GLINT = (236, 208, 146)
# the prow's tip, the row the boat's upper edge runs level at, and the row the water stands at round it
TIP, LEVEL, LINE = (0, 186), 201, 211
POST = (-24, 184)


def dot(pixels, x, y, colour):
    if 0 <= y < pixels.shape[0] and 0 <= x < pixels.shape[1]:
        pixels[y, x] = (*colour, 255)


def edge(across):
    """The boat's upper edge: from the tip down in one long curve till it lies level."""
    return LEVEL - (LEVEL - TIP[1]) * np.exp(-across / 11)


def keel(across):
    """Its underside: the stem runs back under the tip and down into the water."""
    return TIP[1] + 3 + 9.5 * np.sqrt(max(across - 1, 0) / 2.2)


def hull(pixels, left, right):
    for x in range(left, right):
        across = x - left
        top, foot = round(edge(across)), min(216, round(keel(across)))
        for y in range(top, max(foot, top + 3)):
            down = y - top
            tone = 3 if down == 2 else 2 if down in (3, 4) else 0 if down == 5 else 1
            dot(pixels, x, y, RIM[0] if down == 0 else RIM[1] if down == 1 and (x * 3 // 5) % 4 else HULL[tone])


def post(pixels, x, top):
    """A short mooring pile, its head worn round, a ring of weed where the water has stood."""
    for y in range(top, 216):
        for i in range(5):
            if y == top and i in (0, 4):
                continue
            tone = RIM[0] if i == 0 or y == top else HULL[3 if i == 1 else 0 if i == 4 else 2]
            if y > LINE - 3 and i:
                tone = HULL[0]
            dot(pixels, x + i, y, tone)
    for row in (4, 6):
        for i in range(-1, 6):
            dot(pixels, x + i, top + row, ROPE[1] if i < 2 else ROPE[0])


def slack_rope(pixels, start, end, sag):
    (x0, y0), (x1, y1) = start, end
    for x in range(x0, x1 + 1):
        share = (x - x0) / (x1 - x0)
        y = round(y0 + (y1 - y0) * share + sag * 4 * share * (1 - share))
        dot(pixels, x, y, ROPE[1] if x % 3 else ROPE[0])
        dot(pixels, x, y + 1, ROPE[0])


def rag(pixels, x, top):
    """The raiders' red cloth, knotted under the tip and hanging wet."""
    for i, (first, tall) in enumerate(((1, 6), (0, 11), (0, 12), (1, 9), (2, 5))):
        for row in range(first, tall):
            dot(pixels, x + i, top + row, RAG[2 if i == 0 or row == first else 1 if i < 3 else 0])


def under_water(pixels, rng):
    """From the water's line down it is only a reflection: lying strokes with the water between them,
    fewer the nearer the screen's foot, and a broken light along the line itself."""
    seen = pixels[LINE - 1, :, 3] > 0
    for row in range(LINE, pixels.shape[0]):
        x = 0
        while x < pixels.shape[1]:
            run = rng.randint(3, 10)
            if rng.random() < 0.2 + (row - LINE) * 0.09:
                pixels[row, x:x + run] = 0
            elif row == LINE and rng.random() < 0.7:
                pixels[row, x:x + run][seen[x:x + run]] = (*GLINT, 255)
            x += run


def sunk_boat(pixels, tip, right):
    slack_rope(pixels, (tip + POST[0] + 4, POST[1] + 6), (tip + 5, TIP[1] + 7), 5)
    hull(pixels, tip, right)
    rag(pixels, tip + 5, TIP[1] + 6)
    under_water(pixels, random.Random(14))


def mooring(pixels, tip):
    """The post by itself: it stands where it is driven in while the boat lifts and bobs."""
    post(pixels, tip + POST[0], POST[1])
    under_water(pixels, random.Random(14))
