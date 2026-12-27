"""The sun's way on the far water, where the row of pillars has fallen: the strokes under the great arch of `gal-court` and those in
its door, so both lie under the sun at the court's last fight."""
import numpy as np

from pk_wall_painted_cut import LUMA, painting

SCENE = 'gal-court'
# its strokes from dark to light, and those on the lighter water by the far shore
PATH, BY_THE_SHORE = ((104, 62, 42), (140, 80, 44), (176, 104, 46), (214, 140, 54)), ((132, 80, 54), (154, 92, 54), (170, 101, 50))
# each: the box in the painting, its first column and row here, its colours, the light of the water between the strokes, and how
# much more of it each next colour begins at
UNDER_THE_ARCH = ((123, 168, 164, 199), (285, 165), PATH, 41, (15, 32, 60, 92))
IN_THE_DOOR = ((137, 122, 172, 138), (288, 119), BY_THE_SHORE, 61, (9, 24, 46))
# the arch's own stones in the first of these: from which column on, down to which row
STONES = (38, 5)
# the strokes of `gal-far` that lay here, off to one side of the sun: first column and row, past the last
BEFORE = ((281, 165, 345, 196), (309, 119, 334, 127))


def strokes(box, still, steps):
    """The number of every pixel's colour, -1 for the water between them. No pixel stands alone in its colour."""
    x0, y0, x1, y1 = box
    light = painting(SCENE)[y0:y1, x0:x1] @ LUMA
    tone = np.searchsorted(np.add(steps, still), light) - 1
    beside = np.pad(tone, ((0, 0), (1, 1)), constant_values=-1)
    left, right = beside[:, :-2], beside[:, 2:]

    return np.where((tone > left) & (tone > right), np.maximum(left, right), tone)


def laid(out, box, at, colours, still, steps):
    tone, (left, top) = strokes(box, still, steps), at
    if box == UNDER_THE_ARCH[0]:
        tone[:STONES[1], STONES[0]:] = -1
    on = out[top:top + tone.shape[0], left:left + tone.shape[1]]
    stroke = np.array(colours, float)[np.maximum(tone, 0)]
    seen = (tone >= 0) & (stroke @ LUMA > on[..., :3] @ LUMA + 2)
    on[seen, :3] = stroke[seen]


def sunlit(layer, still):
    """`still`: the same layer without any stroke on its water."""
    out = layer.copy()
    for x0, y0, x1, y1 in BEFORE:
        out[y0:y1, x0:x1] = still[y0:y1, x0:x1]
    for strokes_there in (UNDER_THE_ARCH, IN_THE_DOOR):
        laid(out, *strokes_there)

    return out
