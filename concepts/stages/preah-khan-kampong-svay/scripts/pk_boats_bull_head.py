"""The bull's head, on its own clock: twenty frames of a slow nod with the trunk swinging and one flap of the
ear, and eight in which he lifts the trunk to call.
"""
import numpy as np

from pk_boats_bull_parts import SHIFT
from pk_boats_lib import blank, landed, lightness, over, ringed, skin_of

SWAY = 20
LIFT = 8
NOD = (0, 0, 0, 1, 1, 2, 2, 2, 1, 1, 0, 0, 0, 1, 1, 2, 2, 1, 1, 0)
# how much of the ear's width shows as it swings out from his neck and back
EAR = {4: 0.94, 5: 0.86, 6: 0.8, 7: 0.84, 8: 0.92, 9: 0.98}
HINGE = 175
# the middle line of the hanging trunk as painted, root to tip
HANGS = [(208, 72), (211, 84), (212, 96), (212, 108), (213, 120), (211, 130), (205, 136), (199, 133)]
# its headings when it is up: 0 is down, 90 ahead, 180 up. It leaves his face as it hangs, so its root is one skin with it
UP = [16, 62, 98, 132, 160, 172, 150, 104]
TURN = 9
NECK = (166, 62)
# the wrinkle the trunk is parted from his face at, its lower end at the mouth, and the glint in his eye
PART = (72, 204)
GLINT = (194, 56)


def ear_swung(ear, width):
    def place(x, y):
        hinge = HINGE + SHIFT[0]
        return hinge + (x - hinge) * width, y

    return landed(ear, place) if width != 1 else ear


def trunk_swung(trunk, swing):
    def place(x, y):
        down = np.clip((y - SHIFT[1] - 74) / 62, 0, 1.1)
        return x + swing * down**1.6, y - abs(swing) * 0.1 * down

    return landed(trunk, place)


def swaying(parts, frame):
    out = blank(parts['head'].shape[1], parts['head'].shape[0])
    turn = 2 * np.pi * frame / SWAY
    nod = NOD[frame]
    over(out, trunk_swung(parts['trunk'], 7 * np.sin(turn) + 1), 0, nod)
    for name in ('head', 'tusk'):
        over(out, parts[name], 0, nod)
    over(out, ear_swung(parts['ear'], EAR.get(frame, 1)), 0, nod)

    return out


def dense(points, count=240):
    points = np.array(points, float)
    lengths = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(points, axis=0).T))])
    at = np.linspace(0, lengths[-1], count)
    line = np.stack([np.interp(at, lengths, points[:, i]) for i in (0, 1)], 1)
    for _ in range(12):
        line[1:-1] = (line[:-2] + line[1:-1] * 2 + line[2:]) / 4

    return line, at


def headings(line):
    step = np.gradient(line, axis=0)

    return np.unwrap(np.arctan2(step[:, 0], step[:, 1]))


def lifted_line(share):
    """The trunk's line on its way up: its root turns first and its tip comes after, like a rope."""
    line, at = dense(HANGS)
    rest = headings(line)
    up = np.radians(np.interp(at / at[-1], np.linspace(0, 1, len(UP)), UP))
    along = at / at[-1]
    part = np.clip(share * 1.5 - along * 0.5, 0, 1)
    part = part * part * (3 - 2 * part)
    heading = rest * (1 - part) + up * part
    step = at[1] - at[0]
    moved = np.stack([np.sin(heading), np.cos(heading)], 1) * step

    return line, line[0] + np.cumsum(moved, 0) - moved[0], rest, heading


def trunk_lifted(trunk, share):
    line, target, rest, heading = lifted_line(share)

    return relit(trunk_bent(trunk, line, target, heading - rest), target, share)


def trunk_bent(trunk, line, target, turns):
    """The trunk's skin moved from its painted middle line onto another, `turns` how far each spot of it turns."""
    origin = np.array(SHIFT)

    def place(x, y):
        spots = np.stack([x, y], 1) - origin
        near = nearest(spots, line)
        turn = turns[near]
        off = spots - line[near]
        to_x = target[near, 0] + off[:, 0] * np.cos(turn) + off[:, 1] * np.sin(turn)
        to_y = target[near, 1] - off[:, 0] * np.sin(turn) + off[:, 1] * np.cos(turn)

        return to_x + origin[0], to_y + origin[1]

    return smoothed(landed(rooted(trunk), place))


