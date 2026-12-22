"""What grows on the near bank's great trunk: the stub of a bough that broke long ago, a fern in its crook. Called by
sp_zone_raft_trunks.py. And the broken end of the mooring post in the near water (sp_zone_raft_near.py).
"""
import numpy as np

from sp_layers_west_kit import image, rgba

STUB = [(18, 40, 48), (32, 58, 62), (54, 80, 74), (98, 110, 86)]
GRAIN = [(116, 86, 62), (176, 138, 92), (226, 194, 136)]
FERN = [(30, 58, 50), (58, 88, 56), (98, 118, 62), (150, 156, 84)]
# how far each column of the post's broken end stands over its first row, and the pale grain inside it
SPLINTERS, END_GRAIN = (2, 5, 3, 1, 4, 7, 5, 2, 3, 1, 4, 2), [(236, 214, 162), (196, 160, 110)]


def put(out, x, y, tone):
    if 0 <= y < out.shape[0] and 0 <= x < out.shape[1]:
        out[y, x] = (*tone, 255)


def stub(out, x, y, long, side=1):
    """a bough's stump, climbing a little, its end splintered pale"""
    for i in range(long):
        thick = 6.5 - 1.6 * i / long
        middle = y - i * 0.45
        for row in range(round(middle - thick), round(middle + thick) + 1):
            share = (row - middle + thick) / (2 * thick)
            put(out, x + side * i, row, STUB[int(np.clip(round(3.3 - 3.4 * share), 0, 3))])

    for row in range(-5, 6):
        reach = (3, 1, 4, 2, 5, 2, 3, 1, 3, 1, 2)[row + 5]
        for i in range(reach):
            put(out, x + side * (long + i), round(y - long * 0.45) + row, GRAIN[2 if row < -1 else 1 if row < 3 else 0])


def fern(out, x, y, fronds):
    """fronds [(how far out, how far up)] bowing over their own weight, leaflets under each"""
    for number, (reach, high) in enumerate(fronds):
        count = abs(reach) + high
        for i in range(count + 1):
            t = i / count
            column, row = round(x + reach * t), round(y - high * 2.2 * t * (1 - t * 0.72))
            tone = FERN[min(3, 1 + (reach < 0) + (t < 0.5))]
            put(out, column, row, tone)
            for down in range(1, round(4 * (1 - t)) + 1):
                if i % 2:
                    put(out, column, row + down, FERN[max(0, 2 - down + (reach < 0))])


def splintered(post):
    # broken off, not sawn: every column of its end a splinter of its own height
    values = rgba(post)
    out = np.concatenate([np.zeros((8, values.shape[1], 4)), values])
    tops = (out[..., 3] > 0).argmax(axis=0)
    for i, x in enumerate(np.nonzero(out[..., 3].any(axis=0) & (tops < 14))[0]):
        up = SPLINTERS[i % len(SPLINTERS)]
        out[tops[x] - up:tops[x], x] = out[tops[x] + 1, x]
        out[tops[x] - up, x, :3] = END_GRAIN[0 if i < 5 else 1]
        if up < 3:
            out[tops[x] - up + 1, x, :3] = END_GRAIN[1]

    return image(out)
