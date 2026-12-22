"""The plank cover's own timber: its planks of unequal length seen along their sides, and the ends of
the two beams across the shaft with the rope that lashes the planks down to them."""
import numpy as np

WIDE, LIP = 116, 6
MIDDLE = WIDE // 2
ROPE_TONES = [(104, 80, 54), (182, 156, 108)]
IRON, GLINT, RUST = (36, 30, 32), (150, 146, 140), (112, 52, 28)
# the planks: where each starts from the middle, how long it is, how far its right end has warped
# down, and whether it is split along its length
PLANKS = [(-52, 17, 2, False), (-32, 33, 0, True), (2, 11, 0, False), (24, 29, 1, False)]
# the plank whose right end has snapped off, how much of each row of it went with that, and the gap it
# leaves over the shaft, in columns of the picture
SNAPPED = 2
TORN = (0, 2, 1, 4, 3)
GAP = (MIDDLE + 13, MIDDLE + 24)
# pale new wood where it broke
SPLINTER = (244, 226, 186)
# the two beams across the shaft, by their middles, and how thick a plank is
CROSSING = (-30, 28)
THICK = 5
# where iron holds them down, in columns of the picture
NAILS = (12, 31, 37, 59, 89, 104)


def plank(long, seed, colours, split=False):
    """An old plank seen along its edge: its wet back lit, long grain down its side, a check that opens along
    it, a knot, and its ends eaten away, each row to a length of its own."""
    random = np.random.default_rng(seed)
    tones = np.repeat([[4.4], [3.5], [2.9], [2.2], [1.1]], long, axis=1) + random.normal(0, 0.2)
    for row in range(THICK):
        x = int(random.integers(0, 4))
        while x < long:
            run = int(random.integers(4, 12))
            tones[row, x:x + run] += random.choice((-1, -0.7, 0.5, 0.8))
            x += run + int(random.integers(1, 7))
    knot = int(random.integers(3, max(long - 4, 4)))
    tones[1:3, knot:knot + 2] = 1
    tones[1, knot - 1] += 1
    if split:
        tones[2, long // 4:long // 2] = tones[3, long // 2 - 1:long - 7] = 0
        tones[3, long // 4 + 1:long // 2 - 1] += 1
    out = np.full((THICK, long, 4), 255, np.uint8)
    out[..., :3] = colours[np.clip(tones.round().astype(int), 0, 6)]
    for row in range(THICK):
        first, last = random.integers(0, 2), random.integers(0, 2) + (row > 2)
        out[row, :first] = out[row, long - last:] = 0
        out[row, first, :3] = colours[5]
        out[row, long - last - 1, :3] = colours[1]

    return out


def nailed(canvas, sag):
    """The iron that holds the planks: a dark head with the wet on it, rust under it, at no even distance."""
    for x in NAILS:
        top = LIP + round(sag * (1 - abs(x - MIDDLE) / MIDDLE) ** 1.1)
        rows = np.flatnonzero(canvas[top:top + THICK, x, 3] > 0)
        if len(rows) > 3:
            canvas[top + rows[1], x:x + 2] = (*IRON, 255)
            canvas[top + rows[1], x, :3] = GLINT
            canvas[top + rows[2]:top + rows[3] + 1, x] = (*RUST, 255)

    return canvas


def snapped(piece):
    """A plank broken off at its right end, in splinters."""
    for row, gone in enumerate(TORN):
        end = piece.shape[1] - gone
        piece[row, end:] = 0
        piece[row, end - 1, :3] = SPLINTER if row < 3 else (130, 102, 70)

    return piece


def bound(canvas, x, top, tail):
    """A lashing pulled tight round a plank, three strands wide, its knot under it and one end hanging from
    that, worn thin and blown to the right."""
    dark, pale = ROPE_TONES
    for row in range(-1, THICK + 1):
        for strand in range(4):
            tone = pale if (strand + row) % 3 == 1 else dark
            canvas[top + row, x + strand] = (*tone, 255)
        canvas[top + row, x + 4, :3] = canvas[top + row, x + 4, :3] // 2
    canvas[top + THICK + 1, x + 1:x + 3] = (*dark, 255)
    for row in range(tail):
        canvas[top + THICK + 2 + row, x + 2 + round((row / 5) ** 1.7)] = (*(dark if row % 3 == 2 else pale), 255)

    return canvas


# the coil the raiders have left on the boards: its left end, and each turn's inset and length, from the top down
COIL_AT, COIL = 26, ((3, 9), (1, 13), (0, 15))
COIL_LINE = (44, 28, 20)


def coiled(canvas, sag):
    """A coil of rope laid down on the boards, three turns seen from the side, its end run out to the right."""
    dark, pale = ROPE_TONES
    foot = LIP + round(sag * (1 - abs(COIL_AT + 7 - MIDDLE) / MIDDLE) ** 1.1)
    for i, (inset, long) in enumerate(COIL):
        top = foot - 6 + i * 2
        for x in range(COIL_AT + inset, COIL_AT + inset + long):
            canvas[top, x] = (*(dark if (x + i) % 3 == 0 else pale), 255)
            canvas[top + 1, x] = (*(COIL_LINE if (x + i) % 3 == 1 else dark), 255)
        for end in (0, long - 1):
            canvas[top + 1, COIL_AT + inset + end] = (*COIL_LINE, 255)
    for x in range(COIL_AT + 15, COIL_AT + 21):
        canvas[foot - 1, x] = (*(dark if x % 3 else pale), 255)

    return canvas


def beam(canvas, sag, colours, broken=False):
    """The ends of the two beams across the shaft, round, their rings showing, and what is left of the rope
    that lashed the planks down to them: one lashing worn through, one holding by a turn."""
    for i, across in enumerate(CROSSING):
        x = MIDDLE + across
        drop = round(sag * (1 - abs(across) / MIDDLE)) + (3 if broken and i else 0)
        top = LIP + THICK + drop
        for row in range(6):
            half = (2, 3, 3, 3, 3, 2)[row]
            for column in range(x - half, x + half):
                ring = np.hypot(column - x + 0.5, row - 2.5) % 2 < 0.9
                tone = 5 if row == 0 else 1 if row == 5 or column == x + half - 1 else 3 - ring
                canvas[top + row, column] = (*colours[tone], 255)
        canvas = bound(canvas, x + 5, LIP + drop, 4) if i else canvas

    return bound(canvas, MIDDLE - 46, LIP + round(sag * 0.2), 8)
