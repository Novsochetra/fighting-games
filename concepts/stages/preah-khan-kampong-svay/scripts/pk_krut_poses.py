"""Every pose of Krut's strips, frame by frame. See pk_krut_wing.py for a wing's numbers and
pk_krut_rig.py for the body's."""


def wing(bones, fan, reach, bend=0, **more):
    return {'bones': list(zip(bones, more.pop('arm', (20, 27, 28)))), 'fan': fan, 'reach': reach,
            'bend': bend, **more}


def tail(first, last, length=46, bend=0):
    return {'fan': (first, last), 'length': length, 'bend': bend}


# one beat: high, thrown down with the tips behind, low, and drawn up again half shut
BEAT = [
    wing((140, 100, 104), (104, 138, 224), (72, 76, 46), 2),
    wing((150, 112, 134), (128, 166, 243), (77, 80, 48), 10),
    wing((160, 122, 168), (163, 200, 262), (80, 80, 50), 10),
    wing((172, 140, 200), (198, 228, 268), (76, 78, 50), 8),
    wing((180, 155, 224), (226, 248, 272), (72, 76, 50), 0, gilt=0.05),
    wing((166, 128, 212), (232, 246, 270), (66, 74, 48), -8, gilt=0.07),
    wing((152, 108, 176), (204, 228, 262), (66, 72, 47), -12, gilt=0.04),
    wing((145, 101, 134), (150, 190, 244), (72, 74, 46), -11),
]
LIFT = [3, 4, 1, -2, -4, -4, -2, 1]
FLOAT = -14
FOLD = wing((172, 114, 250), (255, 258, 274), (112, 104, 66), 4, arm=(8, 38, 24), gilt=0.09, shade=0.4)
FAR_FOLD = wing((172, 104, 256), (262, 264, 274), (104, 96, 62), 2, arm=(5, 36, 20), gilt=0.09)


def both(spec, far=None):
    return {'near_wing': spec, 'far_wing': far or spec}


def between(first, second, share):
    """A wing's pose part of the way from one to the next."""
    def mixed(name):
        return tuple(a + (b - a) * share for a, b in zip(first[name], second[name]))

    bones = [(a + (b - a) * share, length) for (a, length), (b, _) in zip(first['bones'], second['bones'])]
    return {**second, 'bones': bones, 'fan': mixed('fan'), 'reach': mixed('reach'),
            'bend': first['bend'] + (second['bend'] - first['bend']) * share}


def hover(number):
    lag = LIFT[(number - 1) % 8]
    return {
        **both(BEAT[number], between(BEAT[number - 1], BEAT[number], 0.8)), 'at': (0, FLOAT + LIFT[number]),
        'hang': ((lag, lag), (-lag, -lag)), 'sash': -lag, 'tail': tail(205 - lag, 238 - 2 * lag),
        'near_arm': (14 + lag, -4, 0), 'near_arm_hand': 'open_hand', 'far_arm': (-6 - lag, 0, 0),
    }


STANCE = {'near_leg': {'foot': (-20, 65)}, 'far_leg': {'foot': (20, 64)}, 'at': (0, 3)}


def stand(**more):
    return {**STANCE, **both(FOLD, FAR_FOLD), 'tail': tail(226, 254), **more}


def nudged(spec, turn, bend=0):
    """The same wing with its feathers swung a little and its tips curled."""
    return {**spec, 'fan': tuple(a + turn for a in spec['fan']), 'bend': spec['bend'] + bend}


# a pedestal's top is narrow: his feet close together on it, one claw hooked over its edge
ON_TOP = {'near_leg': {'foot': (-13, 65)}, 'far_leg': {'foot': (5, 64)}, 'grips': 25}
PERCH = [
    stand(**ON_TOP, breath=b, near_wing=nudged(FOLD, t, c), far_wing=nudged(FAR_FOLD, t), sash=s,
          near_arm=(b, 0, 0), far_arm=(-b, 0, 0))
    for b, t, c, s in [(0, 0, 0, 0), (1, -1, -1, 2), (2, -2, -2, 0), (1, -1, -1, -2)]
]

STEP = [(18, 0, 0), (6, 0, 0), (-6, 0, 0), (-18, -2, 5), (-17, -12, 32), (-4, -14, 20), (10, -11, 2),
        (19, -4, -14)]


