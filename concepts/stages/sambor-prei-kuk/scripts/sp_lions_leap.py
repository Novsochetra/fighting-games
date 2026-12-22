"""The lion in the air: the painted leap, bent on five bones so it climbs, stretches and comes down
instead of sliding by as one still picture. The Watcher leaps in the same painting with its lichen
turned to bare stone and moss laid along its back."""
import numpy as np

from sp_lions_faces import with_eyes
from sp_lions_paint import CLEAR, lab
from sp_lions_parts import PAD, closed, inside, padded
from sp_lions_tidy import tidied
from sp_lions_warp import CELL, bent, laid_over, shift, smooth, turn

FEET = (128, 156)
MIDDLE = 86
JOINTS = {'trunk': (86, 42), 'hind': (50, 44), 'arm': (113, 52), 'head': (106, 36), 'tail': (58, 22)}
CUTS = {
    'tail': [(20, 13), (50, 13), (59, 20), (59, 22), (54, 24), (46, 25), (40, 26), (38, 28), (37, 31), (35, 33),
             (33, 34), (32.5, 41), (20, 41)],
    # along the lit edge of the arm, pixel by pixel: the beard lies right on it
    'arm': [(104, 41), (121, 41), (122, 47), (123, 47), (123, 46), (132, 46), (132, 47), (135, 47), (135, 48), (139, 48),
            (139, 49), (142, 49), (142, 50), (147, 50), (147, 51), (150, 51), (150, 52), (153, 52), (153, 51), (154, 51),
            (154, 50), (159, 50), (159, 48), (174, 48), (174, 62), (166, 70), (112, 71), (101, 64), (101, 52)],
}
ARMPIT = [(94, 38), (122, 38), (120, 50), (118, 62), (108, 68), (96, 66)]
RUMP = [(42, 26), (62, 20), (62, 30), (46, 32)]
LEAP = [
    {'trunk': -13, 'hind': -2, 'arm': -5, 'head': 5, 'tail': -8},
    {'trunk': -6, 'hind': 3, 'arm': -7, 'head': 1, 'tail': 0},
    {'trunk': 2, 'hind': 7, 'arm': -1, 'head': -3, 'tail': 10},
    {'trunk': 11, 'hind': 10, 'arm': 9, 'head': -8, 'tail': 18},
]
# straight down off the lintel, paws first
DROP = [
    {'trunk': 6, 'hind': 5, 'arm': 0, 'head': -4, 'tail': 10},
    {'trunk': 16, 'hind': 9, 'arm': 9, 'head': -10, 'tail': 20},
    {'trunk': 24, 'hind': 12, 'arm': 14, 'head': -14, 'tail': 26},
]


def leap_parts(picture):
    whole = padded(picture)
    parts = {name: np.where(inside(outline, whole.shape), whole, CLEAR) for name, outline in CUTS.items()}
    taken = (parts['tail'] != CLEAR) | (parts['arm'] != CLEAR)
    body = np.where(taken, CLEAR, whole)
    parts['body'] = closed(closed(body, inside(ARMPIT, whole.shape)), inside(RUMP, whole.shape) & (whole != CLEAR))

    return parts


def bones_of(pose):
    at = {name: np.asarray(joint, float) + PAD for name, joint in JOINTS.items()}
    trunk = shift(FEET[0] - PAD - MIDDLE, 0) @ turn(pose['trunk'], at['trunk'])

    return {'trunk': trunk, **{name: trunk @ turn(pose[name], at[name]) for name in ('hind', 'arm', 'head', 'tail')}}


def on_body(bones):
    def weights(x, y):
        hind = smooth(-x, -64 - PAD, -36 - PAD)
        head = smooth(x, 98 + PAD, 126 + PAD) * (1 - smooth(y, 46 + PAD, 58 + PAD))

        return [(bones['hind'], hind), (bones['head'], head), (bones['trunk'], 1 - hind - head)]

    return weights


def from_joint(bones, name, reach):
    """The part turns more and more from where it meets the trunk."""
    root = JOINTS[name][0] + PAD

    def weights(x, _y):
        own = smooth((x - root) * np.sign(reach), 0, abs(reach))

        return [(bones[name], own), (bones['trunk'], 1 - own)]

    return weights


def landed(frame):
    """A frame off the ground is drawn on the feet line too: the leap itself carries the lion."""
    rows = np.flatnonzero((frame != CLEAR).any(1))

    return np.roll(frame, FEET[1] - rows[-1], 0)


def leap_frame(parts, pose, palette):
    bones = bones_of(pose)
    body = with_eyes(parts['body'], 'pounce', 'lit', palette=palette, pad=PAD)

    return landed(tidied(laid_over(
        bent(parts['tail'], from_joint(bones, 'tail', -14), CELL),
        bent(body, on_body(bones), CELL),
        bent(parts['arm'], from_joint(bones, 'arm', 14), CELL),
    )))


def is_lichen(rgb):
    """The oranges of the Roarer's lichen, its pale gold edges with them."""
    value = lab(rgb)
    strong = np.hypot(value[..., 1], value[..., 2])

    return (strong > 34) & (value[..., 1] > 4)


def mossed(picture, stone, moss):
    """The Roarer's leap as the Watcher's: every lichen colour becomes the Watcher's stone, or its
    moss where the lichen lay on the back and under the arm. Orange is darker than bare stone, so
    its lights are drawn out to the stone's own. The navy under the belly takes the stone's own dark,
    or it would come out mauve."""
    rgb, solid = picture
    painted = lab(rgb)[..., 0]
    light = np.interp(painted, (12, 40, 62, 82), (12, 44, 78, 96))
    lichen = solid & is_lichen(rgb)
    rows, columns = np.indices(solid.shape)
    back = (columns < 96) & (rows < 60) | (columns > 100) & (rows > 52)
    out = rgb.copy()
    for mask, ramp in ((lichen & ~back, stone), (lichen & back, moss)):
        ladder = lab(np.asarray(ramp))[:, 0]
        out[mask] = np.asarray(ramp)[np.abs(light[mask][:, None] - ladder).argmin(1)]

    navy = (painted > 8) & (painted < 24) & (rgb[..., 2] > rgb[..., 0] + 15)
    out[solid & navy] = stone[0]

    return out, solid
