"""Turns the poses into frames, with the weight a stiff puppet lacks: the mane follows the head a
frame late, so its curls drag behind every move and swing on when it stops."""
import numpy as np

from sp_lions_bones import REST
from sp_lions_tidy import tidied
from sp_lions_warp import moved

# of the head's last move the mane has still to make up this much, and never more than so many pixels
LATE, MOST = 0.45, 2.5


def dragged(puppet, poses, loops):
    """The poses with the mane's place written in."""
    neck = puppet.bends.joint['neck'] + (-8, -20)
    places = [moved(puppet.bends.bones({**pose, 'mane': pose.get('head', REST)})['head'], neck) for pose in poses]
    out = []
    for i, pose in enumerate(poses):
        before = places[i - 1] if i or loops else places[i]
        dx, dy = np.clip((before - places[i]) * LATE, -MOST, MOST)
        x, y, turned = pose.get('head', REST)
        out.append({**pose, 'mane': (x + dx, y + dy, turned)})

    return out


def frames_of(puppet, poses, loops=False):
    return [tidied(puppet.drawn(pose)) for pose in dragged(puppet, poses, loops)]
