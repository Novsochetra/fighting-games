"""Where the rain has found a way through the far wall of the hoist's shaft: a length of the temple's cornice under its
window, three stones of it, the last one broken; the joint over the middle one has opened, ferns have come out of it, and
the water runs down over the petals. Its columns are the wall's own (bm_scene_hoist_wall.py)."""
import numpy as np

from bm_kit_matter import noise

# the cornice's top row, its stones as (from, past the last, how far each has sunk), and where the water comes out over it
TOP, STONES, SPRING = 322, ((146, 178, 0), (178, 207, 1), (207, 232, 3)), 199
# its mouldings from the top down: a lit lip, a fillet, a groove, the petals, a groove and a roll
LIP, GROOVE, ROLL = (0.92, 0.74, 0.6, 0.52, 0.44), 0.12, (0.62, 0.56, 0.44, 0.3)
PETAL, PETALS = 9, 9
DEEP = len(LIP) + 1 + PETALS + 1 + len(ROLL)
# the crack the water comes down in, up to the window's sill
CRACK = ((TOP, 199), (TOP - 8, 201), (TOP - 15, 198), (TOP - 22, 202), (TOP - 31, 200), (TOP - 38, 204))
# fronds, as (where each comes out, where its end hangs, how high it arches)
FRONDS = (
    ((198, -5), (183, 3), 8), ((200, -7), (190, -10), 6), ((200, -8), (205, -19), 1), ((201, -7), (213, -13), 5), ((202, -5), (217, 0), 10), ((200, -4), (193, 6), 4), ((203, -4), (210, 7), 5),
    ((170, -1), (162, -5), 4), ((171, -1), (173, -9), 1), ((172, -1), (179, -5), 4),
)

# the threads the water parts into: (how far from its middle, how light, the rows it is not seen on)
THREADS = (
    (-2, 0.98, ((9, 11), (DEEP, DEEP + 3), (34, 38), (47, 84))), (-1, 0.78, ((4, 9), (16, 24), (30, 34), (41, 46), (52, 84))), (1, 0.92, ((0, 2), (13, 15), (DEEP + 4, 33), (39, 84))),
    (3, 0.7, ((0, 6), (12, 84))),
)


def petals(wide):
    """A row of upright petals, a dark line between them and a rib down each."""
    x, y = np.arange(wide)[None] % PETAL - PETAL // 2, np.arange(PETALS)[:, None]
    half = np.interp(y, (0, 2, 5, PETALS - 1), (0.4, 2.4, 3.6, 3.2))
    light = np.where(np.abs(x) <= half, 0.5 - 0.055 * x - 0.012 * y, 0.17)

    return np.where((np.abs(x) <= half) & (np.abs(x) > half - 1) & (x < 0), 0.74, np.where((x == 0) & (y > 3), 0.38, light))


def moulded(out):
    grain = 0.07 * noise((out.width, DEEP), (5, 3), 71)
    for i, (left, right, sunk) in enumerate(STONES):
        wide = right - left
        face = np.concatenate([np.repeat(np.array(rows)[:, None], wide, 1) for rows in (LIP, (GROOVE,))] + [petals(wide)] + [np.repeat(np.array(rows)[:, None], wide, 1) for rows in ((GROOVE,), ROLL)])
        face = face + grain[:, left:right] * (face > 0.2)
        face[:, 0], face[:, -1] = np.minimum(face[:, 0] + 0.16, 0.9), 0.06
        whole = np.ones(face.shape, bool)
        if i == len(STONES) - 1:
            # it broke aslant, and the wall's rough core is seen where its end was
            broken = wide - 3 - 0.55 * np.arange(DEEP) + 2.6 * noise((DEEP, 16), (4, 16), 9)[0]
            whole = np.arange(wide)[None] < broken[:, None]
            face = np.where(np.arange(wide)[None] > broken[:, None] - 2, 0.66, face)

        rows, columns = np.nonzero(whole)
        out.light[TOP + sunk + rows, left + columns] = face[whole]
        # its shade on the wall
        for x in range(left, right):
            foot = TOP + sunk + (np.flatnonzero(whole[:, x - left]).max(initial=0)) + 1
            out.light[foot, x] = 0.05
            out.light[foot + 1:foot + 7, min(out.width - 1, x + 3)] *= np.linspace(0.5, 0.9, 6)


def wet(out):
    """The crack, and what comes out of it: down over the cornice in a sheet that shines, then thinner down the wall."""
    rows, columns = np.array(CRACK).T
    for y in range(rows.min(), TOP):
        x = round(float(np.interp(y, rows[::-1], columns[::-1])))
        out.light[y, x:x + 1 + (y > TOP - 18)] = 0.05
        out.light[y, x - 1] = max(out.light[y, x - 1], 0.6)
        out.light[y, x + 2] *= 0.7

    way = noise((90, 16), (13, 16), 5)[0]
    for deep in range(84):
        y, middle = TOP + deep, SPRING + round(2.2 * way[deep])
        half = 4 if deep < DEEP else 3 - deep // 34
        out.light[y, middle - half:middle + half + 1] *= 0.72
        for across, light, breaks in THREADS:
            if not any(first <= deep < last for first, last in breaks):
                out.light[y, middle + across] = max(0.3, light - 0.3 * (deep >= DEEP) - deep / 160)


def frond(out, start, end, arch):
    """One frond of fern: its rib bent over by its own weight, its leaflets shorter toward the end."""
    (x0, y0), (x1, y1) = start, end
    long = int(np.hypot(x1 - x0, y1 - y0) + arch)
    for step in range(long + 1):
        share = step / long
        x, y = x0 + (x1 - x0) * share, TOP + y0 + (y1 - y0) * share - arch * 4 * share * (1 - share) * 0.7
        leaf = round(2.6 * np.sin(np.pi * min(1, share + 0.22)))
        for away in range(-leaf, leaf + 1):
            row, column = round(y + abs(away) * 0.6), round(x + away * (0.35 if abs(x1 - x0) > 6 else 1))
            if step % 2 and away:
                continue

            out.light[row, column] = 0.84 - 0.3 * share - 0.12 * (away > 0) - 0.1 * abs(away)
            out.ink[row, column] = 'moss'


def spring(out):
    moulded(out)
    wet(out)


def grown(out):
    """Its ferns, and moss along what the water keeps wet: after the wall has its ink."""
    keeps = noise((out.width, 16), (6, 16), 21)[0]
    for x in range(180, 226):
        sunk = next(sunk for left, right, sunk in STONES if left <= x < right)
        if keeps[x] > 0.1 - 0.5 * (abs(x - SPRING) < 8):
            for deep in range(1 + int(3 * keeps[x] > 0.9)):
                out.light[TOP + sunk + deep, x], out.ink[TOP + sunk + deep, x] = 0.78 - 0.2 * deep, 'moss'

    for each in FRONDS:
        frond(out, *each)