def walk_leg(phase, middle, down):
    x, y, tilt = STEP[phase % 8]
    return {'foot': (middle + x, 68 - down + y), 'tilt': tilt}


def walk(number):
    down = [6, 5, 4, 5][number % 4]
    lag = [5, 6, 5, 4][number % 4] - down
    swing = [16, 11, 0, -11, -16, -11, 0, 11][number]
    return {
        'near_leg': walk_leg(number, -7, down), 'far_leg': walk_leg(number + 4, 7, down),
        'at': (0, down),
        **both(nudged(FOLD, swing / 8 + 2 * lag, swing / 5), nudged(FAR_FOLD, -swing / 8 + 2 * lag)),
        'head_move': (0, lag),
        'near_arm': (swing, -abs(swing) / 2, 0), 'far_arm': (-swing, -6, 0),
        'sash': -swing / 3, 'tail': tail(226 + swing / 4, 254 + swing / 4),
    }


# rears up, both wings thrown high and wide, their gold edges showing
WINDUP = [
    {**both(wing((150, 112, 150), (146, 184, 250), (78, 80, 48), -8)), 'lean': -3, 'at': (0, FLOAT + 4),
     'near_arm': (24, -14, 0), 'far_arm': (6, -10, 0), 'hang': ((6, 6), (0, 6)), 'sash': 4,
     'near_arm_hand': 'open_hand', 'tail': tail(208, 240)},
    {**both(wing((136, 98, 112), (108, 144, 230), (80, 82, 48), -8)), 'lean': -8, 'at': (-3, FLOAT),
     'near_arm': (40, -30, 0), 'far_arm': (16, -24, 0), 'hang': ((-8, 18), (-10, 16)), 'sash': 9,
     'near_arm_hand': 'open_hand', 'tail': tail(212, 246), 'head': -4},
    {**both(wing((128, 88, 92), (87, 124, 218), (80, 84, 48), -6)), 'lean': -12, 'at': (-5, FLOAT - 3),
     'near_arm': (52, -44, 0), 'far_arm': (24, -38, 0), 'hang': ((-18, 30), (-18, 26)), 'sash': 14,
     'near_arm_hand': 'open_hand', 'tail': tail(216, 252), 'head': -6},
]

GALE = [
    {**both(wing((134, 100, 118), (112, 150, 234), (80, 82, 48), 10)), 'lean': -8, 'at': (-3, FLOAT),
     'near_arm': (20, -40, 0), 'far_arm': (0, -46, 0), 'hang': ((-10, 14), (-12, 12)), 'sash': 10,
     'near_arm_hand': 'open_hand', 'tail': tail(212, 246)},
    {**both(wing((162, 130, 178), (176, 210, 264), (84, 84, 50), 14)), 'lean': 0, 'at': (0, FLOAT - 3),
     'near_arm': (-34, -34, 0), 'far_arm': (-40, -30, 0), 'hang': ((2, 6), (-2, 4)), 'sash': -4,
     'near_arm_hand': 'open_hand', 'tail': tail(204, 236)},
    {**both(wing((186, 164, 232), (236, 254, 278), (80, 80, 50), 12)), 'lean': 7, 'at': (4, FLOAT - 6),
     'near_arm': (-66, -22, 0), 'far_arm': (-64, -14, 0), 'hang': ((12, 4), (6, 2)), 'sash': -14,
     'near_arm_hand': 'open_hand', 'tail': tail(196, 226), 'head': 3},
    {**both(wing((158, 116, 188), (208, 232, 264), (70, 74, 47), -12)), 'lean': 1, 'at': (1, FLOAT - 4),
     'near_arm': (-30, -36, 0), 'far_arm': (-34, -34, 0), 'hang': ((4, 8), (0, 6)), 'sash': -4,
     'near_arm_hand': 'open_hand', 'tail': tail(204, 236)},
]

OPEN = {'near_arm_hand': 'open_hand'}

