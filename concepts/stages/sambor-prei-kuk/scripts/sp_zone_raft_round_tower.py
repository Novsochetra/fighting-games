"""The moat's round eight-sided tower as it is seen from farther off, drawn afresh for each size, pixel by pixel, never
scaled down: its eroded tiers under rolled ledges, the leaf gable over its door, its right third in blue-teal shade.
The old moat's ferry comes in to it (`raft_tower`, in raft-mid); from the forest it stands smaller still (`far_tower`,
raft-tower-far.png). The moat's own picture of it is sp_zone_moat_tower.py: change it there and these follow by hand.

    ~/ComfyUI-Installs/ComfyUI/ComfyUI/.venv/bin/python3 sp_zone_raft_round_tower.py     raft-tower-far.png
"""
from dataclasses import dataclass, field

import numpy as np

from sp_layers_west_kit import finished, hazed, image
from sp_layers_west_moat import SKY
from sp_zone_raft_round_age import crown, seeded, weathered
from sp_zone_raft_round_parts import door, gable, porch, relief, shoulder, wall, wings

# from the sun to the deepest tone: the sunlit side's brick, the front's, the shaded side's, sandstone, moss, a dark opening
RAMPS = np.array([
    [(244, 214, 162), (236, 182, 128), (228, 152, 104), (194, 120, 86), (142, 90, 74), (84, 66, 64)],
    [(238, 188, 134), (228, 148, 100), (212, 122, 82), (172, 98, 72), (124, 76, 68), (76, 60, 62)],
    [(118, 122, 116), (84, 98, 102), (64, 84, 94), (54, 70, 80), (46, 56, 64), (38, 46, 54)],
    [(248, 240, 194), (228, 206, 158), (190, 164, 124), (142, 122, 94), (96, 84, 72), (58, 62, 60)],
    [(208, 188, 124), (172, 150, 96), (132, 120, 80), (98, 98, 70), (70, 76, 64), (50, 60, 58)],
    [(236, 160, 84), (176, 96, 60), (122, 70, 56), (74, 52, 54), (48, 44, 52), (40, 42, 50)],
], float)


@dataclass
class Plan:
    """one size of it: `tiers` from the crown down, each the first row of its shoulder, the shoulder's half width row by
    row, and the last row of the wall under it; `course` rows to a course of brick"""
    size: tuple
    middle: int
    crown: tuple
    tiers: list
    course: int
    porches: list
    gable: tuple
    door: tuple
    reliefs: tuple = ()
    wings: tuple = ()
    moss: list = field(default_factory=list)
    gone: list = field(default_factory=list)
    streaks: list = field(default_factory=list)


class Sheet:
    """a tone (0 the lightest) on a ramp for every pixel, so shade and age are laid over what is drawn"""

    def __init__(self, plan):
        width, height = plan.size
        self.plan, self.ramp, self.tone = plan, np.full((height, width), -1), np.zeros((height, width))

    def inside(self, dx, y):
        return 0 <= y < self.ramp.shape[0] and 0 <= self.plan.middle + dx < self.ramp.shape[1]

    def put(self, dx, y, ramp, tone):
        if self.inside(dx, y):
            self.ramp[y, self.plan.middle + dx], self.tone[y, self.plan.middle + dx] = ramp, tone

    def shade(self, dx, y, more):
        if self.inside(dx, y):
            self.tone[y, self.plan.middle + dx] += more

    def clear(self, dx, y):
        if self.inside(dx, y):
            self.ramp[y, self.plan.middle + dx] = -1

    def picture(self):
        steps = np.clip(np.rint(self.tone), 0, 5).astype(int)
        solid = self.ramp >= 0

        return image(np.dstack([RAMPS[self.ramp, steps] * solid[..., None], solid * 255.0]))


RAFT = Plan(
    size=(64, 84), middle=31, crown=(7, 11), course=3,
    tiers=[
        (7, (13, 14), 12), (13, (15, 17, 18), 22), (23, (19, 21, 22, 23), 33), (34, (24, 26, 27, 27, 25, 27), 83),
    ],
    porches=[(0, 9, 12, 2), (-10, 10, 12, 1), (10, 10, 12, 1), (0, 17, 21, 3), (-13, 18, 21, 2), (13, 18, 21, 2),
             (0, 28, 32, 3), (-17, 28, 32, 2), (17, 28, 32, 2)],
    gable=(33, 54, 12), door=(49, 55, 83, 4), reliefs=((-19, 53, 74), (19, 53, 74)), wings=(27, 44, 60),
    moss=[(-15, 15, 5, 2), (-21, 25, 6, 3), (6, 25, 4, 2), (-27, 36, 6, 3), (15, 36, 6, 4)],
    gone=[(-24, 46, 3), (-22, 80, 4), (15, 47, 2), (22, 47, 3), (22, 78, 3), (-24, 68, 2)],
    streaks=[(-25, 41, 12), (-16, 41, 9), (16, 41, 12), (24, 41, 9), (-14, 27, 5), (12, 27, 5)],
)
FAR = Plan(
    size=(42, 54), middle=20, crown=(4, 7), course=2,
    tiers=[(4, (9,), 7), (8, (10, 11), 13), (14, (12, 14), 20), (21, (15, 17, 17), 53)],
    porches=[(0, 6, 8, 1), (0, 11, 13, 1), (-8, 11, 13, 1), (8, 11, 13, 1), (0, 17, 20, 2), (-10, 17, 20, 1), (10, 17, 20, 1)],
    gable=(21, 34, 7), door=(32, 35, 53, 2), reliefs=((-12, 33, 46), (12, 33, 46)), wings=(17, 28, 38),
    moss=[(-13, 15, 4, 2), (4, 22, 4, 2), (-17, 22, 4, 2)],
    gone=[(-15, 29, 2), (10, 29, 2)],
    streaks=[(-15, 25, 6), (-9, 25, 5), (9, 25, 6), (15, 25, 5)],
)


def drawn(plan):
    out = Sheet(plan)
    for top, halves, foot in plan.tiers:
        wall(out, top + len(halves), foot, halves[-1])
        shoulder(out, top, halves)

    wings(out)
    crown(out)
    for each in plan.porches:
        porch(out, *each)

    for each in plan.reliefs:
        relief(out, *each)

    weathered(out)
    gable(out)
    door(out)
    seeded(out)

    return out.picture()


def raft_tower():
    return hazed(drawn(RAFT), SKY, 0.13, foot=0.05)


def far_tower(share=0.3, air=(226, 214, 180)):
    # `air`: the light it stands in from the forest, gold where the raft's is blue
    return hazed(drawn(FAR), air, share, foot=0.08)


if __name__ == '__main__':
    print('raft-tower-far', finished(far_tower(), 'raft-tower-far').size)
