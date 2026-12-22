"""The Shore Man's sheet: his painting's body and iron-banded timber over a walking raider's legs, and
the Furnace Stoker's fall in his clothes."""
import numpy as np

from sp_raiders_cell import blank, ground, lay, moved, shaded
from sp_raiders_hodman import walking_legs
from sp_raiders_old_sheets import old_frame, recolour, widened
from sp_raiders_props import arc
from sp_raiders_rig import Rig

SIZE, FEET = (160, 104), (80, 100)
NECK, SHOULDER, FAR_SHOULDER = (380, 170), (236, 252), (440, 236)
ARM = (236, 252), (276, 592)
# the timber: where his far hand holds it, where the near one takes its butt, and its iron end
GRIP, BUTT, TIP = (610, 500), (400, 512), (1000, 430)
# the painted timber climbs this much toward its end
SLOPE = 9
STREAK = ((1, (168, 128, 84)), (0.6, (236, 208, 156)), (0.28, (255, 246, 220)))

LEGS = {(237, 132, 16): (56, 50, 56), (163, 70, 17): (34, 29, 40), (152, 64, 21): (26, 22, 32), (0, 0, 0): (15, 11, 21),
        (30, 19, 16): (20, 16, 26), (45, 31, 21): (24, 20, 30), (240, 213, 157): (54, 48, 54), (161, 143, 92): (40, 35, 44),
        (146, 121, 73): (30, 26, 36), (142, 113, 66): (26, 22, 32), (233, 170, 108): (198, 104, 56),
        (189, 129, 88): (140, 72, 42), (178, 118, 75): (112, 54, 36), (152, 95, 60): (84, 42, 32), (122, 77, 47): (62, 32, 28)}
FALLEN = {(0, 0, 0): (17, 12, 20), (87, 68, 49): (124, 76, 40), (39, 38, 38): (62, 38, 34), (52, 54, 50): (88, 52, 36),
          (95, 77, 52): (150, 94, 50), (229, 171, 128): (240, 158, 92), (216, 160, 120): (232, 146, 82),
          (203, 144, 106): (218, 128, 70), (195, 136, 96): (206, 114, 60), (175, 115, 82): (188, 92, 48),
          (160, 104, 74): (168, 78, 42), (149, 99, 68): (148, 66, 38), (120, 83, 56): (116, 56, 36),
          (124, 125, 118): (62, 38, 34), (108, 111, 103): (62, 38, 34), (121, 117, 109): (62, 38, 34)}

IDLE = [((0, 0, 0), 0), ((0, 1, 0), 0), ((0, 1, 0), 2), ((0, 0, 0), 2)]
WALK = [((1, 0, 1), 10), ((1, -1, 1), 5), ((1, -1, 1), 0), ((1, 0, 2), -8), ((1, 0, 2), -10), ((1, -1, 1), -4), ((1, -1, 1), 4),
        ((1, 1, 2), 9)]
# the swing: the timber (moved across and down, and its turn from level) drawn back, heaved over the
# shoulder, brought down and across in front, left low, and lifted home
SWING = [{'sway': (0, 0, 0)}, {'sway': (-2, 1, -5), 'beam': (-7, -3, -24)}, {'sway': (-4, 2, -10), 'beam': (-15, -15, -62), 'head': 5},
         {'sway': (-5, 1, -13), 'beam': (-27, -22, -112), 'head': 9, 'behind': True}, {'sway': (6, 3, 13), 'beam': (0, -2, 6), 'head': -8, 'streak': True},
         {'sway': (8, 5, 18), 'beam': (0, 2, 24), 'head': -8}, {'sway': (6, 4, 13), 'beam': (-1, 3, 20), 'head': -4},
         {'sway': (2, 2, 5), 'beam': (-2, 1, 2)}, {'sway': (0, 0, 0)}]
# the ram: gathered, then the road under his feet, then dug in
GATHER = [{'sway': (-3, 1, -4), 'swing': -26}, {'sway': (-5, 3, 4), 'swing': -40, 'head': -2}]
RUN = [(7, 0), (1, -1), (2, -1), (3, 0), (5, -1), (6, -1)]
DUG_IN = {'sway': (4, 3, 2), 'swing': -44, 'head': 2}
HURT = [{'sway': (-5, 1, -13), 'swing': 34, 'head': -8}, {'sway': (-5, 2, -10), 'swing': 24, 'head': 6},
        {'sway': (-2, 1, -4), 'swing': 10, 'head': 3}, {'sway': (0, 0, 0)}]

HEAD_MIDDLE = (390, 120)
FALL = [{'frame': 1, 'head': (34, 42, -14), 'arms': [((58, 47), (66, 34)), ((34, 53), (22, 44))], 'beam': (104, 30, -40)},
        {'frame': 2, 'head': (30, 45, -48), 'arms': [((45, 46), (47, 20)), ((32, 53), (16, 34))], 'beam': (110, 26, 10)},
        {'frame': 3, 'head': (28, 45, -56), 'arms': [((39, 45), (34, 20)), ((28, 53), (15, 31))], 'beam': (106, 34, 64)},
        {'frame': 4, 'head': (28, 54, -62), 'arms': [((37, 54), (30, 29)), ((25, 62), (14, 38))], 'beam': (98, 46, 120)}]
