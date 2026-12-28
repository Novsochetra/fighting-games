"""The Crate Bearer's poses with his crate, in the painting's pixels (5.7 of them to one of the
game's). His far hand holds the crate's grip before him; his near hand swings the loading hook."""
from bc_raider_body import Pose

# the grip lies this far ahead of the crate's middle
GRIP = 14
# the walk: a heavy step, five game pixels back a frame for the planted foot
STRIDE = 28.5
SWING = {5: (30, 22), 6: (48, 4), 7: (20, -10)}
BOB = [0, 6, 9, 6, 0, 6, 9, 6]


def bearer(crate=(118, 224, 0), hook=(-86, 148, 24), hip=(0, 142), lean=4, nod=0,
           feet=((62, 0, 0), (-60, 0, 0)), **rest):
    """A pose with the crate at `crate` and the hook's grip and angle at `hook`."""
    far = (crate[0] + GRIP, crate[1])

    return Pose(near_hand=hook[:2], far_hand=far, hook=hook, crate=crate, hip=hip, lean=lean,
                nod=nod, near_foot=feet[0], far_foot=feet[1], elbows=(-1, 1), **rest)


GUARD = bearer()


def idle():
    breathing = bearer(crate=(118, 219, 0), hook=(-87, 143, 26), breath=5.7)

    return [GUARD, GUARD, breathing, breathing, breathing.but(crate=(118, 219, -1)), GUARD]


def step(phase):
    if phase <= 4:
        return (57 - STRIDE * phase, 0, 0)
    up, turn = SWING[phase]

    return (-57 + STRIDE * (phase - 4), up, turn)


def walk():
    out = []
    for beat in range(8):
        # the crate, being heavy, follows the body a frame late
        lag = BOB[(beat - 1) % 8]
        out.append(bearer(crate=(118, 220 + lag, (lag - 4) * 0.3), lean=6,
                          hook=(-86 + (beat % 4 == 2) * 6 - (beat % 4 == 0) * 6, 146 + BOB[beat], 24),
                          hip=(0, 136 + BOB[beat]), feet=(step(beat), step((beat + 4) % 8))))

    return out


# the hook: heaved up behind him, brought down ahead in a long step, on to the floor
RAISED = bearer(crate=(108, 196, 6), hook=(-66, 320, -34), hip=(-22, 130), lean=2, nod=4,
                feet=((64, 0, 0), (-84, 0, 0)))
STRUCK = bearer(crate=(140, 192, -4), hook=(96, 172, 24), hip=(26, 112), lean=26, nod=-14,
                feet=((124, 0, 0), (-92, 0, 0)))
ATTACK = [
    GUARD,
    bearer(crate=(114, 208, 3), hook=(-108, 232, -20), hip=(-12, 138), lean=4,
           feet=((64, 0, 0), (-72, 0, 0))),
    RAISED,
    RAISED.but(hook=(-74, 316, -46), near_hand=(-74, 316), breath=5.7),
    STRUCK.but(smear=(-125, 34)),
    STRUCK.but(hook=(100, 142, 52), near_hand=(100, 142)),
    bearer(crate=(132, 196, -2), hook=(72, 118, 70), hip=(18, 116), lean=22, nod=-10,
           feet=((110, 0, 0), (-80, 0, 0))),
    bearer(crate=(122, 214, 0), hook=(-20, 134, 60), hip=(6, 134), lean=14),
    GUARD,
]

# the push: the crate drawn in, then driven out with his whole weight behind it
DRAWN = bearer(crate=(84, 196, -6), hook=(-100, 156, 10), hip=(-26, 118), lean=16, nod=-6,
               feet=((56, 0, 0), (-90, 0, 0)))
DRIVEN = bearer(crate=(194, 214, 8), hook=(-104, 166, 158), hip=(44, 112), lean=32, nod=-18,
                feet=((124, 0, 0), (-96, 0, 0)))
