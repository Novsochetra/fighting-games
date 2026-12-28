"""The Stone Sawyer's frames: he carries his saw in both hands, draws it back along the floor and
sweeps it across, jabs with its end, and lunges after lifting it over his head."""
import numpy as np

import bc_raider_draw as drawn
from bc_raider_body import frame
from bc_raider_cut import picture
from bc_raider_draw import on_frame
from bc_sawyer_moves import ATTACK, HURT, LUNGE, SWEEP, getup, guard_pose, hop, idle, walk
from bc_sawyer_parts import sawyer_parts

# the saw's length between the middles of its two grips, in the game's pixels
LONG = 28.4
STEP = 5.5


def saw(pose):
    x, up, angle = pose.tool
    at = on_frame((x, up), STEP)
    size = (160, 96)
    layers = [drawn.smear(size, at, pose.smear, LONG + 3, 91)] if pose.smear else []

    return [*layers, drawn.saw(size, at, angle, LONG)]


def paintings():
    """The poses painted whole, each with the spot of the picture its feet stand on."""
    pixels = picture('sawyer-fight')

    def cut(left, right, origin):
        only = np.zeros_like(pixels)
        only[:, left:right] = pixels[:, left:right]

        return only, origin

    return {'thrown': cut(1400, 1750, (1560, 527)), 'lying': cut(1755, 2160, (1960, 548))}


def strips():
    parts = sawyer_parts()
    painted = paintings()
    thrown, lying = painted['thrown'], painted['lying']

    def made(pose):
        return frame(parts, pose, saw)

    return {
        'idle': [made(pose) for pose in idle()],
        'walk': [made(pose) for pose in walk()],
        'attack': [made(pose) for pose in ATTACK],
        'hurt': [made(pose) for pose in HURT],
        'ko': [made(HURT[0]), ('painted', thrown, -16), ('painted', thrown, 0),
               ('painted', thrown, 14), ('painted', thrown, 28), ('painted', thrown, 48),
               ('painted', lying, 0, -2), ('painted', lying, 0, 0), ('painted', lying, 0, 0)],
        'sweep': [made(pose) for pose in SWEEP],
        'lunge': [made(pose) for pose in LUNGE],
        'getup': [made(pose) for pose in getup(guard_pose())],
        'hop': [made(pose) for pose in hop()],
    }
