"""What tells of a great block that it was cut for a wall and fell: the moulded band along an edge, the row of
wedge marks it was split along, a corner broken off in facets, a bed of lotus petals. All of it lies along the
block's own bed, whatever its angle.

Nothing here is a hole: two dark spots level on a pale block are eyes, and no stone of a haunted court has any."""
import numpy as np

from bm_kit_heap_light import patchy

# how a moulding changes the face, row by row from its lower side up
MOULDED = (-1.1, 0.8, 0.5, 0, 0, -1.0, 0.9, 0.6, -1.2, 0.5)
# one petal, eight pixels with the dark beside it: lit down its left side, its tip in a point. The tips of a
# second row fill the hollows between two, so no dark lies there: light shapes on dark would be teeth
PETAL = ('23333222', '24433222', '24433232', '24433232', '24433232', '24433221', '22443212', '32243123', '33224233', '33322333')
BAR, IN_ROW = ('4', '3', '1'), 5


def moulded(out, field, mine, first):
    """A band along the block, `first` pixels up from its bed."""
    up = np.floor(field.into - first).astype(int)
    for row, change in enumerate(MOULDED):
        out[mine & (up == row) & (field.deep > 1)] += change


def split(out, field, mine, spot, apart=5):
    """The marks of the wedges a block was split with: short cuts side by side, down from its upper side, the
    light on the right lip of each."""
    along, count = spot
    top = field.into[mine].max()
    for i, at in enumerate(along + np.arange(count) * apart):
        near = mine & (field.into < top - 0.8) & (field.into > top - 4.6 + (i % 3 == 1))
        out[near & (np.floor(field.along) == at)] = 0.6
        out[near & (np.floor(field.along) == at + 1)] += 0.8


def broken(out, field, mine, corner, reach):
    """A corner gone: two or three flat facets, each its own tone, a sharp line where they start."""
    ends = field.along[mine].max(), field.into[mine].max()
    along = field.along if 'l' in corner else ends[0] - field.along
    into = field.into if 'b' in corner else ends[1] - field.into
    off = along / reach[0] + into / reach[1] + patchy(field.size, (4, 3), 77) * 0.05
    gone = mine & (off < 1)
    lit = 't' in corner or 'l' in corner
    slant = along / reach[0] - into / reach[1]
    tones = (4.2, 3.1, 1.4) if lit else (2.3, 1.2, 0.7)
    out[gone] = np.select([slant[gone] < -0.25, slant[gone] < 0.3], tones[:2], tones[2])
    out[mine & (off >= 1) & (off < 1 + 1.3 / min(reach))] = 4.4 if lit else 3.4
    out[gone & (field.deep < 1.1)] = 1.0


def grained(out, field, mine, seed):
    """Weathered sandstone: patches a step lighter or darker, ragged and never ruled."""
    grain = patchy(field.size, (7, 4), seed) + patchy(field.size, (2.6, 2), seed + 1) * 0.45
    out[mine & (field.deep > 1.5)] += (np.where(grain > 0.7, 0.8, 0) - np.where(grain < -0.72, 0.8, 0))[mine & (field.deep > 1.5)]


def dressed(tones, field, looks, seed):
    """`looks` by a stone's place in the field: where its `band` runs, where its row of wedge marks (`split`)
    starts and how many they are, which `corner` is off and how far."""
    out = tones.copy()
    for name, look in looks.items():
        mine = field.labels == name
        grained(out, field, mine, seed + name)
        if 'band' in look:
            moulded(out, field, mine, look['band'])

        if 'split' in look:
            split(out, field, mine, look['split'])

        if 'corner' in look:
            broken(out, field, mine, *look['corner'])

    return out


def carved(tones, field, places):
    """The petals and the moulding over them, on the stones named, each with its angle: stamped a column at a
    time, a little lower than the last as the block tilts, so they keep whole pixels."""
    wide = len(PETAL[0]) * IN_ROW
    art = np.array([*(list(row * wide) for row in BAR), *(list(row * IN_ROW) for row in PETAL)], float)
    out = tones.copy()
    for name, (column, row, angle) in places.items():
        slope = np.tan(np.radians(angle))
        mine = (field.labels == name) & (field.deep > 1.4)
        for i in range(wide):
            across = i - wide // 2
            top = row + round(across * slope - len(art) / 2 + 1)
            rows, at = np.arange(top, top + len(art)) % len(out), (column + across) % out.shape[1]
            inside = mine[rows, at]
            out[rows[inside], at] = art[inside, i]

    return out
