"""The Stone Sawyer's poses, in the painting's pixels (5.5 of them to one of the game's)."""

from bc_raider_body import Pose
from bc_raider_rig import along

SAW = 156
# the walk: how far a planted foot goes back each frame, and how high the other swings
STRIDE = 24.75
SWING = {5: (32, 24), 6: (50, 4), 7: (20, -10)}
BOB = [0, 3, 6, 3, 0, 3, 6, 3]


def held(x, up, angle, both_ends=True, **rest):
    """A pose with the saw at (x, up, angle): both hands on its handles, or both on the near one."""
    far = along((x, -up), angle, SAW) if both_ends else along((x, -up), angle, 16)
    near = (x, up - 6)

    return Pose(near_hand=near, far_hand=(far[0], -far[1] - 6), tool=(x, up, angle), **rest)


def guard_pose(breath=0, x=-28, up=140, angle=2, hip=(-4, 108), lean=12, nod=-4,
               feet=(52, -52)):
    return held(x, up - breath, angle, hip=hip, lean=lean, nod=nod, breath=breath,
                near_foot=(feet[0], 0, 0), far_foot=(feet[1], 0, 0))


def idle():
    return [guard_pose(), guard_pose(), guard_pose(breath=5.5, angle=1), guard_pose(breath=5.5, angle=0),
            guard_pose(breath=5.5, angle=1), guard_pose()]


def step(phase):
    if phase <= 4:
        return (50 - STRIDE * phase, 0, 0)
    up, turn = SWING[phase]

    return (-50 + 25 * (phase - 4), up, turn)


def walk():
    out = []
    for beat in range(8):
        pose = guard_pose(up=138 + BOB[beat], angle=2 - BOB[beat] / 2, hip=(-4, 104 + BOB[beat]), lean=14)
        out.append(pose.but(near_foot=step(beat), far_foot=step((beat + 4) % 8)))

    return out


def legs(near, far, hip, lean, nod=-4):
    return {'near_foot': near, 'far_foot': far, 'hip': hip, 'lean': lean, 'nod': nod}


# the jab: draws the saw back to his hip, and drives its end straight ahead in a long step
BACK = held(-84, 140, 4, both_ends=False, **legs((40, 0, 0), (-62, 0, 0), (-22, 100), 2))
BACKER = held(-94, 134, 6, both_ends=False, **legs((34, 0, 0), (-66, 0, 0), (-30, 96), -2, 0))
OUT = held(96, 146, -2, both_ends=False, **legs((112, 0, 0), (-86, 0, 0), (22, 88), 28, -18))
ATTACK = [
    guard_pose(),
    BACK,
    BACKER,
    BACKER.but(breath=5.5),
    OUT,
    OUT.but(tool=(90, 146, -1), near_hand=(90, 140), far_hand=(106, 140)),
    held(40, 144, 2, both_ends=False, **legs((100, 0, 0), (-80, 0, 0), (6, 94), 18, -10)),
    held(-20, 140, 4, **legs((76, 0, 0), (-64, 0, 0), (-4, 104), 12)),
    guard_pose(),
]

# the sweep: the saw goes down and back behind him till its end scrapes the floor, then comes
# across low in front and on past him
WIND = held(-46, 116, 147, both_ends=False, **legs((58, 0, 0), (-70, 0, 0), (-18, 90), 24, -22))
LOW = held(64, 118, 36, both_ends=False, **legs((96, 0, 0), (-76, 0, 0), (10, 86), 30, -18))
SWEEP = [
    guard_pose(),
    held(-40, 140, 126, both_ends=False, **legs((54, 0, 0), (-62, 0, 0), (-12, 100), 16, -12)),
    WIND,
    WIND.but(tool=(-52, 116, 148), near_hand=(-52, 110), far_hand=(-66, 100), breath=5.5),
    LOW.but(smear=(150, 36)),
    LOW,
    held(84, 130, 6, both_ends=False, **legs((96, 0, 0), (-72, 0, 0), (14, 92), 24, -14)),
    held(64, 168, -40, both_ends=False, **legs((86, 0, 0), (-66, 0, 0), (8, 100), 12, -6)),
    held(6, 160, -18, **legs((66, 0, 0), (-58, 0, 0), (-2, 106), 10)),
    guard_pose(),
]

# the lunge: the saw lifted over his head (the tell), then he throws himself after its end
OVER = held(-96, 278, -34, elbows=(1, -1), **legs((44, 0, 0), (-60, 0, 0), (-10, 108), -2, 6))
LUNGE = [
    guard_pose(),
    held(-78, 196, -20, **legs((48, 0, 0), (-56, 0, 0), (-8, 106), 4, 0)),
    OVER,
    OVER.but(hip=(-20, 94), tool=(-108, 266, -32), near_hand=(-108, 260), far_hand=(24, 344), lean=-8),
    held(-20, 196, -8, both_ends=False, **legs((74, 26, -8), (-74, 0, 0), (2, 100), 16, -10)),
    held(100, 144, 0, both_ends=False, **legs((100, 24, -12), (-104, 30, 40), (34, 100), 38, -26)),
    held(108, 134, 1, both_ends=False, **legs((128, 0, 0), (-96, 0, 0), (34, 82), 36, -24)),
    held(102, 134, 3, both_ends=False, **legs((126, 0, 0), (-90, 0, 0), (28, 84), 32, -20)),
    held(30, 140, 3, **legs((90, 0, 0), (-70, 0, 0), (6, 100), 18, -8)),
    guard_pose(),
]

HURT = [
    held(-10, 164, -24, **legs((44, 0, 0), (-56, 0, 0), (-20, 104), -20, -16)),
    held(-18, 156, -18, **legs((40, 0, 0), (-60, 0, 0), (-26, 100), -24, -10)),
    held(-22, 146, -8, **legs((46, 0, 0), (-58, 0, 0), (-16, 102), -6, -4)),
    guard_pose(),
]


def getup(guard):
    """From his back to sitting, to a knee, to his feet."""
    sitting = held(-30, 34, -2, **legs((104, 0, -20), (60, 0, 0), (-40, 34), -38, 24))
    propped = held(-16, 68, -6, **legs((84, 0, 0), (-10, 0, 40), (-34, 50), 4, 6))
    kneeling = held(-22, 96, -4, **legs((56, 0, 0), (-84, 8, 55), (-16, 68), 26, -10))
    rising = held(-26, 122, 0, **legs((52, 0, 0), (-56, 0, 0), (-10, 90), 24, -10))

    return [sitting, propped, kneeling, rising, guard]


def hop():
    rise = held(-26, 156, -6, **legs((36, 30, 10), (-48, 20, 30), (-4, 118), 10))
    fall = held(-26, 170, -10, **legs((52, 8, -10), (-44, 14, 20), (-4, 112), 6))

    return [rise, fall]
