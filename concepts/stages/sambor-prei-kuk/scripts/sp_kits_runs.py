"""The long runs of a kit: the painted top of a ledge, wrapped sideways over hundreds of pixels, and what is
made from it (a ledge one course tall, a tread half a course tall).
"""
import numpy as np
from scipy import ndimage

from sp_kits_colour import SHADE, light
from sp_kits_edges import CELL, OUTLINE, over, way_down
from sp_kits_rock import periodic

LIP = 16


def unblushed(values, walk):
    """The painter's blades end in pixels half magenta: they take the straw's own hue."""
    out = values.astype(float).copy()
    head = out[:walk + 2]
    red, green = head[..., 0], head[..., 1]
    solid = head[..., 3] > 0
    straw = head[solid & (np.abs(red - green) < 34) & (light(head) > 120)][:, :3]
    if len(straw):
        hue = straw.mean(axis=0) / max(1, light(straw.mean(axis=0)))
        blush = solid & (red - green > 38) & (light(head) > 70)
        # the magenta in them had darkened them
        head[blush, :3] = np.clip(light(head[blush])[:, None] * 1.35 * hue, 0, 235)

    return out


def seam(one, other):
    # clear on clear costs nothing, clear on paint a lot
    both = (one[..., 3] > 0) & (other[..., 3] > 0)
    gap = ((one[..., :3] - other[..., :3])**2).sum(axis=2) * both

    return gap + 9000 * ((one[..., 3] > 0) != (other[..., 3] > 0))


def joint_costs(run, after, reach, overlap):
    """The best place to go over from one run to the next for each length it leaves, modulo a cell."""
    best = {}
    for cut in range(run.shape[1] - reach - overlap, run.shape[1] - overlap):
        dark = light(run[len(run) // 2:, cut]).mean() * 6
        for start in range(reach):
            paid = seam(run[:, cut:cut + overlap], after[:, start:start + overlap]).mean() + dark
            left = (cut - start) % CELL
            if left not in best or paid < best[left][0]:
                best[left] = (paid, cut, start)

    return best


def chained(runs, reach=40, overlap=8):
    """Runs of one top joined end to start, round and round, each join where the two look most alike; as long
    as a multiple of 16 allows. Joins are upright, so they fall on the stones' own joints."""
    ways = {0: (0, [])}
    for i, run in enumerate(runs):
        joints = joint_costs(run, runs[(i + 1) % len(runs)], reach, overlap)
        longer = {}
        for so_far, (paid, chosen) in ways.items():
            for left, (cost, cut, start) in joints.items():
                key = (so_far + left) % CELL
                if key not in longer or paid + cost < longer[key][0]:
                    longer[key] = (paid + cost, [*chosen, (cut, start)])

        ways = longer

    joints = ways[0][1]
    starts = [joints[i - 1][1] for i in range(len(runs))]

    return np.concatenate([run[:, start:cut] for run, start, (cut, _) in zip(runs, starts, joints)], axis=1)


def grown_from(band):
    """A top without what floats over it on the painting: only blades that stand on its walk line."""
    solid = band[..., 3] > 0
    labels, _ = ndimage.label(solid, structure=np.ones((3, 3)))
    standing = np.isin(labels, np.unique(labels[LIP + 1])) & solid

    return levelled(np.where(standing[..., None], band, 0))


def levelled(band):
    """Nobody stands on a gap: a clear pixel on the walk line, or just under it, takes the one below."""
    out = band.copy()
    for y in range(LIP + 5, LIP - 1, -1):
        empty = out[y, :, 3] == 0
        out[y, empty] = out[y + 1, empty]

    return out


def top_run(ledge, places, reach):
    """`places` are (walk row, from, to) of the ledge picture; rows of the answer: 16 of lip, 16 of top."""
    runs = [grown_from(ledge[walk - LIP:walk + CELL, low:high]) for walk, low, high in places]

    return chained(runs, reach)


def wavering(length, foot, ragged):
    # where the top's foot is drawn toward: up and down by `ragged` rows, so its line is never ruled
    if not ragged:
        return None, 0.0

    wave = periodic(length, np.random.default_rng(length), ragged, waves=14)

    return (foot[0] + foot[1] - 1) / 2 + wave, 40.0


def coped(run, foot, shadow=(0.6, 0.42, 0.22), drips=None, ragged=0):
    """The top ends along its own dark joint, somewhere in the rows `foot` under the walk line, and throws a
    short shadow on the wall. `drips` keeps what hangs lower: a mask of the run's own pixels."""
    out = run.copy()
    top = out[LIP:]
    wanted, pull = wavering(run.shape[1], foot, ragged)
    way = way_down(top.transpose(1, 0, 2)[..., :3], *foot, wanted=wanted, pull=pull)
    rows = np.arange(CELL)[:, None]
    keep = rows <= way[None]
    if drips is not None:
        keep |= drips

    top[~keep] = 0
    line = rows == way[None]
    top[line, :3] = OUTLINE
    top[line, 3] = 255

    below = np.full(run.shape[1], -1)
    for y in range(CELL):
        below = np.where(top[y, :, 3] > 200, y, below)
        for step, alpha in enumerate(shadow, 1):
            here = (below == y - step) & (top[y, :, 3] == 0)
            top[y, here] = [*SHADE * 0.7, 255 * alpha]

    return out


def squeezed(top, rows):
    """A thing made lower by leaving out rows of its plain middle."""
    drop = len(top) - rows
    middle = (len(top) - drop) // 2 + 1

    return np.concatenate([top[:middle], top[middle + drop:]])


def ledges(top, foot, tall):
    """A whole ledge `tall` rows high: the coping over the broken foot of the wall."""
    height = np.flatnonzero((top[..., 3] > 200).any(axis=1)).max() + 1
    coping = squeezed(top[:height], min(height, tall - 1)) if height > tall - 1 else top[:tall]
    out = np.zeros((tall, top.shape[1], 4))
    out[:] = foot[-tall:]
    out[:len(coping)] = over(out[:len(coping)], coping)

    return out
