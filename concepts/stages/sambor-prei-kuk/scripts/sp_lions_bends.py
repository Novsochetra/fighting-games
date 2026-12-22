"""Which bones each point of a part follows, and how much of each: a weight that runs smoothly from
one bone to the next is what bends a joint without a tear.

Every `on_...` gives a function from points to (bone, weights) pairs, for sp_lions_warp.bent.
"""
import numpy as np

from sp_lions_bones import Skeleton
from sp_lions_parts import PAD
from sp_lions_warp import smooth


class Bends(Skeleton):
    def joints_at(self, name, bones):
        name = name.removesuffix('Top')

        return getattr(self, 'on_' + name, self.on_leg)(name, bones)

    def on_leg(self, name, bones):
        wrist = self.joint[name][1][1]

        def weights(_x, y):
            paw = smooth(y, wrist - 5, wrist + 1)

            return [(bones[name + 'Paw'], paw), (bones[name], 1 - paw)]

        return weights

    def on_nearHind(self, name, bones):
        """The hock's knob stands above its joint: up there it is the haunch's, not the leg's."""
        hock = self.joint[name][0][1]
        thigh = self.swing(name, bones)
        below = self.on_leg(name, bones)

        def weights(x, y):
            own = smooth(y, hock - 15, hock + 2)

            return [(thigh, 1 - own), *((bone, part * own) for bone, part in below(x, y))]

        return weights

    def on_trunk(self, _name, bones):
        start, end = (x + PAD for x in self.rig['spineAcross'])

        def weights(x, _y):
            front = smooth(x, start, end)

            return [(bones['chest'], front), (bones['body'], 1 - front)]

        return weights

    def muscle(self, leg, bones):
        """The shoulder or the haunch: its top is the trunk's skin, its bottom goes with the leg."""
        start, end = (row + PAD for row in self.rig['muscles'][leg])
        swing, skin = self.swing(leg, bones), self.on_trunk(leg, bones)

        def weights(x, y):
            pulled = smooth(y, start, end)

            return [*((bone, part * (1 - pulled)) for bone, part in skin(x, y)), (swing, pulled)]

        return weights

    def on_shoulder(self, _name, bones):
        return self.muscle('nearFore', bones)

    def on_haunch(self, _name, bones):
        return self.muscle('nearHind', bones)

    def on_skull(self, _name, bones):
        start, end = (x + PAD for x in self.rig['maneAcross'])

        def weights(x, _y):
            back = smooth(-x, -start, -end)

            return [(bones['mane'], back), (bones['head'], 1 - back)]

        return weights

    def on_tail(self, _name, bones):
        root = self.joint['tail'][0]

        def weights(x, _y):
            end = smooth(-x, -root, 18 - root)

            return [(bones['curl'], end), (bones['tail'], 1 - end)]

        return weights

    def on_jaw(self, _name, bones):
        return lambda x, _y: [(bones['jaw'], np.ones_like(x))]

    on_tongue = on_jaw

    def on_mouth(self, _name, bones):
        return lambda x, _y: [(bones['head'], np.ones_like(x))]
