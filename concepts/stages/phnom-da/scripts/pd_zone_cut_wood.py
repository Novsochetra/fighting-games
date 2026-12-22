"""Timber, rope and lashings for the Laterite Cut, drawn pixel by pixel in the dressing's own wood:
round poles lit from the upper left, with their grain, and rope of two strands."""
import numpy as np

from pd_dress_hill_tone import BARK, WOOD
from pd_hill_kit import picture_of, rgba

ROPE = [(74, 54, 38), (134, 106, 72), (184, 158, 112), (222, 200, 152)]
DARK = (26, 18, 16)


def pole(pixels, start, end, thick, ramp=BARK, seed=1, shade=0.0):
    """A pole between two points, `thick` at its start and at its end, lit along its upper left."""
    rng = np.random.default_rng(seed)
    start, end = np.array(start, float), np.array(end, float)
    along = end - start
    length = max(np.hypot(*along), 1)
    along /= length
    across = np.array([-along[1], along[0]])
    if across @ np.array([-0.8, -0.6]) < 0:
        across = -across
    grain = np.cumsum(rng.normal(0, 0.25, (int(length) + 3, 3)), axis=0)
    grain -= grain.mean(0)
    reach = max(thick)
    low = np.floor(np.minimum(start, end) - reach).astype(int)
    high = np.ceil(np.maximum(start, end) + reach).astype(int) + 1

    rows, columns = pixels.shape[:2]
    for y in range(max(low[1], 0), min(high[1], rows)):
        for x in range(max(low[0], 0), min(high[0], columns)):
            spot = np.array([x, y]) + 0.5 - start
            place, side = spot @ along, spot @ across
            half = (thick[0] + (thick[1] - thick[0]) * place / length) / 2
            if not 0 <= place <= length or abs(side) > half:
                continue

            turn = side / half
            lane = int(np.clip((turn + 1) * 1.5, 0, 2))
            tone = 2.6 + turn * 1.9 + np.clip(grain[int(place), lane], -0.8, 0.8) - shade
            colour = DARK if turn < -0.74 else ramp[int(np.clip(round(tone), 0, len(ramp) - 1))]
            pixels[y, x] = (*colour, 255)

    return pixels


def rope(pixels, start, end, wide=1, sag=0.0):
    """A rope with a light and a dark strand in turn; `sag` is how far its middle hangs down."""
    start, end = np.array(start, float), np.array(end, float)
    count = int(max(abs(end - start)) * 2) + 1
    seen = set()
    for i in range(count + 1):
        share = i / count
        x, y = start + (end - start) * share
        y += sag * 4 * share * (1 - share)
        for down in range(wide):
            column, row = int(round(x)) + down, int(round(y))
            if (column, row) in seen or not (0 <= row < pixels.shape[0] and 0 <= column < pixels.shape[1]):
                continue

            seen.add((column, row))
            strand = (row + column) // 2 % 2
            tone = ROPE[2 - strand] if down else ROPE[3 - strand]
            pixels[row, column] = (*tone, 255)

    return pixels


def lashing(pixels, left, right, top, turns, lean=1):
    """Turns of rope round a joint, each leaning, a dark row between them."""
    for turn in range(turns):
        for x in range(left, right):
            y = top + turn * 3 + round((x - left) * lean / max(right - left, 1) * 2)
            place = (x - left) / max(right - left - 1, 1)
            tone = ROPE[3] if 0.15 < place < 0.6 else ROPE[2] if place < 0.85 else ROPE[1]
            for row, colour in ((y, tone), (y + 1, ROPE[1] if place < 0.6 else ROPE[0]), (y + 2, DARK)):
                if 0 <= row < pixels.shape[0] and 0 <= x < pixels.shape[1] and pixels[row, x, 3]:
                    pixels[row, x] = (*colour, 255)

    return pixels


def framed(scene, posts, beam, seed=3, shade=0.6):
    """A dug gallery's timbers on a wall: posts `(x, top, foot)` under one beam `(left, right,
    row)`, with a short brace at each post's head."""
    pixels = rgba(scene)
    left, right, row = beam
    for i, (x, top, foot) in enumerate(posts):
        pole(pixels, (x, foot), (x, top), (7, 6), WOOD, seed + i, shade)
        side = 1 if x < (left + right) / 2 else -1
        pole(pixels, (x + side * 2, top + 14), (x + side * 12, row + 4), (4, 4), WOOD, seed + 7 + i, shade + 0.4)
    pole(pixels, (left, row + 3), (right, row + 3), (8, 7), WOOD, seed + 20, shade - 0.3)
    for x, top, _ in posts:
        lashing(pixels, x - 4, x + 5, row + 1, 2)

    return picture_of(pixels)
