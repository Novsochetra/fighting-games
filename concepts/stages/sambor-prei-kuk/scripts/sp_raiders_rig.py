"""Where a painting's pieces stand on a sheet's cell, and how they ride on a body that leans, sinks
and turns about its hip."""
import numpy as np

from sp_raiders_cell import check_cloth, draw, lay, stamp, turned, turned_whole
from sp_raiders_props import baked_brick


class Rig:
    def __init__(self, parts, size, per, foot, foot_at, hip):
        self.parts, self.size, self.per = parts, size, per
        self.foot, self.foot_at, self.hip = np.array(foot, float), np.array(foot_at, float), np.array(hip, float)

    def at(self, point):
        return self.foot_at + (np.array(point, float) - self.foot) / self.per

    def riding(self, point, sway):
        """where a point of the painting goes on a body swayed by (across, down, turn)"""
        across, down, turn = sway
        hip = self.at(self.hip)

        return hip + turned(turn) @ (self.at(point) - hip) + (across, down)

    def put(self, cell, name, sway=(0, 0, 0), pivot=None, turn=0, nudge=(0, 0), **more):
        """a piece set on the swayed body by its own `pivot`, then turned about it by `turn`"""
        pivot = self.hip if pivot is None else pivot
        at = self.riding(pivot, sway) + nudge
        self.set_down(cell, name, at=at, pivot=pivot, turn=sway[2] + turn, **more)

    def set_down(self, cell, name, **pose):
        """a piece set on the cell by itself"""
        layer = draw(self.parts[name], self.size, {'per': self.per, **pose})
        lay(cell, check_cloth(layer, pose['at']) if name == 'head' else layer)

    def limb(self, cell, name, shoulder, arm, turn, scale=1):
        """an arm of its own hung from `shoulder` on the cell, turned from hanging straight down
        (forward is negative); returns where its hand is"""
        joint, hand = (np.array(point, float) for point in arm)
        self.set_down(cell, name, at=shoulder, pivot=joint, turn=turn, scale=scale)

        return np.array(shoulder) + turned(turn) @ (hand - joint) / self.per * scale

    def reach(self, cell, name, shoulder, arm, target, longest=1.12):
        """an arm of its own from `shoulder` out to `target`, foreshortened when that is near"""
        joint, hand = (np.array(point, float) for point in arm)
        hanging, wanted = (hand - joint) / self.per, np.array(target, float) - shoulder
        turn = np.degrees(np.arctan2(wanted[1], wanted[0]) - np.arctan2(hanging[1], hanging[0]))
        scale = np.clip(np.hypot(*wanted) / np.hypot(*hanging), 0.7, longest)

        return self.limb(cell, name, shoulder, arm, turn, scale)

    def legs(self, cell, across=0, down=0):
        """planted legs whose hip follows the body: they lean over and fold a little as it sinks"""
        height = (self.foot[1] - self.hip[1]) / self.per
        self.set_down(cell, 'legs', at=self.foot_at, pivot=self.foot, lean=across / (height - down),
                      stretch=(1, (height - down) / height))

    def brick(self, cell, at, turn=0):
        stamp(cell, turned_whole(baked_brick(), turn), at)
