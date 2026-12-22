"""The far landing's timber in the rafts' own honey wood: its mooring post, squared, lit down its left side, with the
ferry's rope made fast round it in turns and the slack hung from them; its planks' and its beam's upper edges in the sun,
the blue kept for what is turned from it. Called by sp_rides.py (`landings`).
"""
import numpy as np

from sp_layers_west_kit import image, rgba
from sp_zone_raft_load import ROPE, put
from sp_zone_raft_logs import SHADE, WOOD

# the post: its first column and row, the planks' upper row, its tones from the sun to the shade
LEFT, TOP, WALK = 24, 2, 61
ACROSS = [WOOD[1], WOOD[0], WOOD[1], WOOD[2], WOOD[2], WOOD[3], SHADE[0], SHADE[1]]
# the lashing round its head and the ferry's rope round its middle: (first row, turns)
LASHED, TURNS = (8, 3), (37, 5)
# the slack, from the turns out in two long bights and the end that hangs by itself
LOOPS = [[(-2, 40), (-7, 43), (-10, 48), (-10, 54), (-7, 57), (-4, 54), (-2, 47)], [(-2, 44), (-5, 46), (-7, 50), (-5, 53), (-2, 50)]]
END = [(9, 45), (11, 48), (12, 53), (11, 57), (12, 60)]
# the beam under the planks: its rows from the lit one down
BEAM = [WOOD[3], SHADE[0], SHADE[1], SHADE[2]]


def post(out):
    right = LEFT + len(ACROSS)
    for y in range(TOP, WALK):
        for i, tone in enumerate(ACROSS):
            # a long check in the wood, and a knot where a branch was
            split = i == 3 + (y // 13) % 2 and y % 13 < 9
            put(out, LEFT + i, y, WOOD[4] if split else tone)

        put(out, LEFT - 1, y, SHADE[2])
        put(out, right, y, SHADE[3])

    for dx, dy, tone in ((2, 0, 4), (3, 0, 5), (4, 0, 4), (2, 1, 5), (3, 1, 4), (4, 1, 3), (3, -1, 3), (3, 2, 1)):
        put(out, LEFT + dx, 28 + dy, WOOD[tone])

    # its head, split by years of sun
    for i, gone in enumerate((1, 0, 0, 1, 2, 1, 1, 2)):
        out[:TOP + gone, LEFT + i] = 0
        put(out, LEFT + i, TOP + gone, WOOD[0] if i < 5 else WOOD[2])
        put(out, LEFT + i, TOP + gone - 1, SHADE[3])


def turns(out, first, count):
    for turn in range(count):
        y = first + turn * 2
        # every turn bulges past the post by its own much
        first_x, last_x = -2 + turn % 2, len(ACROSS) + (turn * 2 % 3 > 0)
        for x in range(first_x, last_x + 1):
            edge = x in (first_x, last_x)
            lay = (x + turn * 2) % 4
            shaded = x > len(ACROSS) * 0.65
            put(out, LEFT + x, y, SHADE[3] if edge else ROPE[min(2, (lay > 1) + shaded)])
            put(out, LEFT + x, y + 1, SHADE[3] if edge else ROPE[2] if not shaded else SHADE[2])

    for x in range(-1, len(ACROSS) + 1):
        put(out, LEFT + x, first - 1, SHADE[3])
        put(out, LEFT + x, first + count * 2, SHADE[2])


def line(out, points):
    # a rope a finger thick, laid in two strands, dark on the side away from the sun
    for (x0, y0), (x1, y1) in zip(points, points[1:]):
        steps = max(abs(x1 - x0), abs(y1 - y0))
        for i in range(steps):
            x, y = LEFT + round(x0 + (x1 - x0) * i / steps), round(y0 + (y1 - y0) * i / steps)
            put(out, x + 2, y, SHADE[3])
            put(out, x - 1, y, SHADE[2])
            put(out, x, y, ROPE[(x + y) % 3 == 0])
            put(out, x + 1, y, ROPE[1 + (x + y) % 2])


def timbered(out):
    # the planks and the beam keep their painted joints and ends; the sun comes back to their upper rows
    for y in range(WALK, WALK + 3):
        for x in range(out.shape[1]):
            light = out[y, x, :3].mean()
            if out[y, x, 3] and light > 70:
                out[y, x, :3] = WOOD[(0 if light > 170 else 1) if y == WALK else 2 if light > 120 else 3]

    for row, tone in enumerate(BEAM):
        for x in range(16, out.shape[1] - 1):
            y = WALK + 4 + row
            if out[y, x, 3]:
                grain = (x * 5 + row * 7) % 11 < 3
                out[y, x, :3] = tone if not grain else BEAM[min(3, row + 1)]


def moored(landing):
    """`landing`: the painted one, its legs already in the water"""
    out = rgba(landing)
    # the painted post goes, with the iron ring and the closed coil that read as one figure
    out[:WALK] = 0
    timbered(out)
    post(out)
    line(out, END)
    for loop in LOOPS:
        line(out, loop)

    turns(out, *LASHED)
    turns(out, *TURNS)

    return image(out)