# the near wing goes back, its edge showing gold, and is flung forward across him: three feathers leave it
THROW_BACK = wing((158, 124, 158), (150, 186, 252), (80, 82, 50), -8)
FLUNG = {'flip': True, 'move': (4, 6)}
ATTACK = [
    {'near_wing': BEAT[1], 'far_wing': BEAT[2], 'lean': -4, 'at': (-2, FLOAT), **OPEN,
     'near_arm': (26, -30, 0), 'far_arm': (-20, -30, 0), 'hang': ((0, 6), (2, 4)), 'sash': 4,
     'tail': tail(207, 239)},
    {'near_wing': THROW_BACK, 'far_wing': BEAT[3], 'lean': -11, 'at': (-6, FLOAT - 2), **OPEN,
     'near_arm': (62, -50, 0), 'far_arm': (-52, -30, 0), 'hang': ((-8, 16), (-8, 12)), 'sash': 10,
     'tail': tail(213, 247), 'head': -4},
    {'near_wing': wing((150, 112, 134), (120, 154, 238), (84, 84, 50), -4), 'far_wing': BEAT[4],
     'lean': -5, 'at': (-2, FLOAT - 4), **OPEN, 'near_arm': (18, -60, 0), 'far_arm': (-40, -20, 0),
     'hang': ((-2, 10), (-4, 6)), 'sash': 4, 'tail': tail(209, 241)},
    {'near_wing': wing((184, 166, 188), (184, 210, 256), (86, 78, 40), 12, **FLUNG),
     'far_wing': BEAT[5], 'wing_front': True, 'lean': 9, 'at': (5, FLOAT - 5), **OPEN,
     'near_arm': (-92, -4, 0), 'far_arm': (-92, -4, 0), 'hang': ((14, 8), (8, 4)), 'sash': -14,
     'tail': tail(196, 226), 'head': 3},
    {'near_wing': wing((192, 186, 224), (222, 242, 268), (78, 70, 38), 6, gilt=0.04, **FLUNG),
     'far_wing': BEAT[6], 'wing_front': True, 'lean': 11, 'at': (6, FLOAT - 4), **OPEN,
     'near_arm': (-72, -10, 0), 'far_arm': (-72, -10, 0), 'hang': ((14, 4), (8, 2)), 'sash': -10,
     'tail': tail(196, 226), 'head': 4},
    {'near_wing': BEAT[6], 'far_wing': BEAT[7], 'lean': 3, 'at': (2, FLOAT - 1), **OPEN,
     'near_arm': (-10, -16, 0), 'far_arm': (-4, -4, 0), 'hang': ((4, 2), (2, 0)), 'sash': -4,
     'tail': tail(202, 233)},
]

HURT = [
    {**both(wing((146, 104, 118), (112, 160, 236), (74, 78, 46), -14)), 'lean': -12, 'at': (-4, FLOAT),
     'near_arm': (44, -20, 0), 'far_arm': (-50, 10, 0), 'hang': ((-20, 26), (-24, 20)), 'sash': 16,
     'tail': tail(214, 250), 'head': -14, **OPEN},
    {**both(wing((156, 120, 176), (182, 214, 258), (70, 74, 46), -14)), 'lean': -16,
     'at': (-8, FLOAT), 'near_arm': (56, -34, 0), 'far_arm': (-62, 6, 0),
     'hang': ((-28, 34), (-30, 26)), 'sash': 22, 'tail': tail(220, 256), 'head': -9, **OPEN},
    {**both(BEAT[2]), 'lean': -7, 'at': (-4, FLOAT), 'near_arm': (28, -20, 0),
     'far_arm': (-24, 0, 0), 'hang': ((-10, 14), (-12, 10)), 'sash': 9, 'tail': tail(210, 244),
     'head': -3, **OPEN},
]

SAG = wing((184, 164, 226), (220, 240, 262), (80, 80, 50), 6, gilt=0.05)
DROOP = wing((190, 170, 214), (206, 226, 258), (84, 82, 52), 12, gilt=0.03)
KNEEL = {'near_leg': {'ways': (58, 184), 'tilt': 174}, 'far_leg': {'foot': (33, 41)}}


def kneeling(breath, wings, **more):
    return {**KNEEL, **both(wings), 'at': (0, 25), 'breath': breath, 'tail': tail(196, 224), **more}


