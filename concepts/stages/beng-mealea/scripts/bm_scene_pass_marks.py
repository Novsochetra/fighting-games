"""What tells a mason's block from a boulder: rows of chisel strokes, a corner knocked off, now and then a carved
edge."""
import numpy as np

from bm_props_matter import Drawing

# a plain face is this wide and tall, with no joint in it
FACE = 12, 8
LEAST = 0.2


def plain_faces(light, seed):
    """Spots with room for a mark, in an order of chance, none near another."""
    wide, tall = FACE
    random = np.random.default_rng(seed)
    spots = [(x, y) for y in range(12, light.shape[0] - tall - 6, 2) for x in range(4, light.shape[1] - wide - 4, 2)]
    chosen = []
    for at in random.permutation(len(spots)):
        x, y = spots[at]
        part = light[y:y + tall, x:x + wide]
        if np.nanmin(part) > LEAST and not np.isnan(part).any() and all(abs(x - other_x) + abs(y - other_y) > 26 for other_x, other_y in chosen):
            chosen.append((x, y))

    return chosen


def chiselled(out, x, y, random):
    """A few strokes of a chisel, no two as long or as far apart, and a chip where it slipped."""
    lean, column = random.choice((-1, 1)), x + 1
    for _ in range(int(random.integers(2, 5))):
        first = y + int(random.integers(0, 3))
        for step in range(int(random.integers(2, 6))):
            out.light[first + step, column + (step // 2) * lean] -= 0.12

        column += int(random.integers(2, 4))

    chip = y + int(random.integers(2, FACE[1])), x + int(random.integers(0, FACE[0] - 2))
    out.light[chip], out.light[chip[0] + 1, chip[1]] = 0.12, 0.62


def moulded(out, x, y):
    """The end of a carved string: two rolls with a row of beads between."""
    wide = FACE[0]
    for row, tone in enumerate((0.2, 0.12, -0.16, 0.0, -0.16, 0.16, -0.12)):
        out.light[y + row, x:x + wide] = np.clip(out.light[y + row, x:x + wide] + tone, 0.08, 0.72)

    out.light[y + 3, x + 1:x + wide:3] += 0.24


def worked(drawing, seed):
    """Its plain faces marked, one of them carved."""
    out = Drawing(drawing.light.copy(), drawing.ink.copy())
    random = np.random.default_rng(seed + 1)
    for i, (x, y) in enumerate(plain_faces(drawing.light, seed)):
        if i == 1:
            moulded(out, x, y)
        else:
            chiselled(out, x, y, random)

    return out
