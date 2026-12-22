"""The Rope Hauler's sheet: his painting's body, coils and hook over a walking raider's legs, his rope
run anew on every frame, and the Vine Raider's fall in his clothes."""
import numpy as np

from sp_raiders_cell import biggest, blank, ground, lay, moved, shaded
from sp_raiders_hodman import walking_legs
from sp_raiders_old_sheets import old_frame, recolour
from sp_raiders_props import arc, grapple, rope
from sp_raiders_rig import Rig

SIZE, FEET = (128, 112), (64, 108)
NECK, SHOULDER, FAR_SHOULDER = (560, 226), (366, 216), (566, 268)
ARM = (366, 216), (212, 548)
SHAFT, FAR_HAND = (786, 640), (742, 612)
# how far past his fist the hook's prongs swing
HOOK_LONG = 13
STREAK = ((1, (150, 158, 164)), (0.5, (236, 242, 240)))

LEGS = {(237, 132, 16): (54, 48, 54), (163, 70, 17): (34, 29, 40), (152, 64, 21): (26, 22, 32), (0, 0, 0): (15, 11, 21),
        (30, 19, 16): (20, 16, 26), (45, 31, 21): (24, 20, 30), (240, 213, 157): (150, 112, 76), (161, 143, 92): (104, 74, 54),
        (146, 121, 73): (84, 58, 46), (142, 113, 66): (66, 44, 38), (233, 170, 108): (112, 66, 44),
        (189, 129, 88): (84, 48, 36), (178, 118, 75): (70, 40, 32), (152, 95, 60): (52, 30, 28), (122, 77, 47): (40, 24, 26)}
BOOTS = {(222, 148, 93): (124, 76, 50), (244, 167, 100): (130, 80, 52), (191, 111, 73): (92, 54, 40), (169, 83, 56): (84, 48, 36),
         (152, 69, 48): (70, 40, 32), (120, 49, 37): (52, 30, 28), (93, 36, 33): (42, 26, 27), (222, 168, 137): (124, 76, 50)}
STEEL = [(123, 130, 135), (195, 202, 198), (226, 234, 231), (253, 254, 252), (43, 40, 66), (111, 114, 119)]

IDLE = [((0, 0, 0), 0), ((0, 1, 0), 1), ((0, 1, 1), 2), ((0, 0, 1), 1)]
WALK = [((2, 1, -2), 4), ((2, 0, -2), 2), ((2, 0, -2), 0), ((2, 1, -1), -4), ((2, 1, -1), -5), ((2, 0, -2), -2), ((2, 0, -2), 1),
        ((2, 2, -1), 4)]
# the hook in his far hand, swung up behind his head and raked down in front of him: `hook` is where it
# points, from straight ahead round to the ground
RAISED = {'sway': (-3, 1, -12), 'arm': -205, 'hook': -160, 'near': -24, 'head': 8}
RAKED = {'sway': (6, 4, 7), 'arm': -76, 'hook': 42, 'near': 34, 'head': -6, 'streak': True}
LOW = {'sway': (7, 5, 9), 'arm': -48, 'hook': 74, 'near': 30, 'head': -6}
CHOP = [None, {'sway': (-1, 1, -5), 'arm': -140, 'hook': -96, 'near': -10, 'head': 4},
        {**RAISED, 'sway': (-2, 1, -9), 'arm': -180, 'hook': -130}, RAISED, RAKED, LOW,
        {'sway': (4, 3, 5), 'arm': -44, 'hook': 70, 'near': 16, 'head': -3},
        {'sway': (1, 1, 1), 'arm': -50, 'hook': 54, 'near': 4}, None]
# the hook whirled on its rope over his head: where the rope's end is from his hand
WHIRL = [{'sway': (-2, 1, -7), 'arm': -188, 'whirl': (-9, -3), 'near': -12, 'head': 6},
         {'sway': (-1, 1, -4), 'arm': -178, 'whirl': (1, -9), 'near': -8, 'head': 4},
         {'sway': (0, 1, -2), 'arm': -172, 'whirl': (9, -1), 'near': -6, 'head': 3}]
THROWN = {'sway': (6, 3, 8), 'arm': -98, 'near': 34, 'head': -6}
HAUL = [{'sway': (1, 2, -4), 'arm': -90, 'near': -82, 'head': 2}, {'sway': (-3, 3, -13), 'arm': -84, 'near': -74, 'head': 8}]
HEAVE_UP = {'sway': (0, 1, -8), 'arm': -150, 'near': 20, 'head': 2}
HURT = [{'sway': (-5, 1, -20), 'near': 38, 'head': -8}, {'sway': (-5, 2, -16), 'near': 26, 'head': 6},
        {'sway': (-2, 1, -7), 'near': 10, 'head': 3}, None]
# the fall: the Vine Raider's frame, where the rope coil lies on his chest and its turn, the loose hook
FALL = [(1, (49, 85, -76), (26, 50, -120)), (2, (47, 98, -62), (22, 62, -170)), (3, (45, 99, -62), (20, 78, -220)),
        (4, (45, 99, -62), (20, 92, -260))]
LYING = [(5, (45, 100, -84), (24, 98, 172)), *((i, (45, 100, -88), (24, 101, 178)) for i in (6, 7, 8))]
BY = 8
COIL_MIDDLE = (452, 290)
VEST = {(150, 52, 34): (66, 62, 72), (106, 30, 23): (44, 40, 52), (85, 26, 25): (34, 31, 42), (55, 16, 21): (22, 19, 30),
        (64, 34, 30): (30, 27, 36), (84, 12, 13): (30, 27, 36), (65, 4, 10): (22, 19, 30)}