# struck out of the sky: thrown back, folds, and goes down on a knee, his crown bowed
KO = [
    {**both(wing((150, 108, 128), (118, 164, 240), (76, 78, 47), -12)), 'lean': -14, 'at': (-4, 6),
     'near_leg': {'foot': (-14, 62)}, 'far_leg': {'foot': (22, 60), 'tilt': -10}, 'head': -12,
     'near_arm': (50, -24, 0), 'far_arm': (-56, 4, 0), 'sash': 14, 'tail': tail(216, 250), **OPEN},
    {**both(BEAT[3]), 'lean': 6, 'at': (0, 14), 'near_leg': {'foot': (-26, 52), 'tilt': 6},
     'far_leg': {'foot': (26, 54)}, 'head': 8, 'near_arm': (10, -30, 0), 'far_arm': (-20, -20, 0),
     'sash': 2, 'tail': tail(204, 236), **OPEN},
    kneeling(0, SAG, lean=22, head=14, near_arm=(-40, 10, 0), far_arm=(-54, 44, 0), sash=-6),
    kneeling(-1, DROOP, lean=27, head=24, near_arm=(-34, 14, 0), far_arm=(-59, 46, 0), sash=-8),
    kneeling(0, nudged(DROOP, -2, 2), lean=27, head=24, near_arm=(-34, 14, 0), far_arm=(-59, 46, 0),
             sash=-8),
]

# a knee and a fist to the stone, both wings laid out low: his long open moment, breathing
LAND = [
    kneeling(0, wing((176, 150, 204), (194, 222, 262), (84, 82, 52), 16), lean=20, head=8,
             near_arm=(-24, 4, 0), far_arm=(-52, 46, 0), sash=-6),
    kneeling(0, DROOP, lean=16, head=6, near_arm=(-20, 2, 0), far_arm=(-48, 46, 0), sash=-3),
    kneeling(1, nudged(DROOP, -3, 3), lean=16, head=6, near_arm=(-20, 2, 0), far_arm=(-48, 46, 0),
             sash=0),
    kneeling(2, nudged(DROOP, -5, 5), lean=16, head=6, near_arm=(-20, 2, 0), far_arm=(-48, 46, 0),
             sash=2),
]

# flung over almost level, the talons thrust out ahead under him
PASS_LEGS = {'near_leg': {'ways': (50, 26), 'tilt': 0}, 'far_leg': {'ways': (22, 4), 'tilt': -22},
             'legs_front': True}


def passing(lean, wings, **more):
    return {'lean': lean, 'hips': lean * 0.6, **both(*wings), **PASS_LEGS, **more}


SWOOP = [
    passing(22, (BEAT[1], {**BEAT[0], 'move': (-3, -4)}), at=(0, 0), near_arm=(20, -20, 0),
            far_arm=(-36, -20, 0), sash=8, tail=tail(196, 230), head=4,
            near_leg={'ways': (74, 66), 'tilt': 12}, far_leg={'ways': (44, 48), 'tilt': 4}),
    passing(46, (wing((146, 128, 152), (146, 172, 218), (88, 82, 48), 8),
                 wing((104, 92, 98), (94, 118, 186), (80, 76, 44), -6, move=(-12, -14))),
            at=(-4, 14), near_arm=(24, -14, 0), far_arm=(-116, -8, 0), sash=34, tail=tail(166, 198),
            head=10, head_move=(3, 2)),
    passing(47, (wing((150, 134, 162), (158, 182, 222), (88, 82, 48), 10),
                 wing((108, 98, 108), (104, 128, 190), (80, 76, 44), -3, move=(-12, -14))),
            at=(-4, 13), near_arm=(27, -15, 0), far_arm=(-119, -6, 0), sash=40, tail=tail(162, 194),
            head=10, head_move=(3, 2)),
    passing(28, (BEAT[3], {**BEAT[2], 'move': (-4, -5)}), at=(2, 8), near_arm=(14, -20, 0),
            far_arm=(-50, -14, 0), sash=20, tail=tail(188, 222), head=5),
]