PUSH = [
    GUARD,
    bearer(crate=(98, 210, -3), hook=(-94, 150, 16), hip=(-14, 130), lean=12),
    DRAWN,
    DRAWN.but(breath=5.7, crate=(82, 192, -7), far_hand=(96, 192)),
    DRIVEN,
    DRIVEN.but(crate=(200, 212, 10), far_hand=(214, 212), smear=None),
    DRIVEN.but(crate=(178, 212, 6), far_hand=(192, 212), hip=(36, 116), lean=28),
    bearer(crate=(140, 216, 2), hip=(16, 134), lean=16, feet=((84, 0, 0), (-70, 0, 0))),
    GUARD,
]

# the sack: the hook goes to his belt, a sack of stone comes up from behind and over his head
BELT = (-30, 160, 100)


def thrower(hand, sack=True, **rest):
    pose = bearer(crate=rest.pop('crate', (116, 214, 0)), hook=BELT, **rest)

    return pose.but(near_hand=hand, sack=sack)


TOSS = [
    GUARD,
    thrower((-84, 104), hip=(-6, 120), lean=18, nod=-8),
    thrower((-130, 176), hip=(-16, 128), lean=8, feet=((60, 0, 0), (-78, 0, 0))),
    thrower((-134, 262), hip=(-22, 132), lean=-4, nod=6, feet=((64, 0, 0), (-80, 0, 0))),
    thrower((-84, 356), hip=(-20, 138), lean=-8, nod=10, feet=((66, 0, 0), (-80, 0, 0))),
    thrower((20, 372), hip=(0, 142), lean=6, feet=((74, 0, 0), (-70, 0, 0)), crate=(116, 196, -6)),
    thrower((136, 214), sack=False, hip=(20, 130), lean=22, nod=-10,
            feet=((96, 0, 0), (-70, 0, 0)), crate=(134, 186, -10)),
    thrower((104, 162), sack=False, hip=(20, 122), lean=26, nod=-12,
            feet=((96, 0, 0), (-70, 0, 0)), crate=(134, 190, -6)),
    bearer(crate=(120, 210, 0), hook=(-70, 140, 40), hip=(6, 136), lean=14),
    GUARD,
]

# a blow on the crate: it jolts back into him and his knees give. The last frame shows first
BLOCK = [
    bearer(crate=(100, 223, -3), hip=(-8, 136), lean=4),
    bearer(crate=(80, 222, -9), hip=(-17, 129), lean=1, nod=6, feet=((52, 0, 0), (-76, 0, 0))),
]

HURT = [
    bearer(crate=(86, 252, -22), hook=(-112, 176, 150), hip=(-22, 136), lean=-18, nod=-14,
           feet=((56, 0, 0), (-70, 0, 0))),
    bearer(crate=(84, 244, -18), hook=(-116, 164, 155), hip=(-28, 132), lean=-22, nod=-8,
           feet=((50, 0, 0), (-76, 0, 0))),
    bearer(crate=(92, 232, -8), hook=(-100, 150, 60), hip=(-16, 136), lean=-6,
           feet=((58, 0, 0), (-68, 0, 0))),
    GUARD,
]


def getup():
    """From his back to sitting, to a knee, to his feet, pulling the crate up after him."""
    flat = dict(nod=16)
    sitting = bearer(crate=(120, 62, 84), hook=(-70, 30, 0), hip=(-46, 44), lean=-36, **flat,
                     feet=((130, 0, -20), (70, 0, 0)))
    propped = bearer(crate=(116, 100, 46), hook=(-30, 70, 10), hip=(-40, 70), lean=6,
                     feet=((100, 0, 0), (-10, 0, 40)))
    kneeling = bearer(crate=(100, 146, 14), hook=(-60, 80, 20), hip=(-18, 90), lean=24, nod=-8,
                      feet=((68, 0, 0), (-108, 10, 55)))
    rising = bearer(crate=(100, 190, 4), hook=(-84, 116, 24), hip=(-10, 118), lean=20, nod=-6)

    return [sitting, propped, kneeling, rising, GUARD]


def hop():
    return [bearer(crate=(116, 240, -6), hip=(-4, 152), lean=8, feet=((46, 36, 8), (-56, 24, 30))),
            bearer(crate=(118, 252, -8), hip=(-4, 146), lean=4, feet=((64, 10, -10), (-52, 16, 20)))]
