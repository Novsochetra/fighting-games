"""A painted arm or leg in two, each half turned round its own joint while still big: so it bends where the pose needs
it and keeps the painter's muscles and folds."""
from dataclasses import dataclass

import numpy as np

from bm_raider_kept import turned_pose
from bm_raider_layers import moved, stacked
from bm_raider_poses import RAIDERS


def around(away, degrees):
    """What is so far from a joint, turned round it."""
    turn = np.radians(degrees)

    return np.array([away[0] * np.cos(turn) - away[1] * np.sin(turn), away[0] * np.sin(turn) + away[1] * np.cos(turn)])


@dataclass(frozen=True)
class Halves:
    """`pose` is the picture it is cut from, `joints` its shoulder, elbow and fist or its hip, knee and heel in that
    picture's own pixels, `corners` what is cut for each half."""

    stage: object
    raider: str
    pose: str
    joints: tuple
    corners: tuple

    def on_frame(self, pixel):
        picture = next(picture for picture in RAIDERS[self.raider] if self.pose in picture['poses'])
        foot, floor = picture['poses'][self.pose]

        return np.array([pixel[0] - foot, floor - pixel[1]]) / picture['step']

    def bones(self):
        root, bend, end = map(self.on_frame, self.joints)

        return bend - root, end - bend

    def half(self, which, degrees, joint, place):
        """One half turned so many degrees, one of its joints set down at `place`."""
        middle, corners = self.joints[which], (self.corners[which],)
        layer = self.stage.stood(turned_pose(self.raider, self.pose, degrees, middle, (), corners))

        return moved(layer, *np.round(self.start(which, degrees, joint, place) - self.on_frame(middle)).astype(int))

    def start(self, which, degrees, joint, place):
        """Where a half so turned begins, for one of its joints to be at `place`."""
        return np.subtract(place, around(self.bones()[which], degrees) if joint > which else 0)

    def angles(self, root, end, over):
        """How many degrees each half turns for its end to come to `end`, the bend under the limb or `over` it."""
        first, second = self.bones()
        long, short = np.hypot(*first), np.hypot(*second)
        away = np.subtract(end, root)
        far = np.clip(np.hypot(*away), abs(long - short) + 0.1, long + short - 0.1)
        turn = np.arccos((long**2 + far**2 - short**2) / (2 * long * far)) * (1 if over else -1)
        upper = np.arctan2(away[1], away[0]) + turn
        bend = np.add(root, long * np.array([np.cos(upper), np.sin(upper)]))
        lower = np.arctan2(end[1] - bend[1], end[0] - bend[0])

        return [
            5 * round(float(np.degrees(way - np.arctan2(bone[1], bone[0]))) / 5)
            for way, bone in ((upper, first), (lower, second))
        ]

    def spots(self, root, end, over, *pixels):
        """Where a pixel of the picture on either half is once the limb bends so."""
        for which, degrees, pixel in zip((0, 1), self.angles(root, end, over), pixels):
            away = self.on_frame(pixel) - self.on_frame(self.joints[which])
            yield around(away, degrees) + self.start(which, degrees, 2 * which, (root, end)[which])

    def reaching(self, root, end, over=False):
        """The limb hung from `root` with its fist or heel at `end`."""
        upper, lower = self.angles(root, end, over)

        return stacked(self.half(1, lower, 2, end), (self.half(0, upper, 0, root), False))