# gathers with the wings high, snaps them down and goes up long and thin
RISE = [
    {**both(BEAT[0]), 'lean': 8, 'at': (0, 10), 'near_leg': {'foot': (-20, 58)},
     'far_leg': {'foot': (22, 58)}, 'head': 2, 'near_arm': (24, -24, 0), 'far_arm': (0, -24, 0),
     'sash': 4, 'tail': tail(206, 238), **OPEN},
    {**both(wing((168, 136, 196), (202, 226, 264), (84, 82, 50), 16)), 'lean': 0, 'at': (0, -14),
     'near_arm': (10, -4, 0), 'far_arm': (-4, 0, 0), 'hang': ((8, 0), (6, 0)), 'head': -3,
     'sash': 2, 'tail': tail(222, 250), **OPEN},
    {**both(wing((196, 188, 250), (254, 262, 272), (86, 84, 52), 10, gilt=0.06)), 'lean': -2,
     'at': (0, -20), 'near_arm': (6, 0, 0), 'far_arm': (-2, 0, 0), 'hang': ((16, -6), (10, -4)),
     'head': -5, 'sash': 0, 'tail': tail(246, 268, 50), **OPEN},
]

# straight down, talons first, both wings streaming above him
STOOP = [
    {**both(wing((134, 98, 108), (108, 140, 214), (78, 78, 44), -10)), 'lean': 4, 'at': (0, -14),
     'near_arm': (20, -40, 0), 'far_arm': (10, -40, 0), 'hang': ((-20, 4), (14, -30)), 'sash': 10,
     'head': 4, 'tail': tail(190, 220), **OPEN},
    {**both(wing((122, 90, 92), (90, 104, 158), (84, 80, 46), -5)), 'lean': 0, 'at': (0, -11),
     'near_arm': (32, -20, 0), 'far_arm': (-34, 14, 0), 'hang': ((-12, -10), (26, -42)), 'sash': 26,
     'head': 6, 'tail': tail(112, 150), **OPEN},
    {**both(wing((122, 92, 96), (94, 110, 164), (82, 80, 46), -9)), 'lean': 0, 'at': (0, -11),
     'near_arm': (35, -22, 0), 'far_arm': (-37, 16, 0), 'hang': ((-11, -8), (27, -41)), 'sash': 20,
     'head': 6, 'tail': tail(108, 144), **OPEN},
]

BOW = [
    stand(lean=6, head=5, near_arm=(-24, -84, 0), far_arm=(2, 0, 0), sash=-2),
    stand(lean=17, head=14, near_arm=(-30, -94, 0), far_arm=(10, 0, 0), sash=-3,
          near_wing=nudged(FOLD, -3), far_wing={**nudged(FAR_FOLD, -3), 'move': (-1, -7)}),
    stand(lean=22, head=20, near_arm=(-34, -100, 0), far_arm=(18, 0, 0), sash=-4,
          near_wing=nudged(FOLD, -5), far_wing={**nudged(FAR_FOLD, -5), 'move': (-1, -12)}),
]

# up onto the ledge of his niche, the wings drawn in as the wall's other guardians carry theirs, and the
# cornice on his palms again
HELD = wing((168, 118, 146), (143, 196, 264), (38, 54, 48), 5, arm=(12, 18, 14), gilt=0.03)
CORNICE = {
    'near_leg': {'foot': (-20, 65)}, 'far_leg': {'foot': (20, 64)}, 'at': (0, 3),
    **both(HELD), 'tail': tail(232, 258), 'near_arm': (122, 60, -182), 'far_arm': (-124, -50, 174),
    'near_arm_hand': 'palm', 'far_arm_hand': 'far_palm',
}
ASCEND = [
    stand(near_leg={'foot': (4, 46), 'tilt': -6}, lean=6, near_arm=(-14, -14, 0), far_arm=(10, 0, 0)),
    stand(near_leg={'foot': (-6, 60)}, far_leg={'foot': (14, 62), 'tilt': 9}, lean=2,
          near_arm=(40, 26, 0), far_arm=(-16, -14, 0), near_wing=nudged(FOLD, -6)),
    {**CORNICE, **both(wing((168, 114, 176), (176, 218, 266), (70, 74, 56), 6, arm=(14, 26, 20), gilt=0.04)),
     'near_arm': (92, 58, -172), 'far_arm': (-94, -54, 172), 'breath': -1},
    CORNICE,
]

STRIPS = {
    'idle': [hover(number) for number in range(8)],
    'walk': [walk(number) for number in range(8)],
    'attack': ATTACK,
    'hurt': HURT,
    'ko': KO,
    'windup': WINDUP,
    'gale': GALE,
    'swoop': SWOOP,
    'rise': RISE,
    'stoop': STOOP,
    'land': LAND,
    'perch': PERCH,
    'bow': BOW,
    'ascend': ASCEND,
}