def rooted(trunk):
    """The trunk's skin from the wrinkle on, without the cheek beside it."""
    rows, columns = np.mgrid[:trunk.shape[0], :trunk.shape[1]] - np.array(SHIFT[::-1])[:, None, None]
    out = skin_of(trunk)
    # crumbs of the tusk that lay over it
    out[lightness(out) > 172] = 0
    out[(rows < PART[0] - 5) | ((columns < PART[1]) & (rows < PART[0] + 7))] = 0

    return out


def face_of(head):
    """His face without the trunk below the wrinkle."""
    rows, columns = np.mgrid[:head.shape[0], :head.shape[1]] - np.array(SHIFT[::-1])[:, None, None]
    out = skin_of(head)
    out[(rows >= PART[0]) & (columns >= PART[1])] = 0

    return out


def nearest(spots, line):
    near = np.empty(len(spots), int)
    for i in range(0, len(spots), 4000):
        near[i:i + 4000] = ((spots[i:i + 4000, None] - line[None]) ** 2).sum(-1).argmin(1)

    return near


def smoothed(image):
    """Teeth left on the edge by the bend, one pixel out or in, taken off or filled."""
    for _ in range(2):
        solid = image[..., 3] > 0
        padded = np.pad(solid, 1).astype(int)
        around = sum(padded[1 + j:padded.shape[0] - 1 + j, 1 + i:padded.shape[1] - 1 + i]
                     for j in (-1, 0, 1) for i in (-1, 0, 1) if i or j)
        for y, x in zip(*np.nonzero(~solid & (around >= 5))):
            image[y, x] = max((image[y + j, x + i] for j in (-1, 0, 1) for i in (-1, 0, 1)), key=lambda c: (c[3], c[:3].sum()))
        image[solid & (around <= 3)] = 0

    return image


def relit(image, target, share):
    """Once it is up, the sun is on the trunk's other side: lit by where each pixel now faces."""
    ys, xs = np.nonzero(image[..., 3])
    spots = np.stack([xs, ys], 1) - np.array(SHIFT) + 0.5
    off = spots - target[nearest(spots, target)]
    facing = np.clip((off[:, 0] * 0.85 - off[:, 1] * 0.4) / 7, -1, 1)
    gain = 1 + share * (0.1 + 0.34 * facing)
    warm = np.stack([gain * 1.02, gain, 1 + (gain - 1) * 0.7], 1)
    image[ys, xs, :3] = np.clip(image[ys, xs, :3] * warm, 0, 255)

    return image


def turned(image, degrees):
    angle = np.radians(degrees)
    middle = np.array(NECK) + SHIFT

    def place(x, y):
        x, y = x - middle[0], y - middle[1]
        return middle[0] + x * np.cos(angle) + y * np.sin(angle), middle[1] - x * np.sin(angle) + y * np.cos(angle)

    return landed(image, place)


def lifting(parts, step):
    share = (step + 1) / LIFT
    rows, columns = np.mgrid[:parts['head'].shape[0], :parts['head'].shape[1]] - np.array(SHIFT[::-1])[:, None, None]
    out = turned(parts['head'], TURN * share)
    face = ringed(turned(face_of(parts['head']), TURN * share))
    # his brow and his mouth end in air, his neck does not
    out[columns > 186] = face[columns > 186]
    trunk = turned(trunk_lifted(parts['trunk'], share), TURN * share)
    edge = ringed(trunk.copy())
    at_root = (rows < PART[0] - 4) & (columns < PART[1] + 12)
    edge[at_root] = trunk[at_root]
    over(out, edge)
    over(out, ringed(turned(skin_of(parts['tusk']), TURN * share)))
    over(out, turned(ear_swung(parts['ear'], 1 - 0.16 * share), TURN * share))
    x, y = turned_to(GLINT, TURN * share)
    out[y, x] = parts['head'][SHIFT[1] + GLINT[1], SHIFT[0] + GLINT[0]]

    return out


def turned_to(spot, degrees):
    """Where a spot of his face, in the picture's px, is on the canvas once his head has turned."""
    angle = np.radians(degrees)
    x, y = np.array(spot) - np.array(NECK)

    return round(NECK[0] + x * np.cos(angle) + y * np.sin(angle) + SHIFT[0]), round(NECK[1] - x * np.sin(angle) + y * np.cos(angle) + SHIFT[1])


def lifted_tip(step):
    """Where the end of the trunk is, on the canvas."""
    share = (step + 1) / LIFT

    return turned_to(lifted_line(share)[1][-1], TURN * share)
