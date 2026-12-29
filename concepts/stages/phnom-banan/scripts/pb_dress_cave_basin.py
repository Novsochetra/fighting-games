"""Rimstone basins seen from the side: a swollen wall under a bright lip, teal water showing only as
the line at its brim, and a thread of it running over to the pool below.

Set side by side, each a step lower than the last, they stand as a terrace.
"""
import numpy as np

from pb_dress_cave_draw import dot
from pb_dress_cave_flowstone import groove
from pb_dress_cave_rock import dome, fringe
from pb_dress_cave_stone import CREAM, Stone
from pb_dress_cave_tools import canvas

WATER = ((24, 96, 104), (52, 156, 152), (150, 228, 208), (232, 255, 236))


def basin(width, height, ramp=CREAM, seed=41):
    stone = Stone(width, height, ramp, seed)
    half = width / 2
    for row in range(2, height):
        stone.row(row, half, half * bowl((row - 2) / max(height - 3, 1)), lift=-1)

    for x in range(int(half * 0.45), int(half * 1.55), 5):
        groove(stone, x, 5, int(stone.rng.integers(4, max(5, height - 5))))

    scallop(stone, half, width, height)
    stone.row(0, half, half - 2, lift=2)
    stone.row(1, half, half - 2, lift=1)
    out = stone.picture()
    brim(out, width)

    return out


def bowl(share):
    """How wide the wall is at this share of its height: a full lip, a tucked waist, a spread foot."""
    lip, waist = 0.94 - 0.42 * min(share / 0.7, 1) ** 1.6, 0.52
    if share < 0.7:
        return lip

    return waist + 0.3 * ((share - 0.7) / 0.3) ** 2


def scallop(stone, half, width, height):
    x = 4.0
    while x < width - 4:
        size = float(stone.rng.uniform(2.5, 4.5))
        dome(stone, x, 1, size, 4)
        fringe(stone, x, 5, size - 0.5, max(2, min(7, height - 7)))
        x += size * 1.7

    if height > 16:
        for x in np.linspace(half * 0.45, half * 1.55, max(2, width // 14)):
            dome(stone, x, height - 6, float(stone.rng.uniform(3.5, 5)), 6)


def brim(out, width):
    """The water stands just proud of the lip: a bright edge with a glimmer or two."""
    for x in range(3, width - 3):
        dot(out, x, 0, WATER[1])
        dot(out, x, 1, WATER[2] if x % 7 < 4 else WATER[1])


def spilling(piece, place, beats=4):
    """Frames with a thread falling from the brim at `place` to the basin's foot."""
    frames = []
    for beat in range(beats):
        frame = piece.copy()
        for y in range(1, frame.height):
            step = (y - beat * 2) % 8
            tone = 3 if step < 2 else 2 if step < 5 else 1
            dot(frame, place, y, WATER[tone])
            if y > 3 and step < 4:
                dot(frame, place + 1, y, WATER[1])
        for across in (-2 - beat % 2, 3 + beat % 2):
            dot(frame, place + across, frame.height - 1 - (beat // 2), WATER[3])
        dot(frame, place + (beat % 2) * 2 - 1, frame.height - 2, WATER[2])
        dot(frame, (beat * 11 + 6) % (frame.width - 10) + 5, 0, WATER[3])
        frames.append(frame)

    return frames


# rows below the longest tip for the drop to fall through
FALL = 10


def dripping(piece):
    """Six beats of a hanging stone: a bead swells on its longest tip and lets go.

    A piece with frames is also not swayed by the engine, as a stone must not be.
    """
    box = piece.getchannel('A').getbbox()
    row = [x for x in range(piece.width) if piece.getpixel((x, box[3] - 1))[3]]
    x, tip = row[len(row) // 2], box[3]
    frames = []
    for beat in range(6):
        frame = canvas(piece.width, piece.height + FALL)
        frame.paste(piece, (0, 0))
        for down, tone in {3: ((0, 3),), 4: ((3, 2), (4, 3)), 5: ((8, 2), (9, 3))}.get(beat, ()):
            dot(frame, x, tip + down, WATER[tone])
        frames.append(frame)

    return frames
