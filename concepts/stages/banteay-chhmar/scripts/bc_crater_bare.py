"""The Crate Bearer with his crate broken: quicker, leaning in, both fists up."""
import numpy as np
from PIL import Image

from bc_raider_body import Pose, frame
from bc_raider_rig import ORIGIN

STRIDE = 31
SWING = {5: (26, 20), 6: (44, 0), 7: (18, -10)}
BOB = [0, 8, 14, 8, 0, 8, 14, 8]


def fists(near=(58, 204), far=(108, 232), hip=(4, 134), lean=16, nod=-6,
          feet=((66, 0, 0), (-66, 0, 0)), **rest):
    return Pose(near_hand=near, far_hand=far, hip=hip, lean=lean, nod=nod, near_foot=feet[0],
                far_foot=feet[1], elbows=(-1, -1), **rest)


GUARD = fists()


def idle():
    breathing = fists(near=(58, 197), far=(108, 225), breath=5.7)
    bounce = fists(near=(60, 201), far=(112, 230), hip=(6, 130))

    return [GUARD, bounce, breathing, breathing, bounce, GUARD]


def step(phase):
    if phase <= 4:
        return (62 - STRIDE * phase, 0, 0)
    up, turn = SWING[phase]

    return (-62 + STRIDE * (phase - 4), up, turn)


def walk():
    out = []
    for beat in range(8):
        # his fists pump against his legs
        pump = [52, 30, 0, -30, -52, -30, 0, 30][beat]
        out.append(fists(near=(30 - pump, 180 + BOB[beat] + abs(pump) // 3),
                         far=(78 + pump, 210 + BOB[beat]), hip=(8, 126 + BOB[beat]), lean=24, nod=-14,
                         feet=(step(beat), step((beat + 4) % 8))))

    return out


COCKED = fists(near=(-24, 214), far=(116, 236), hip=(-24, 126), lean=0, nod=2,
               feet=((60, 0, 0), (-84, 0, 0)))
PUNCHED = fists(near=(186, 222), far=(40, 186), hip=(30, 116), lean=28, nod=-18,
                feet=((126, 0, 0), (-90, 0, 0)))
ATTACK = [
    GUARD,
    fists(near=(2, 210), hip=(-12, 132), lean=8, feet=((62, 0, 0), (-74, 0, 0))),
    COCKED,
    COCKED.but(near_hand=(-32, 218), breath=5.7),
    PUNCHED,
    PUNCHED.but(near_hand=(184, 212)),
    fists(near=(134, 208), far=(52, 196), hip=(22, 120), lean=22, nod=-12,
          feet=((104, 0, 0), (-78, 0, 0))),
    fists(near=(64, 200), hip=(10, 130), lean=18),
    GUARD,
]

# the charge: down behind his shoulder, then the whole of him into the hero, and a skid
CROUCHED = fists(near=(20, 150), far=(70, 168), hip=(-22, 100), lean=34, nod=-26,
                 feet=((60, 0, 0), (-80, 0, 0)))
AHEAD = dict(near=(54, 150), far=(84, 172), nod=-34)
SHOVE = [
    GUARD,
    fists(near=(30, 176), far=(80, 196), hip=(-14, 116), lean=26, nod=-18),
    CROUCHED,
    CROUCHED.but(breath=5.7),
    fists(**AHEAD, hip=(36, 112), lean=46, feet=((96, 34, -14), (-90, 0, 30))),
    fists(**AHEAD, hip=(40, 104), lean=48, feet=((118, 0, 0), (-84, 34, 40))),
    fists(**AHEAD, hip=(36, 100), lean=40, feet=((126, 0, 0), (-70, 0, 0))),
    fists(near=(46, 196), far=(100, 210), hip=(14, 120), lean=22, feet=((90, 0, 0), (-70, 0, 0))),
    GUARD,
]

HURT = [
    fists(near=(-120, 220), far=(96, 292), hip=(-22, 134), lean=-20, nod=-14),
    fists(near=(-126, 206), far=(84, 284), hip=(-28, 130), lean=-24, nod=-8,
          feet=((54, 0, 0), (-78, 0, 0))),
    fists(near=(-80, 200), far=(100, 246), hip=(-12, 134), lean=-4),
    GUARD,
]

# the crate comes apart in his hands: he staggers, then throws his arms wide and roars
ROAR = fists(near=(-112, 196), far=(118, 208), hip=(0, 140), lean=-8, nod=-26,
             feet=((76, 0, 0), (-72, 0, 0)))
REEL = [
    HURT[1],
    HURT[2],
    fists(near=(-40, 180), far=(60, 186), hip=(2, 112), lean=34, nod=-4),
    ROAR,
    ROAR.but(near_hand=(-116, 204), far_hand=(122, 216), breath=-5.7),
    GUARD,
]


def getup():
    sitting = fists(near=(-110, 24), far=(30, 90), hip=(-46, 44), lean=-36, nod=16,
                    feet=((130, 0, -20), (70, 0, 0)))
    propped = fists(near=(-70, 40), far=(70, 120), hip=(-40, 70), lean=6,
                    feet=((100, 0, 0), (-10, 0, 40)))
    kneeling = fists(near=(-60, 80), far=(80, 130), hip=(-18, 90), lean=24, nod=-8,
                     feet=((68, 0, 0), (-108, 10, 55)))
    rising = fists(near=(-40, 160), far=(96, 190), hip=(-4, 116), lean=22, nod=-10)

    return [sitting, propped, kneeling, rising, GUARD]


def hop():
    return [fists(hip=(-4, 152), feet=((46, 36, 8), (-56, 24, 30))),
            fists(near=(-40, 250), far=(110, 260), hip=(-4, 146), lean=8,
                  feet=((64, 10, -10), (-52, 16, 20)))]


def flat(layers):
    """A puppet's layers as one picture, to be turned whole as a painted pose is."""
    out = Image.new('RGBA', (layers[0].shape[1], layers[0].shape[0]))
    for layer in layers:
        out.alpha_composite(Image.fromarray(layer))

    return np.asarray(out), ORIGIN


def strips(parts, painting):
    # no crate hides his far arm now: lit enough to read as an arm and not as his vest
    parts = {**parts, 'far_upper': parts['upper'].shaded(0.86), 'far_fore': parts['fore'].shaded(0.86)}

    def made(pose):
        return frame(parts, pose, lambda _pose: [])

    flung = flat(made(fists(near=(-60, 300), far=(120, 280), hip=(-10, 130), lean=-16, nod=-10,
                            feet=((96, 70, -50), (50, 40, -30)))))
    lying = painting('crate-fight', 1686, 2160, (1840, 527), largest=True)

    return {
        'idle': [made(pose) for pose in idle()],
        'walk': [made(pose) for pose in walk()],
        'attack': [made(pose) for pose in ATTACK],
        'hurt': [made(pose) for pose in HURT],
        'ko': [made(HURT[0]), ('painted', flung, 20), ('painted', flung, 38),
               ('painted', flung, 54), ('painted', flung, 70), ('painted', flung, 82), ('painted', lying, 0, -2),
               ('painted', lying, 0), ('painted', lying, 0)],
        'shove': [made(pose) for pose in SHOVE],
        'reel': [made(pose) for pose in REEL],
        'getup': [made(pose) for pose in getup()],
        'hop': [made(pose) for pose in hop()],
    }
