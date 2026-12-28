"""The Crate Bearer's four sheets: with his crate sound, cracked and split, and bare-handed."""
import numpy as np

import bc_crater_bare as bare
import bc_crater_moves as armed
from bc_crater_parts import crater_parts
from bc_pieces import labelled
from bc_raider_body import frame
from bc_raider_crate import crate, handle, hook, sack
from bc_raider_cut import picture
from bc_raider_draw import on_frame, smear
from bc_raider_inks import CRATER

STEP = 5.7
SIZE = (160, 96)


def behind(harm):
    def draw(pose):
        if not pose.crate:
            return []
        x, up, tilt = pose.crate
        at = on_frame((x, up), STEP)

        return [crate(SIZE, at, tilt, harm), handle(SIZE, at, tilt)]

    return draw


def held(pose):
    layers = []
    if pose.smear:
        # the hook's wake, round his shoulder
        layers.append(smear(SIZE, on_frame((0, 214), STEP), pose.smear, 22, 91, 20))
    if pose.hook:
        x, up, angle = pose.hook
        layers.append(hook(SIZE, on_frame((x, up), STEP), angle))
    if pose.sack:
        layers.append(sack(SIZE, on_frame(pose.near_hand, STEP, (1, -4))))

    return layers


def painting(name, left, right, origin, bottom=None, largest=False):
    """A pose painted whole, without the ground line the painter drew under it."""
    pixels = picture(name)
    only = np.zeros_like(pixels)
    only[:bottom, left:right] = pixels[:bottom, left:right]
    if largest:
        labels, count = labelled(only[..., 3] > 0)
        best = max(range(1, count + 1), key=lambda label: (labels == label).sum())
        only[labels != best] = 0

    return only, origin


def sheets():
    parts = crater_parts()
    out = []
    for harm, name in enumerate(('crater', 'craterCracked', 'craterSplit')):
        out.append((name, crated(parts, harm), CRATER, STEP))
    out.append(('craterBare', bare.strips(parts, painting), CRATER, STEP))

    return out


def crated(parts, harm):
    def made(pose):
        return frame(parts, pose, held, behind(harm))

    thrown = painting('crate-fight', 1370, 1690, (1530, 530), bottom=520)
    lying = painting('crate-fight', 1686, 2160, (1915, 546))

    return {
        'idle': [made(pose) for pose in armed.idle()],
        'walk': [made(pose) for pose in armed.walk()],
        'attack': [made(pose) for pose in armed.ATTACK],
        'hurt': [made(pose) for pose in armed.HURT],
        'ko': [made(armed.HURT[0]), ('painted', thrown, -14), ('painted', thrown, 0),
               ('painted', thrown, 14), ('painted', thrown, 26), ('painted', thrown, 44),
               ('painted', lying, 0, -2), ('painted', lying, 0), ('painted', lying, 0)],
        'push': [made(pose) for pose in armed.PUSH],
        'toss': [made(pose) for pose in armed.TOSS],
        'block': [made(pose) for pose in armed.BLOCK],
        'getup': [made(pose) for pose in armed.getup()],
        'hop': [made(pose) for pose in armed.hop()],
    }
