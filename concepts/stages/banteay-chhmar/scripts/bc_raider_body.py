"""Sets a puppet's parts down for one pose: trunk, legs that reach their feet, arms that reach
their hands."""
from dataclasses import dataclass, replace

import numpy as np

from bc_raider_rig import blank, joint, spot


@dataclass
class Pose:
    """All in the painting's pixels, `x` ahead of the spot between the feet and `up` over the
    floor. A foot is (x, up, turn), its ankle's spot measured from the floor under the sole."""

    hip: tuple = (0, 112)
    lean: float = 0
    nod: float = 0
    near_foot: tuple = (34, 0, 0)
    far_foot: tuple = (-38, 0, 0)
    near_hand: tuple = (-30, 140)
    far_hand: tuple = (80, 150)
    elbows: tuple = (-1, -1)
    breath: float = 0
    # where the thing he holds lies: (x, up, degrees clockwise from ahead)
    tool: tuple = None
    # ticks of a blur drawn behind the tool as it swings, or None
    smear: tuple = None
    # hands and tool are there, or the hands are empty
    held: bool = True
    # the crate bearer's: where his crate's middle lies (x, up, degrees), the hook's angle in his
    # near hand (or (x, up, angle) hung elsewhere), and a sack in that hand
    crate: tuple = None
    hook: tuple = None
    sack: bool = False

    def but(self, **changes):
        return replace(self, **changes)


def turned_by(offset, degrees):
    radians = np.radians(degrees)
    cos, sin = np.cos(radians), np.sin(radians)

    return (offset[0] * cos - offset[1] * sin, offset[0] * sin + offset[1] * cos)


def on_trunk(parts, pose, name):
    """Where a point of the trunk lies in this pose, on the canvas."""
    hip = spot(*pose.hip)
    offset = turned_by(parts[name], pose.lean)
    down = pose.breath if name != 'hip' else 0

    return (hip[0] + offset[0], hip[1] + offset[1] + down)


def reached(hip, ankle, longest):
    """A foot too far to reach comes in along the floor, never up off it."""
    down = ankle[1] - hip[1]
    across = float(np.sqrt(max(longest**2 - down**2, 0)))

    return (float(np.clip(ankle[0], hip[0] - across, hip[0] + across)), ankle[1])


def leg(canvas, parts, pose, side):
    prefix = '' if side == 'near' else 'far_'
    foot = pose.near_foot if side == 'near' else pose.far_foot
    hip = spot(pose.hip[0] + (8 if side == 'near' else -8), pose.hip[1])
    ankle_height = parts['ankle']
    ankle = spot(foot[0], foot[1] + ankle_height)
    thigh, shin = parts[f'{prefix}thigh'], parts[f'{prefix}shin']
    ankle = reached(hip, ankle, (thigh.length + shin.length) * 0.995)
    upper, lower = joint(hip, ankle, thigh.length, shin.length, 1)
    knee = thigh.aim(canvas, hip, upper)
    end = shin.aim(canvas, knee, lower)
    parts[f'{prefix}foot'].put(canvas, end, foot[2])


def arm(canvas, parts, pose, side):
    near = side == 'near'
    prefix = '' if near else 'far_'
    shoulder = on_trunk(parts, pose, f'{side}_shoulder')
    hand = spot(*(pose.near_hand if near else pose.far_hand))
    upper, fore = parts[f'{prefix}upper'], parts[f'{prefix}fore']
    first, second = joint(shoulder, hand, upper.length, fore.length, pose.elbows[0 if near else 1])
    elbow = upper.aim(canvas, shoulder, first)

    return lambda: fore.aim(canvas, elbow, second)


def trunk(canvas, parts, pose):
    hip = spot(*pose.hip)
    parts['torso'].put(canvas, (hip[0], hip[1] + pose.breath * 0.5), pose.lean)
    parts['head'].put(canvas, on_trunk(parts, pose, 'neck'), pose.nod)


def frame(parts, pose, tool, behind=None):
    """The pose as layers, back to front: canvases of the puppet, and between his body and his near
    arm whatever `tool(pose)` draws straight onto the frame."""
    body = blank()
    under = behind(pose) if behind else []
    far = arm(body, parts, pose, 'far')
    far()
    leg(body, parts, pose, 'far')
    leg(body, parts, pose, 'near')
    trunk(body, parts, pose)
    front = blank()
    near = arm(front, parts, pose, 'near')
    near()

    return [*under, np.asarray(body), *tool(pose), np.asarray(front)]