LYING = {'frame': 7, 'head': (22, 79, -90), 'arms': []}
SETTLE = [(102, 86, 172), (102, 93, 178), (102, 94, 180), (102, 94, 180)]


class Shorer(Rig):
    def __init__(self, pieces):
        pieces = {**pieces, 'far': shaded(pieces['arm'], 0.62)}
        super().__init__(pieces, SIZE, 13.8, (372, 1008), (80, 101), (380, 620))

    def beam_at(self, sway, beam):
        across, down, turn = beam

        return self.riding(GRIP, sway) + (across, down), turn + SLOPE

    def on_beam(self, held, point):
        at, turn = held
        c, s = np.cos(np.radians(turn)), np.sin(np.radians(turn))
        dx, dy = (np.array(point, float) - GRIP) / self.per

        return at + (c * dx - s * dy, s * dx + c * dy)

    def trunk(self, cell, sway, head=0):
        self.put(cell, 'seat', sway)
        self.put(cell, 'body', sway)
        self.put(cell, 'head', sway, NECK, turn=head)

    def timber(self, cell, held):
        self.set_down(cell, 'beam', at=held[0], pivot=GRIP, turn=held[1])
        self.set_down(cell, 'hand', at=self.on_beam(held, (610, 524)), pivot=(610, 524), turn=held[1])

    def carrying(self, cell, sway, head=0, swing=0):
        """the timber under his far arm, as he is painted, his near arm swinging"""
        self.trunk(cell, sway, head)
        self.put(cell, 'held', sway)
        self.put(cell, 'arm', sway, SHOULDER, turn=swing)

    def streak(self, cell, middle, tip):
        reach = tip - middle
        arc(cell, middle, (np.hypot(*reach) + 2, 11), (-104, np.degrees(np.arctan2(reach[1], reach[0])) - 6), STREAK)

    def swinging(self, sway, beam, head=0, streak=False, behind=False):
        cell = blank(SIZE)
        held = self.beam_at(sway, beam)
        if streak:
            self.streak(cell, self.riding(FAR_SHOULDER, sway), self.on_beam(held, TIP))

        self.reach(cell, 'far', self.riding(FAR_SHOULDER, sway), ARM, self.on_beam(held, GRIP))
        self.legs(cell, across=sway[0], down=sway[1])
        self.trunk(cell, sway, head)
        self.timber(cell, held)
        if behind:
            self.put(cell, 'head', sway, NECK, turn=head)

        self.reach(cell, 'arm', self.riding(SHOULDER, sway), ARM, self.on_beam(held, BUTT))

        return cell

    def standing(self, sway, **more):
        cell = blank(SIZE)
        self.legs(cell, across=sway[0], down=sway[1])
        self.carrying(cell, sway, **more)

        return cell

    def stepping(self, frame, sway, swing, head=0):
        cell = blank(SIZE)
        legs = moved(walking_legs(frame, LEGS), SIZE, (FEET[0] - 68, FEET[1] - 92))
        lay(cell, widened(legs, (FEET[0] - 4, FEET[1]), 1.14))
        self.carrying(cell, sway, head, swing)

        return cell

    def ramming(self, frame, down):
        return self.stepping(frame, (5, down + 2, 11), -46, head=-9)

    def falling(self, frame, head, arms, beam):
        by = (18, 0)
        cell = old_frame('stoker', 4, frame, (128, 80), (64, 76), SIZE, (64 + by[0], 92))
        # his shovel, thrown clear of him
        cell[:46, 80 + by[0]:] = 0
        cell[:, 90 + by[0]:] = 0
        if frame == 1:
            # the bare crown his krama does not cover
            cell[:42, :45 + by[0]] = 0

        cell = recolour(cell, FALLEN)
        across, down, turn = head
        for shoulder, hand in arms[1:]:
            self.reach(cell, 'far', np.array(shoulder) + by, ARM, np.array(hand) + by)

        self.set_down(cell, 'head', at=(across + by[0], down + by[1]), pivot=HEAD_MIDDLE, turn=turn, scale=1.04)
        for shoulder, hand in arms[:1]:
            self.reach(cell, 'arm', np.array(shoulder) + by, ARM, np.array(hand) + by)

        cell = ground(cell, FEET[1])
        self.thrown(cell, *beam)

        return ground(cell, FEET[1])

    def thrown(self, cell, across, down, turn):
        """the timber clear of his hands; past upright it is mirrored, so its lit side stays on top"""
        over = abs(turn) > 90
        pose = {'turn': turn - 180 - SLOPE, 'flip': -1} if over else {'turn': turn + SLOPE}
        self.set_down(cell, 'beam', at=(across, down), pivot=(700, 470), **pose)

    def knocked_out(self):
        lying = [self.falling(**LYING, beam=beam) for beam in SETTLE]

        return [self.standing((0, 0, 0)), *(self.falling(**pose) for pose in FALL), *lying]

    def strips(self):
        return {
            'idle': [self.standing(sway, swing=swing) for sway, swing in IDLE],
            'walk': [self.stepping(i, *step) for i, step in enumerate(WALK)],
            'attack': [self.swinging(**pose) if 'beam' in pose else self.standing(**pose) for pose in SWING],
            'hurt': [self.standing(**pose) for pose in HURT],
            'ko': self.knocked_out(),
            'ram': [*(self.standing(**pose) for pose in GATHER), *(self.ramming(*step) for step in RUN), self.standing(**DUG_IN)],
        }
