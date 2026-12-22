"""What the Lion Terrace's zone builder changed in its scenery (sp_layers_east_terrace.py calls these):
the tones of its clouds (drawn in sp_zone_terrace_clouds.py), pale grey-blue in their shade, never dark teal;
the far fig's trunk standing clear of the tower behind it, its aerial roots in curving bunches rather than a row of
drips; the sanctuary's door and windows given depth, a lamp deep in the door; its darks turned from indigo to slate; and
the shade of its cornice laid on the wall behind the gateway's lintel, so the pale lintel stands clear in front of it.
"""
import numpy as np
from scipy import ndimage

from sp_lions_shades import slated

# the pale grey-blue of its shade up to its lit top, dark enough that the zone's sun laid over them leaves
# every step to be seen; the afternoon's, after the fight, has more gold laid over it
CUMULUS = [(168, 191, 208), (194, 210, 220), (218, 224, 222), (235, 231, 217)]
EVENING = [(162, 180, 192), (186, 196, 195), (206, 206, 188), (222, 211, 181)]
# the hole's back in teal shade, warmer and lighter toward a lamp on its floor
DEEP = [(30, 46, 58), (46, 62, 72), (78, 70, 64), (128, 90, 64), (188, 132, 84)]
JAMB_SHADE, JAMB_LIT, SILL = (64, 88, 98), (168, 150, 126), (226, 204, 168)
LAMP = [(255, 236, 180), (240, 176, 96)]
MOTE = (236, 214, 170)
# the rows over the gateway's lintel, from the cornice down, and how much of the slate shade lies on each
LINTEL, UNDER_CORNICE = (145, 236), [(88, 0.4), (89, 0.55), (90, 0.55), (91, 0.72), (92, 0.72), (93, 0.72)]
SHADE = (40, 62, 74)
ROOT = [(196, 206, 196), (150, 166, 160), (112, 128, 128)]


def shaded_tower(values, box):
    """the brick tower behind the far fig, in the shade of its crown, so the pale trunk stands out"""
    left, top, right, bottom = box
    part = values[top:bottom, left:right].astype(float)
    warm = (part[..., 3] > 0) & (part[..., 0] > part[..., 2] + 18)
    part[warm, :3] = part[warm, :3] * (0.62, 0.66, 0.78) + (6, 10, 18)
    values[top:bottom, left:right] = np.clip(part, 0, 255).astype(np.uint8)


def pruned(values, box):
    """the fig's drips: strands one or two wide hanging alone under its crown, open sky either side"""
    left, top, right, bottom = box
    alpha = values[..., 3] > 0
    for y in range(top, bottom):
        x = left
        while x < right:
            if not alpha[y, x]:
                x += 1
                continue

            end = x
            while alpha[y, end + 1]:
                end += 1

            if end - x < 2:
                values[y, x:end + 1, 3] = 0

            x = end + 1


def roots(values, bunches):
    """bunches of aerial roots from the crown's underside, curving in toward the trunk"""
    for x0, y0, length, lean in bunches:
        for strand, (dx, extra) in enumerate(((0, 0), (2, 5), (4, -3))):
            for step in range(length + extra):
                bend = lean * (step / (length + extra)) ** 2 * 6
                x, y = round(x0 + dx + bend), y0 + step
                tone = ROOT[0] if strand == 0 and step % 5 else ROOT[1 if strand < 2 else 2]
                values[y, x] = (*tone, 255)


def depth(values, boxes):
    """each dark hole of a tower, found in its box (the first is the door): its back in teal shade,
    warmer toward its floor, a lit inner jamb on its right, its sill in the sun, and in the door a
    lamp burning low with motes in its light"""
    for index, (left, top, right, bottom) in enumerate(boxes):
        part = values[top:bottom, left:right]
        light = part[..., :3].astype(float) @ np.array([0.3, 0.59, 0.11])
        holes, count = ndimage.label((part[..., 3] > 0) & (light < 72))
        if not count:
            continue

        sizes = ndimage.sum(np.ones_like(light), holes, range(1, count + 1))
        fill(part, holes == 1 + int(np.argmax(sizes)), index == 0)


def shaded_wall(values):
    left, right = LINTEL
    for row, share in UNDER_CORNICE:
        part = values[row, left:right]
        solid = part[:, 3] > 0
        part[solid, :3] = np.rint(part[solid, :3] * (1 - share) + np.array(SHADE) * share)


def without_indigo(values):
    tones, at = np.unique(values[..., :3].reshape(-1, 3), axis=0, return_inverse=True)
    values[..., :3] = slated(tones)[at.reshape(-1)].reshape(values.shape[0], values.shape[1], 3)


def fill(part, hole, lamp):
    """teal shade at the hole's back, warming round a glow low in it; jambs and sill as the sun has them"""
    ys, xs = np.nonzero(hole)
    top, bottom, middle = ys.min(), ys.max(), (xs.min() + xs.max()) // 2
    glow = (middle, bottom - (bottom - top) // 3 if lamp else bottom)
    reach = max(4, (bottom - top) * (0.55 if lamp else 0.35))
    for y, x in zip(ys, xs):
        near = 1 - np.hypot((x - glow[0]) * 1.6, y - glow[1]) / reach
        step = int(np.clip(near * 5, 0, 4 if lamp else 2))
        part[y, x, :3] = DEEP[step]
        if not hole[y, x - 1]:
            part[y, x, :3] = JAMB_SHADE
        elif x + 1 < hole.shape[1] and not hole[y, x + 1]:
            part[y, x, :3] = JAMB_LIT

    for x in range(xs.min(), xs.max() + 1):
        if bottom + 1 < part.shape[0] and part[bottom + 1, x, 3]:
            part[bottom + 1, x, :3] = SILL

    if lamp:
        x, y = glow
        part[y - 1, x, :3] = LAMP[0]
        part[y, x - 1:x + 2, :3] = LAMP[1]
        part[y - 2:y + 1, x, :3] = (LAMP[1], LAMP[0], LAMP[1])
        for dy, dx in ((-9, -2), (-14, 1), (-6, 2), (-12, -3)):
            if hole[max(0, y + dy), x + dx]:
                part[y + dy, x + dx, :3] = MOTE