class Hauler(Rig):
    def __init__(self, pieces):
        pieces = {**pieces, 'raised': shaded(pieces['near'], 0.72)}
        super().__init__(pieces, SIZE, 14.6, (430, 1008), (64, 109), (430, 560))

    def trunk(self, cell, sway, head=0):
        self.put(cell, 'body', sway)
        self.put(cell, 'head', sway, NECK, turn=head)

    def coil_from(self, cell, hand, sag=0):
        """the loop of rope hanging from the hand that keeps it"""
        x, y = hand
        rope(cell, [(x - 1, y), (x - 6, y + 4 + sag), (x - 4, y + 9 + sag), (x + 1, y + 9 + sag), (x + 4, y + 4), (x + 3, y - 1)])

    def near_arm(self, cell, sway, turn, sag=0):
        hand = self.limb(cell, 'near', self.riding(SHOULDER, sway), ARM, sway[2] + turn)
        self.coil_from(cell, hand, sag)

        return hand

    def standing(self, sway=(0, 0, 0), near=0, head=0, sag=0, stepping=None):
        cell = blank(SIZE)
        if stepping is None:
            self.legs(cell, across=sway[0], down=sway[1])
        else:
            lay(cell, moved(walking_legs(stepping, LEGS), SIZE, (0, 16)))

        self.put(cell, 'far', sway)
        grapple(cell, self.riding(SHAFT, sway), 45 + sway[2])
        self.trunk(cell, sway, head)
        hand, far = self.near_arm(cell, sway, near, sag), self.riding(FAR_HAND, sway)
        low = max(hand[1], far[1]) + 7 + sag
        rope(cell, [hand + (3, 0), (hand[0] + 9, low - 2), ((hand[0] + far[0]) / 2 + 1, low), far + (-3, 0)])

        return cell

    def streak(self, cell, shoulder, fist, hook):
        ends = np.radians(hook)
        reach = fist + HOOK_LONG * np.array((np.cos(ends), np.sin(ends))) - shoulder
        arc(cell, shoulder, (np.hypot(*reach) + 1, 8), (-104, np.degrees(np.arctan2(reach[1], reach[0])) - 4), STREAK)

    def acting(self, sway, arm, near, head=0, hook=None, whirl=None, streak=False):
        """his far arm turned from hanging, the hook in its hand, on its rope over his head or gone"""
        cell = blank(SIZE)
        shoulder = self.riding(FAR_SHOULDER, sway)
        self.legs(cell, across=sway[0], down=sway[1])
        fist = self.limb(cell, 'raised', shoulder, ARM, arm)
        if streak:
            self.streak(cell, shoulder, fist, hook)

        if hook is not None:
            grapple(cell, fist, hook)

        if whirl is not None:
            end = fist + whirl
            rope(cell, [fist, fist + np.array(whirl) * 0.5, end])
            grapple(cell, end, np.degrees(np.arctan2(whirl[1], whirl[0])))

        self.trunk(cell, sway, head)
        hand = self.near_arm(cell, sway, near - sway[2])
        if hook is None and whirl is None:
            rope(cell, [hand, (hand + fist) / 2 + (-1, 5), fist])

        self.fist = fist - np.array(FEET)

        return cell

    def fallen_body(self, frame):
        cell = old_frame('vineman', 4, frame, (128, 80), (64, 76), SIZE, FEET)
        blade = np.zeros(cell.shape[:2], bool)
        for steel in STEEL:
            blade |= np.abs(cell[..., :3] - steel).sum(axis=-1) < 6

        blade[:, 46:] = False
        cell[blade] = 0
        cell = biggest(cell)
        boots, vest = recolour(cell, BOOTS), recolour(cell, VEST)
        r, g, b = (cell[..., i] for i in range(3))
        skin = (r > b * 1.5) & (r > 60)
        skin[:, :70] = False
        red = (r > b * 2.4) & (g < r * 0.42)
        red[:, :38] = red[:, 53:] = False
        cell[red] = vest[red]
        cell[skin] = boots[skin]

        return cell

    def falling(self, frame, coil, hook):
        cell = self.fallen_body(frame)
        self.set_down(cell, 'coil', at=coil[:2], pivot=COIL_MIDDLE, turn=coil[2], scale=0.8)
        cell = ground(np.roll(cell, BY, axis=1), FEET[1])
        x, y, points = hook
        grapple(cell, (x, y), points)
        if frame > 4:
            rope(cell, [(x, y), (x + 5, 106), (x + 13, 105), (x + 20, 107)])

        return ground(cell, FEET[1])

    def strips(self):
        at_ease = self.standing()
        pose = lambda each: at_ease if each is None else self.acting(**each)
        flying = [self.falling(*each) for each in [*FALL, *LYING]]

        return {
            'idle': [self.standing(sway, sag=sag) for sway, sag in IDLE],
            'walk': [self.standing(sway, near=near, sag=i % 2, stepping=i) for i, (sway, near) in enumerate(WALK)],
            'attack': [pose(each) for each in CHOP],
            'hurt': [at_ease if each is None else self.standing(**each) for each in HURT],
            'ko': [at_ease, *flying],
            'throw': [pose(each) for each in (None, *WHIRL[:2], THROWN, *HAUL, RAISED, RAKED, LOW, WHIRL[2], HEAVE_UP)],
        }
