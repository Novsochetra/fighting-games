"""The Brick Hod's sheet: his painting's body, basket and brick over a walking raider's legs, bricks
thrown with the Shore Man's bare arm, and the Boulder Thrower's fall in his clothes."""
import numpy as np

from sp_raiders_cell import blank, ground, lay
from sp_raiders_old_sheets import old_frame, recolour
from sp_raiders_rig import Rig

SIZE, FEET = (128, 96), (64, 92)
SHOULDER, NECK, BASKET = (426, 296), (570, 240), (330, 640)
# the Shore Man's arm: its shoulder and where its hand closes
ARM = (236, 252), (280, 600)

# the Monkey-hill monk's legs in rolled black trousers, his shins bare
LEGS = {(237, 132, 16): (62, 56, 62), (163, 70, 17): (38, 33, 44), (152, 64, 21): (30, 26, 36), (0, 0, 0): (15, 11, 21),
        (30, 19, 16): (21, 17, 27), (45, 31, 21): (27, 22, 33), (240, 213, 157): (218, 130, 76),
        (161, 143, 92): (192, 98, 50), (146, 121, 73): (178, 84, 44), (142, 113, 66): (150, 66, 36),
        (233, 170, 108): (222, 136, 80), (189, 129, 88): (196, 98, 50), (178, 118, 75): (176, 82, 42),
        (152, 95, 60): (140, 62, 34), (122, 77, 47): (110, 46, 30)}
CUFF = (104, 90, 88)

FALLEN = {(118, 73, 52): (62, 56, 62), (98, 57, 41): (46, 40, 50), (78, 45, 39): (38, 33, 44), (65, 35, 31): (30, 26, 36),
          (49, 24, 24): (24, 20, 30), (33, 16, 22): (18, 14, 25), (15, 8, 15): (15, 11, 21), (140, 77, 40): (172, 130, 78),
          (103, 33, 27): (128, 96, 58), (83, 31, 23): (100, 74, 46), (65, 18, 23): (62, 44, 34),
          (244, 170, 115): (236, 152, 88), (231, 142, 88): (222, 128, 70), (214, 118, 75): (206, 108, 56),
          (196, 104, 61): (192, 94, 48), (182, 90, 59): (176, 80, 42), (167, 79, 50): (156, 68, 38),
          (147, 63, 44): (134, 54, 34), (123, 54, 34): (110, 42, 30), (226, 198, 160): (226, 206, 176),
          (184, 154, 123): (186, 166, 142), (175, 118, 85): (150, 118, 80), (146, 117, 93): (146, 128, 112),
          (143, 83, 62): (112, 84, 58), (124, 90, 75): (112, 96, 90), (91, 70, 60): (82, 70, 68),
          (254, 239, 183): (222, 180, 116)}


def cuffed(cell):
    """the rolled hems of the trousers: a pale row where cloth ends over skin"""
    red = (cell[..., 0] > cell[..., 2] * 1.8) & (cell[..., 0] > 100) & (cell[..., 3] > 0)
    cloth = (cell[..., 3] > 0) & (cell[..., 0] < 70)
    hem = np.zeros_like(red)
    hem[:-1] = cloth[:-1] & red[1:]
    hem[:80] = False
    cell[hem, :3] = CUFF

    hem[:-1] = hem[1:]
    hem[-1] = False
    cell[hem & cloth, :3] = (78, 68, 70)

    return cell


def walking_legs(frame, table=LEGS, top=27):
    cell = old_frame('monk', 1, frame, (128, 80), (64, 76), SIZE, FEET)
    cell[:FEET[1] - top] = 0

    # the end of his staff, and the hand that holds it
    cell[:77, :49] = 0
    cell[:73, :51] = 0
    cell[:71, :54] = 0
    cell = recolour(cell, table)
    skin = (cell[..., 0] > 100) & (cell[..., 3] > 0)
    skin[78:] = False
    cell[skin, :3] = (38, 33, 44)

    return cell


# across, down and turn of the body, and how the basket lags behind it
IDLE = [((0, 0, 0), 0), ((0, 1, 0), 0), ((0, 1, 0), 1), ((0, 0, 0), 1)]
WALK = [((-1, 0, 2), 0), ((-1, -1, 2), 1), ((-1, -1, 2), 0), ((-1, 0, 3), -1), ((-1, 0, 3), 0), ((-1, -1, 2), 1),
        ((-1, -1, 2), 0), ((-1, 1, 3), -1)]
# the volley: back to the basket, a brick drawn up behind the head, over, let go, on through, back
THROW = [{'sway': (0, 0, 0)}, {'sway': (-2, 1, -5), 'head': 3}, {'sway': (-3, 1, -9), 'arm': 160, 'brick': -30, 'head': 6},
         {'sway': (0, 1, 0), 'arm': -174, 'brick': 14}, {'sway': (5, 2, 12), 'arm': -98, 'head': -8},
         {'sway': (6, 3, 15), 'arm': -50, 'head': -10}, {'sway': (2, 2, 6), 'arm': -6, 'head': -4}]
