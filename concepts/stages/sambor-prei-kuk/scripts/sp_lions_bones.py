"""Where the bones of a posed lion are. The paws are set on the ground, not on the body: it moves,
they stay planted, and each leg reaches from the one to the other.
"""
import numpy as np

from sp_lions_paint import CLEAR
from sp_lions_parts import PAD
from sp_lions_warp import between, moved, shift, turn

REST = (0, 0, 0)
LEGS = {'nearFore': 'chest', 'farFore': 'chest', 'nearHind': 'body', 'farHind': 'body'}
# a lifted hind leg draws its hock forward under the haunch, a lifted foreleg its elbow back
DRAWN_IN = {'nearHind': 0.9, 'farHind': 0.9, 'nearFore': -0.35, 'farFore': -0.35}
# a leg may fold or stretch this much before its top slides under the shoulder instead
GIVE = {'nearFore': (0.94, 1.1), 'nearHind': (0.94, 1.1), 'farFore': (0.94, 1.45), 'farHind': (0.94, 1.45)}
# how far of the way down and back a folded hind leg lays its hock
FOLD = 0.35
# the shoulder and the haunch go half the way with their leg, and never more than so many pixels
MUSCLE, FOLLOW = 0.5, 12


def bone_of(change, pivot):
    dx, dy, degrees = change

    return shift(dx, dy) @ turn(degrees, pivot)


def leaning(parent, bone):
    """How far a leg is turned from where the trunk holds it at rest, in degrees."""
    turned = np.linalg.solve(parent, bone)

    return np.degrees(np.arctan2(turned[1, 0], turned[0, 0]))


def sole_of(part):
    """The paw's corners on the ground, heel and toe."""
    rows, columns = np.nonzero(part != CLEAR)
    ground = rows.max() + 1.0
    low = columns[rows >= ground - 2]

    return np.array([[low.min(), ground], [low.max() + 1, ground]])


class Skeleton:
    def __init__(self, rig, parts):
        self.rig = rig
        self.joint = {name: np.asarray(at, float) + PAD for name, at in rig['joints'].items()}
        self.soles = {name: sole_of(parts[name]) for name in LEGS}

    def paw(self, leg, change):
        """The paw turned at its wrist, then lifted so its lowest corner is `lift` over the ground."""
        dx, lift, tilt = change
        wrist = self.joint[leg][1]
        tilted = turn(tilt, wrist)
        lowest = max(moved(tilted, corner)[1] for corner in self.soles[leg])

        return shift(dx, self.rig['ground'] + PAD + 1 - lowest - lift) @ tilted

    def leg_bones(self, leg, paw, *, parent, lift):
        top, wrist = self.joint[leg]
        held, ankle = moved(parent, top) + (DRAWN_IN[leg] * lift, 0), moved(paw, wrist)
        reach, length = np.hypot(*(held - ankle)), np.hypot(*(top - wrist))
        if 'Hind' in leg and reach < length:
            # a folded hind leg lays its hock back and down, it does not poke up
            held = held - (np.sqrt(length ** 2 - reach ** 2) * FOLD, 0)
            reach = np.hypot(*(held - ankle))

        kept = np.clip(reach, *(length * give for give in GIVE[leg]))

        return between((wrist, top), (ankle, ankle + (held - ankle) / reach * kept))

    def bones(self, pose):
        at = self.joint
        body = bone_of(pose.get('body', REST), at['hip'])
        chest = body @ bone_of(pose.get('chest', REST), at['spine'])
        head = chest @ bone_of(pose.get('head', REST), at['neck'])
        mane = chest @ bone_of(pose.get('mane', pose.get('head', REST)), at['neck'])

        tail, curl = pose.get('tail', (0, 0))
        root = body @ turn(tail, at['tail'])

        shut, wide = self.rig['gape']
        gape = shut + pose.get('jaw', 0) * (wide - shut)
        found = {'body': body, 'chest': chest, 'head': head, 'mane': mane, 'tail': root,
                 'curl': root @ turn(curl, at['tail']), 'jaw': head @ turn(gape, at['jaw'])}
        for leg, parent in LEGS.items():
            stand = pose.get(leg, REST)
            found[leg + 'Paw'] = self.paw(leg, stand)
            found[leg] = self.leg_bones(leg, found[leg + 'Paw'], parent=found[parent], lift=stand[1])

        return found

    def swing(self, leg, bones):
        """The bone of the muscle over a leg: it leans with the leg and follows its top, half way."""
        parent, top = bones[LEGS[leg]], self.joint[leg][0]
        pull = moved(bones[leg], top) - moved(parent, top)
        pull *= MUSCLE * min(1, FOLLOW / max(np.hypot(*pull), 1e-6))
        pivot = self.joint['shoulder' if 'Fore' in leg else 'hip']

        return shift(*pull) @ parent @ turn(leaning(parent, bones[leg]) * MUSCLE, pivot)
