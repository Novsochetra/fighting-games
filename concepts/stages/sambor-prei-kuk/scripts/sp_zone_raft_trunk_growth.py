"""The broken end of the mooring post in the near water (sp_zone_raft_near.py)."""
import numpy as np

from sp_layers_west_kit import image, rgba

# how far each column of the post's broken end stands over its first row, and the pale grain inside it
SPLINTERS, END_GRAIN = (2, 5, 3, 1, 4, 7, 5, 2, 3, 1, 4, 2), [(236, 214, 162), (196, 160, 110)]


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