HURT = [{'sway': (-4, 1, -17), 'arm': -118, 'head': -10}, {'sway': (-4, 2, -13), 'arm': -84, 'head': 6},
        {'sway': (-2, 1, -6), 'arm': -30, 'head': 4}, {'sway': (0, 0, 0)}]

# the fall: the old frame it wears and how far it is moved, the head's middle and turn, how much of the
# raised arm lies over the head, the basket (its foot and turn) and the bricks it throws
HEAD_MIDDLE = (560, 170)
FALL = [{'frame': 1, 'by': (4, -9), 'head': (39, 65, -42), 'arm': (37, 73), 'basket': (52, 79, -58),
         'bricks': [(12, 40, 30), (22, 30, -40)]},
        {'frame': 2, 'by': (6, -9), 'head': (37, 69, -56), 'arm': (32, 76), 'basket': (52, 80, -74),
         'bricks': [(11, 46, 60), (18, 30, 10), (30, 40, -30)]},
        {'frame': 3, 'by': (7, -9), 'head': (36, 70, -64), 'arm': (31, 78), 'basket': (52, 80, -84),
         'bricks': [(10, 58, 90), (13, 38, 30), (27, 34, -60)]},
        {'frame': 4, 'by': (7, -9), 'head': (37, 70, -70), 'arm': (33, 78), 'basket': (53, 80, -90),
         'bricks': [(10, 72, 120), (12, 50, 60), (24, 42, -90)]}]
LYING = {'frame': 5, 'by': (10, 0), 'head': (31, 76, -86), 'basket': (43, 79, -92)}
SPILT = [[(12, 70, 20), (9, 86, 80), (20, 63, -20)], [(9, 81, 60), (13, 89, 0)],
         [(9, 81, 70), (13, 89, 0)], [(9, 81, 70), (13, 89, 0)]]


class Hodman(Rig):
    def __init__(self, pieces, shore_arm):
        super().__init__({**pieces, 'arm': shore_arm}, SIZE, 14.2, (505, 1000), (64, 93), (520, 620))

    def upper(self, cell, sway, lag=0, head=0, arm=None, brick=None):
        self.put(cell, 'basket', sway, BASKET, nudge=(0, lag))
        self.put(cell, 'body', sway)
        self.put(cell, 'head', sway, NECK, turn=head)
        if arm is None:
            self.put(cell, 'hold', sway, SHOULDER)
            return

        hand = self.limb(cell, 'arm', self.riding(SHOULDER, sway), ARM, arm, 0.96)
        if brick is not None:
            self.brick(cell, hand + (0, -2), brick)

    def standing(self, sway, **more):
        cell = blank(SIZE)
        self.legs(cell, across=sway[0], down=sway[1])
        self.upper(cell, sway, **more)

        return cell

    def walking(self, frame, sway, lag):
        cell = blank(SIZE)
        lay(cell, cuffed(walking_legs(frame)))
        self.upper(cell, sway, lag, head=-sway[2])

        return cell

    def falling(self, frame, by, head, basket, bricks, arm=None):
        cell = blank(SIZE)
        across, down, turn = basket
        self.set_down(cell, 'spilt' if arm is None else 'basket', at=(across, down), pivot=BASKET, turn=turn)
        for x, y, tumble in bricks:
            self.brick(cell, (x, y), tumble)

        old = recolour(old_frame('roller', 4, frame, SIZE, FEET, SIZE, (FEET[0] + by[0], FEET[1] + by[1])), FALLEN)
        lay(cell, old)
        across, down, turn = head
        self.set_down(cell, 'head', at=(across + by[0], down + by[1]), pivot=HEAD_MIDDLE, turn=turn, scale=0.86)
        if arm is not None:
            raised = old.copy()
            raised[arm[1] + by[1]:] = 0
            raised[:, arm[0] + by[0]:] = 0
            lay(cell, raised)

        return ground(cell, FEET[1])

    def knocked_out(self):
        lying = [self.falling(**LYING, bricks=bricks) for bricks in SPILT]

        return [self.standing((0, 0, 0)), *(self.falling(**pose) for pose in FALL), *lying]

    def strips(self):
        return {
            'idle': [self.standing(sway, lag=lag) for sway, lag in IDLE],
            'walk': [self.walking(i, *step) for i, step in enumerate(WALK)],
            'attack': [self.standing(**pose) for pose in THROW],
            'hurt': [self.standing(**pose) for pose in HURT],
            'ko': self.knocked_out(),
        }
