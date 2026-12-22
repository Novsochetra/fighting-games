"""What falls past him on the way down: the cover's boards turning over, splinters, laterite and flying water."""
import numpy as np

from pd_dress_hill_lift import finished, lift
from pd_fx_tools import SPILL
from pd_kit_matter import ramp

# new wood where a board broke
SPLIT = (222, 196, 148)
# the cover's new boards, wet through
WET = ramp('#1a120e', '#453320', '#674f34', '#89704a', '#a88b61', '#c6aa7e', '#e2d0aa')


def board(wide, seed, colours, tall=5):
    """One of the cover's boards seen along its side: a lit wet back, grain in long runs, a check, a nail's
    rust, its ends broken to unequal lengths and pale where they broke."""
    random = np.random.default_rng(seed)
    tones = np.repeat(np.interp(np.arange(tall), (0, 1, tall - 2, tall - 1), (5.2, 3.8, 2.7, 1.2))[:, None], wide, axis=1)
    for row in range(1, tall):
        x = int(random.integers(0, 4))
        while x < wide:
            run = int(random.integers(4, 11))
            tones[row, x:x + run] += random.choice((-0.9, -0.6, 0.5, 0.8))
            x += run + int(random.integers(1, 6))
    check = int(random.integers(3, max(wide // 2, 4)))
    tones[tall // 2, check:check + wide // 3] = 0
    out = np.full((tall, wide, 4), 255, np.uint8)
    out[..., :3] = colours[np.clip(tones.round().astype(int), 0, 6)]
    nail = wide - 5 if seed % 2 else 4
    out[1, nail, :3], out[2:4, nail, :3] = (150, 146, 140), (112, 52, 28)
    for row in range(tall):
        first, last = random.integers(0, 3), random.integers(0, 4)
        out[row, :first] = out[row, wide - last:] = 0
        out[row, first, :3] = out[row, wide - last - 1, :3] = SPLIT if row < tall - 1 else colours[1]

    return out


def put_on(canvas, piece, left, top):
    height, width = canvas.shape[:2]
    for y in range(piece.shape[0]):
        for x in range(piece.shape[1]):
            if piece[y, x, 3] and 0 <= top + y < height and 0 <= left + x < width:
                canvas[top + y, left + x] = piece[y, x]

    return canvas


def tipped(piece, slope):
    """A piece leaning: each column a little lower than the last."""
    tall, wide = piece.shape[:2]
    out = np.zeros((tall + abs(slope), wide, 4), np.uint8)
    for x in range(wide):
        drop = round((x / max(wide - 1, 1) if slope > 0 else 1 - x / max(wide - 1, 1)) * abs(slope))
        out[drop : drop + tall, x] = piece[:, x]

    return out


def turned(piece, quarter):
    return np.rot90(piece, quarter)


def loose(boards, size, seed):
    """Boards on their way down with him, each turning over at its own pace, with the water they
    throw off: four frames that come round again."""
    width, height = size
    random = np.random.default_rng(seed)
    spots = [(random.uniform(0.1, 0.9) * width, random.uniform(0.12, 0.8) * height, int(random.integers(0, 4))) for _ in boards]
    drops = [(int(random.integers(2, width - 2)), int(random.integers(2, height - 6)), int(random.integers(1, 5))) for _ in range(16)]
    frames = []
    for frame in range(4):
        canvas = np.zeros((height, width, 4), np.uint8)
        for i, (wide, (x, y, start)) in enumerate(zip(boards, spots)):
            slope = (0, 4, 0, -4)[(frame + start) % 4]
            piece = tipped(board(wide, 40 + i, WET), slope) if slope else board(wide, 40 + i, WET)
            put_on(canvas, turned(piece, (frame + start) // 2 % 2 if i % 2 else 0), round(x - piece.shape[1] / 2), round(y))
        for x, y, tone in drops:
            canvas[y + frame : y + frame + 3, x] = (*SPILL[tone], 255)
        frames.append(canvas)

    return frames


def debris(size=(380, 300), seed=9):
    """What else comes down: splinters, laterite, leaves and flying water; it tiles down the shaft and
    leaves the middle, where he is, to him."""
    width, height = size
    canvas = np.zeros((height, width, 4), np.uint8)
    random = np.random.default_rng(seed)
    kinds = [(0, 20), (1, 18), (3, 14), (4, 11), (5, 12), (10, 13), (6, 20), (1, 14)]
    pieces = [np.asarray(finished(lift('fx-debris-r2', index, wide), 'cut')) for index, wide in kinds]
    for i in range(26):
        piece = turned(pieces[i % len(pieces)], int(random.integers(0, 4)))
        side = random.choice((-1, 1))
        x = round(width / 2 + side * random.uniform(34, 176)) - piece.shape[1] // 2
        put_on(canvas, piece, x, round(i * height / 26))
    for _ in range(90):
        x, y, long = int(random.integers(0, width)), int(random.integers(0, height - 12)), int(random.integers(3, 11))
        canvas[y : y + long, x] = (*SPILL[int(random.integers(1, 5))], 255)

    return canvas
