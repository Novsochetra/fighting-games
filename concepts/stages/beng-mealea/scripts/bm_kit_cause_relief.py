"""Light on laid stones. A wall is a map of labels, one number a stone; every edge, face, crack and
hole is lit from that map, so a slipped, notched or broken stone is lit as rightly as a whole one."""
import numpy as np

from bm_kit_matter import noise

GAP, AIR = -1, -2
UP, LEFT, DOWN, RIGHT = (1, 0), (1, 1), (-1, 0), (-1, 1)


def moved(labels, way, by=1, wrap=True):
    """The label `by` pixels off on one side of each pixel; past the picture's own edge is air."""
    shift, axis = way
    out = np.roll(labels, shift * by, axis)
    if not wrap:
        edge = [slice(None), slice(None)]
        edge[axis] = slice(0, by) if shift > 0 else slice(-by, None)
        out[tuple(edge)] = AIR

    return out


def rim(labels, way, wrap=True, most=3):
    """How near its own stone's edge a pixel lies on one side: 1 on the edge itself."""
    out = np.full(labels.shape, most + 1)
    for by in range(most, 0, -1):
        out[moved(labels, way, by, wrap) != labels] = by

    return out


def faces(labels, count):
    """Where each pixel lies in its own stone, -1 to 1 across and down. A stone that runs over the
    picture's edge is measured in one piece."""
    height, width = labels.shape
    across, down = np.zeros(labels.shape), np.zeros(labels.shape)
    for one in range(count):
        rows, columns = np.nonzero(labels == one)
        if not len(rows):
            continue

        rows = np.where(rows - rows.min() > height / 2, rows - height, rows)
        columns = np.where(columns - columns.min() > width / 2, columns - width, columns)
        down[labels == one] = middle(rows)
        across[labels == one] = middle(columns)

    return across, down


def middle(places):
    first, last = places.min(), places.max()

    return (places - first + 0.5) / (last - first + 1) * 2 - 1


def lit_edges(labels, spec, wrap):
    """What the light adds along each stone's rim, and where its joints are."""
    up, left, down, right = (rim(labels, way, wrap) for way in (UP, LEFT, DOWN, RIGHT))
    out = np.zeros(labels.shape)
    out += np.where(right == 2, -spec['low'], 0) + np.where(down == 2, -spec['low'], 0)
    out += np.where(up == 2, spec['top'] * 0.4, 0) + np.where(left == 2, spec['left'] * 0.35, 0)
    out = np.where(left == 1, spec['left'], out)
    out = np.where(up == 1, spec['top'], out)
    worn = ((up == 1) & (right <= 2)) | ((left == 1) & (down <= 2))

    return np.where(worn, spec['left'] * 0.2, out), (down == 1) | (right == 1)


def relief(labels, spec, seed, wrap=True):
    """The stones' tones: each its own shade, its face turning from the light to the lower right, a
    bright upper and left rim that is worn here and there, a dark joint on the other two sides."""
    random = np.random.default_rng(seed)
    count = max(1, labels.max() + 1)
    size = labels.shape[::-1]
    owner = np.maximum(labels, 0)
    own = np.clip(random.normal(0, spec.get('own', 0.4), count), -0.8, 0.8)[owner]
    bold = random.uniform(spec.get('faint', 0.5), 1, count)[owner]
    turn = random.uniform(0.5, 1.2, (2, count))[:, owner]
    across, down = faces(labels, count)

    grain = noise((max(size[0], 16), max(size[1], 16)), spec.get('grain', (4, 2.4)), seed + 1)[:size[1], :size[0]]
    fine = random.normal(0, spec.get('fine', 0.16), labels.shape)
    face = spec['base'] + own - (across * turn[0] * 0.8 + down * turn[1]) * spec['round'] * bold
    face = face + grain * spec['rough'] + fine

    rims, joints = lit_edges(labels, spec, wrap)
    wear = noise((max(size[0], 16), max(size[1], 16)), (6, 5), seed + 2)[:size[1], :size[0]]
    tones = face + rims * np.where(rims > 0, bold * (1 + 0.45 * wear), 1)
    tones = np.where(joints, spec['joint'] + (1 - bold) * 0.5 + grain * 0.3, tones)

    return np.where(labels == AIR, np.nan, np.where(labels == GAP, spec['joint'], tones))


def cracked(tones, labels, count, seed, spec):
    """Cracks that wander down through a stone: a dark line, the lip on its right catching light."""
    random = np.random.default_rng(seed)
    out = tones.copy()
    height, width = labels.shape
    spots = np.argwhere((rim(labels, UP) == 1) & (np.minimum(rim(labels, LEFT), rim(labels, RIGHT)) > 3))
    for y, x in spots[random.permutation(len(spots))[:count]]:
        mine, lean = labels[y, x], random.uniform(-0.7, 0.7)
        for step in range(int(random.integers(*spec['long']))):
            row, column = (y + step) % height, round(x) % width
            if labels[row, column] != mine:
                break

            out[row, column] = spec['tone']
            if labels[row, (column + 1) % width] == mine:
                out[row, (column + 1) % width] += spec.get('lip', 0.7)

            x += random.choice((-1, 0, 0, 1)) * 0.8 + lean

    return out


def plugged(tones, dark, deep=6):
    """Fills what stands open between a stone and one hung close under it: the sky never shows through
    the middle of what hangs."""
    out = tones.copy()
    solid = ~np.isnan(tones)
    above = np.logical_or.accumulate(solid, axis=0)
    below = np.zeros_like(solid)
    for by in range(1, deep):
        below[:-by] |= solid[by:]

    out[above & below & ~solid] = dark

    return out
