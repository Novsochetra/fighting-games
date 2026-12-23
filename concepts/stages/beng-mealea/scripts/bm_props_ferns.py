"""Ferns drawn frond by frond out of one low crown: each arches out and droops at its tip, its leaflets set
apart along it, so a clump is wider than it is tall and never a fir tree."""
import numpy as np

from bm_props_matter import blank, lay

# how big, where the crown is, and its fronds, the ones behind first: which way each leaves the crown
# (degrees, 90 is up), how long, how far it has turned down at its tip, its longest leaflet, how light
CLUMPS = {
    'wall': ((38, 21), (18, 18), [
        (82, 15, 50, 3, 0.14), (170, 13, 26, 2, 0.2), (10, 14, 26, 2, 0.2), (28, 18, 46, 3, 0.3),
        (54, 20, 62, 3.4, 0.42), (148, 18, 60, 3.4, 0.5), (114, 20, 72, 3.4, 0.62),
    ]),
    'seam': ((33, 24), (12, 21), [
        (104, 14, 30, 3, 0.14), (12, 15, 30, 2, 0.2), (164, 11, 26, 2, 0.24), (34, 19, 50, 3.4, 0.34), (58, 22, 62, 3.4, 0.5),
        (132, 14, 66, 3.4, 0.62), (88, 17, 60, 3.4, 0.5),
    ]),
    'dry': ((34, 25), (17, 22), [
        (92, 16, 24, 3, 0.16), (164, 13, 26, 2, 0.24), (14, 14, 26, 2, 0.24), (38, 18, 50, 3, 0.36), (62, 22, 66, 3.4, 0.5),
        (142, 16, 56, 3.4, 0.5), (112, 21, 66, 3.4, 0.62),
    ]),
    'bank': ((40, 27), (22, 24), [
        (76, 16, 30, 3, 0.14), (12, 15, 24, 2, 0.22), (166, 16, 26, 2, 0.24), (36, 18, 44, 3, 0.32), (96, 21, 40, 3.4, 0.4),
        (58, 21, 60, 3.4, 0.48), (146, 20, 54, 3.4, 0.5), (120, 24, 62, 3.4, 0.6),
    ]),
}


def spine(root, way, long, bend):
    """The frond's midrib, a point a pixel: it turns down faster the further out it is."""
    out, (x, y) = [], root
    hand = 1 if np.cos(np.radians(way)) >= 0 else -1
    for step in range(long):
        turned = np.radians(way - hand * bend * (step / long) ** 1.6 * 1.6)
        out.append((x, y, turned))
        x, y = x + np.cos(turned), y - np.sin(turned)

    return out


def dab(out, x, y, light):
    x, y = round(x), round(y)
    if 0 <= x < out.width and 0 <= y < out.height:
        out.light[y, x], out.ink[y, x] = np.clip(light, 0.04, 1), 'leaf'


def leaflet(out, spot, turned, hand, long, light):
    """One leaflet, up, down or level, whichever is nearest: a slanted one beside its slanted rib is a
    chequerboard at this size."""
    way = np.radians(round((np.degrees(turned) + hand * 75) / 90) * 90)
    across, up = round(np.cos(way)), round(np.sin(way))
    lit = 0.1 if up > 0 or (up == 0 and across < 0) else -0.12
    for step in range(1, long + 1):
        dab(out, spot[0] + across * step, spot[1] - up * step, light + lit + 0.12 * (step == long))


def frond(size, root, way, long, bend, reach, light):
    """Leaflets on both sides of the rib, long at a third of the way and one pixel at the tip. What shows
    between two of them is the frond's own shade, so it is whole and only its edge is cut."""
    out = blank(*size)
    points = spine(root, way, long, bend)
    for step, (x, y, turned) in sorted(enumerate(points), key=lambda each: each[0] % 2 == 0):
        share = step / (long - 1)
        most = round(reach * np.interp(share, (0, 0.1, 0.4, 0.8, 1), (0.3, 0.6, 1, 0.62, 0.3)))
        between = step % 2
        for hand in (-1, 1):
            leaflet(out, (x, y), turned, hand, most - 2 if between else most, light + 0.14 * share - 0.2 * between)

    for step, (x, y, _) in enumerate(points):
        dab(out, x, y, light - 0.06 + 0.2 * step / long)

    return out


def shadowing(out, over):
    """What a frond passes in front of goes dark along it, or two of them would be one thicket."""
    solid = np.pad(~np.isnan(over.light), 1)
    near = solid[:-2, 1:-1] | solid[2:, 1:-1] | solid[1:-1, :-2] | solid[1:-1, 2:]
    out.light[near] = np.maximum(0, out.light[near] - 0.26)

    return lay(out, over)


def crowned(out, root):
    """The dark heart the fronds come out of, down to the ground."""
    for y in range(root[1] - 2, out.height):
        half = 2 + (y - root[1] + 2) * 1.3
        for x in range(round(root[0] - half), round(root[0] + half) + 1):
            if 0 <= x < out.width and (np.isnan(out.light[y, x]) or out.light[y, x] < 0.3):
                out.light[y, x], out.ink[y, x] = 0.17 if (x * 2 + y) % 5 == 0 else 0.0, 'leaf'

    return out


def fern(kind, ease=0.0):
    """`ease` takes light off all of it, for a zone whose leaves are gold already."""
    size, root, fronds = CLUMPS[kind]
    out = blank(*size)
    for *each, light in fronds:
        shadowing(out, frond(size, root, *each, light - ease))

    return crowned(out, root)
