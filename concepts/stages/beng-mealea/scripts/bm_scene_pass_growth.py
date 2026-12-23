"""What grows right before the eye at the foot of the gallery, near enough to be nothing but a dark shape with the
light along one side of it: a fern, a clump of broad leaves, and a root that has let moss settle on it. Each is
whole: no pixel in it is seen through."""
import numpy as np

from bm_kit_matter import noise
from bm_props_lines import grow
from bm_props_matter import blank

DARK, BODY, RIM = 0.02, 0.2, 0.68


def along(points, steps):
    """A smooth way through three points: (x, y) for each step, and which way it goes there."""
    share = np.linspace(0, 1, steps)[:, None]
    first, middle, last = (np.array(point, float) for point in points)
    spots = (1 - share) ** 2 * first + 2 * share * (1 - share) * middle + share ** 2 * last
    going = 2 * (1 - share) * (middle - first) + 2 * share * (last - middle)

    return spots, going / np.linalg.norm(going, axis=1, keepdims=True)


def put(out, x, y, light, ink='leaf'):
    if 0 <= x < out.width and 0 <= y < out.height:
        out.light[y, x], out.ink[y, x] = light, ink


def whole(mask):
    """The mask without the chinks that rounding leaves in it."""
    beside = sum(np.roll(mask, step, (0, 1)).astype(int) for step in ((1, 0), (-1, 0), (0, 1), (0, -1)))

    return mask | (beside >= 3)


def shaded(out, blade, upper, rib):
    """A blade laid over what is drawn: its upper half paler, the light along its upper edge, its rib."""
    blade, upper = whole(blade), whole(upper)
    edge = blade & ~np.roll(blade, 1, 0) & upper
    for part, light in ((blade, DARK), (blade & upper, BODY), (edge, RIM), (blade & rib, 0.42)):
        out.light[part], out.ink[part] = light, 'leaf'


def frond(out, points, wide, seed):
    """One frond: a blade cut into leaflets that touch at the rib, its upper edge in the light."""
    def mark(mask, x, y):
        if 0 <= round(x) < out.width and 0 <= round(y) < out.height:
            mask[round(y), round(x)] = True

    spots, going = along(points, 160)
    blade, upper, rib = (np.zeros(out.light.shape, bool) for _ in range(3))
    for i, ((x, y), (across, down)) in enumerate(zip(spots, going)):
        # widest a third of the way up, and a notch between every two leaflets
        half = wide * np.sin(np.pi * min(1, 0.16 + i / len(spots) * 0.88)) ** 0.8
        half *= 1 if (i + seed) % 13 < 9 else 0.5
        mark(rib, x, y)
        for side in (1, -1):
            for step in np.arange(0, half, 0.4):
                # leaflets lean toward the tip
                spot = x - down * step * side + across * step * 0.5, y + across * step * side + down * step * 0.5
                mark(blade, *spot)
                if side * across < 0:
                    mark(upper, *spot)

    shaded(out, blade, upper, rib)


def fern():
    out = blank(64, 44)
    for i, (points, wide) in enumerate((
        (((30, 46), (12, 14), (2, 34)), 5), (((32, 46), (54, 12), (62, 32)), 5), (((30, 46), (20, 4), (8, 12)), 5),
        (((32, 46), (46, 2), (56, 14)), 5), (((31, 46), (28, 14), (32, 2)), 4.6),
    )):
        frond(out, points, wide, i * 3)

    return out


def broad(out, base, tip, wide):
    """One arum leaf on its stalk: a heart that hangs by its notch, a pale rib down it, one half in the light."""
    (x0, y0), (x1, y1) = base, tip
    for y in range(y1, min(y0, out.height)):
        x = round(x1 + (x0 - x1) * ((y - y1) / (y0 - y1)) ** 1.6)
        put(out, x, y, 0.42)
        put(out, x + 1, y, DARK)

    lean, long = 1 if x1 > x0 else -1, round(wide * 1.7)
    for row in range(-3, long):
        share = (row + 3) / (long + 3)
        half = wide * (np.sqrt(share * 4) if share < 0.25 else (1 - share) ** 0.75 * 1.24)
        middle = x1 + lean * row * 0.45
        left, right = round(middle - half), round(middle + half)
        for x in range(left, right + 1):
            # the notch where the stalk holds it
            if row >= -1 or abs(x - x1) > 1.5:
                put(out, x, round(y1 + row), RIM if x == left or row == -3 else BODY + 0.1 if x < middle else DARK + 0.08)

        if 0 <= row < long - 2:
            put(out, round(middle), round(y1 + row), 0.5)


def clump():
    out = blank(66, 46)
    for base, tip, wide in (((34, 48), (52, 16), 8), ((30, 48), (12, 20), 8), ((33, 48), (40, 6), 9), ((30, 48), (24, 9), 7), ((32, 48), (33, 25), 8)):
        broad(out, base, tip, wide)

    return out


def mossy_root():
    """Roots that have run over the edge of the paving, low as they lie, one of them a bed of moss by now."""
    out = blank(100, 30)
    for points, thick, seed in (
        (((14, 30), (34, 13), (56, 18), (78, 29)), (5, 2), 7), (((50, 19), (66, 9), (82, 13), (96, 29)), (4, 1), 9),
        (((0, 29), (18, 17), (42, 20), (66, 12), (99, 27)), (8, 3), 3),
    ):
        grow(out, points, thick, seed, press=False, base=0.36)

    solid = ~np.isnan(out.light)
    depth = np.where(solid, np.cumsum(solid, 0), 0)
    thick = 1.6 + 1.9 * noise((112, 16), (13, 16), 5)[0][:100]
    moss = solid & (depth <= thick[None])
    out.ink[moss] = 'leaf'
    out.light[moss] = np.where(depth == 1, RIM, 0.36)[moss]

    return out
