"""Where each river raider's poses stand in his pictures, and which poses make his strips.

`step` is how many of a picture's pixels make one of the game's: it is set so that his head is as
big in both pictures. `spots` are the columns his feet stand round, `floor` the row under his soles;
a pose whose weapon lies in front of him has a row of its own.
"""
from pd_raider_frames import NAMES, Raider, Shot

# over the Pole Raider's knees the brown of his cuffs is the frayed end of his cape
FRAYS = ((-40, 0, 25, 60), {14: 12})
LOW_FRAYS = ((-40, -8, 20, 60), {14: 12})
# a stain on the Reed Diver's knee and hem, and the red his fingers' edges turn
KNEE = ((4, 20, 14, 30), {8: 4})
HEM = ((-22, -2, 12, 26), {8: 12})
FINGERS = ((8, 32, 22, 60), {6: 2})


def diver(poses):
    return Raider(
        (160, 96), (72, 92), poses, belt=20, neck=42,
        strays=[(6, 7), (9, 10)], not_cloth=(2, 3, 4, 5),
        mends={'hit': [KNEE, FINGERS], 'thrown': [FINGERS], 'drawn': [HEM], 'strike': [HEM]},
    )


def poler(poses):
    return Raider(
        (176, 128), (80, 96), poses, belt=25, neck=44, still=14,
        strays=[(9, 6)], not_cloth=(3, 4, 5),
        mends={pose: [FRAYS] for pose in (*NAMES[:5], 'drawn', 'after')} | {'hit': [LOW_FRAYS]},
    )


def oarsman(poses):
    return Raider(
        (160, 96), (68, 92), poses, belt=24, neck=43, still=3,
        strays=[(5, 6)], not_cloth=(2, 3, 4), shade=(14, 15),
    )


RAIDERS = {
    'diver': {
        'red': 6,
        'make': diver,
        'pictures': [
            {'file': 'run', 'step': 6.62, 'floor': 550, 'spots': [182, 543, 901, 1255, 1605, 2027]},
            {'file': 'fight', 'step': 5.09, 'floor': 535, 'spots': [165, 460, 905, 1255, 1560, (1950, 539)]},
        ],
    },
    'poler': {
        'red': 9,
        # painted, his jab held most of the pole behind him: it reaches as far as the pole is long
        'longer': {'strike': (668, 744, 92)},
        'make': poler,
        'pictures': [
            {'file': 'walk', 'loud': 1.2, 'step': 6.37, 'floor': 566, 'spots': [182, 525, 862, 1185, 1524, 1894]},
            {'file': 'fight', 'loud': 1.2, 'step': 5.4, 'floor': 533, 'spots': [155, 466, 902, 1255, 1570, (1945, 544)]},
        ],
    },
    'oarsman': {
        'red': 5,
        'make': oarsman,
        'pictures': [
            {'file': 'walk', 'loud': 1.5, 'step': 6.24, 'floor': 590, 'spots': [192, 550, 890, 1222, 1555, 1853]},
            {'file': 'fight', 'loud': 2.6, 'step': 5.29, 'floor': 557, 'spots': [155, 447, 886, 1243, 1565, 1925]},
        ],
    },
}

IDLE = [Shot('stance'), Shot('stance', breath=(1, 1)), Shot('stance', breath=(1, 2)), Shot('stance', breath=(0, 1))]


def strides(leaving, coming):
    """Four painted steps and, between them, the wide ones with their feet drawn in: a leg on its
    way out of one step and into the next."""
    return [
        Shot('step1'), Shot('step1', stride=leaving), Shot('step2'), Shot('step3', stride=coming),
        Shot('step3'), Shot('step3', stride=leaving), Shot('step4'), Shot('step1', stride=coming),
    ]


LYING = [Shot('lying', down=-2), Shot('lying'), Shot('lying'), Shot('lying')]


def fallen(first):
    return [first, Shot('hit', turn=18, down=-6), Shot('thrown', turn=-8), Shot('thrown', turn=10),
            Shot('thrown', turn=30), *LYING]


STRIPS = {
    'diver': {
        'idle': IDLE,
        'walk': [Shot('step3'), Shot('step3', down=-2), Shot('step1', down=-1), Shot('step2'),
                 Shot('step3'), Shot('step3', down=-2), Shot('step4', down=-1), Shot('step2')],
        'attack': [Shot('stance'), Shot('after'), Shot('drawn'), Shot('drawn', breath=(1, 1)), Shot('strike'),
                   Shot('strike', along=-1), Shot('after', breath=(1, 1)), Shot('after'), Shot('stance')],
        'hurt': [Shot('hit'), Shot('hit', along=-1, breath=(1, 1)), Shot('hit'), Shot('stance')],
        'ko': fallen(Shot('hit')),
        'hop': [Shot('high', down=2), Shot('high', down=2, breath=(0, 1))],
    },
    'poler': {
        'idle': IDLE,
        'walk': strides((3, 4), (4, 4)),
        'attack': [Shot('stance'), Shot('after'), Shot('drawn'), Shot('drawn', breath=(1, 1)), Shot('strike'),
                   Shot('strike', along=-1), Shot('after', breath=(1, 1)), Shot('after'), Shot('stance')],
        'hurt': [Shot('hit', loose=(-9, 0)), Shot('hit', along=-1, breath=(1, 1), loose=(-8, 1)),
                 Shot('hit', loose=(-9, 0)), Shot('stance')],
        'ko': fallen(Shot('hit', loose=(-6, 1))),
        'hop': [Shot('high', down=24), Shot('drawn')],
        'vault': [Shot('after'), Shot('after', breath=(2, 3)), Shot('high', down=8), Shot('high', down=24, turn=-6),
                  Shot('high', down=20, turn=-26), Shot('high', down=14, turn=-50), Shot('drawn'),
                  Shot('after', breath=(2, 3)), Shot('after', breath=(1, 1)), Shot('stance')],
    },
    'oarsman': {
        'idle': IDLE,
        # his front leg stays: the oar's blade stands over it
        'walk': strides((3, 0), (4, 0)),
        'attack': [Shot('stance'), Shot('drawn'), Shot('drawn'), Shot('drawn', breath=(1, 1)), Shot('strike'),
                   Shot('strike', along=-1), Shot('after'), Shot('after', breath=(1, 1)), Shot('stance')],
        'hurt': [Shot('hit', loose=(-8, -3)), Shot('hit', along=-1, breath=(1, 1), loose=(-7, -2)),
                 Shot('hit', loose=(-8, -3)), Shot('stance')],
        'ko': fallen(Shot('hit', loose=(-5, -3))),
        'hop': [Shot('high', down=0), Shot('high', breath=(1, 1))],
        'chop': [Shot('stance'), Shot('high', breath=(2, 3)), Shot('high'), Shot('high', breath=(0, 1)),
                 Shot('strike'), Shot('after', breath=(2, 2)), Shot('after', breath=(1, 1)), Shot('after'),
                 Shot('stance')],
    },
}
