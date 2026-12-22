"""The pods of the last islet's tree, swinging a pixel in the wind, each in its own time: cut out of the finished
raft-isles into a layer of their own. `raft-pods-held` is what does not move of them, `raft-pods` (its `flow`) the rest.
Called by sp_zone_raft_isles.py.
"""
import numpy as np
from PIL import Image

from sp_art import save
from sp_layers_west_kit import FOLDER

# each pair of pods in the islets' picture: left, top, right, foot (past the last), and how far on it is in its swing
PODS = [
    ((602, 57, 608, 66), 0.0), ((610, 53, 618, 62), 0.35), ((630, 52, 636, 59), 0.6), ((645, 62, 652, 72), 0.8),
    ((655, 64, 664, 74), 0.15), ((646, 82, 655, 91), 0.5), ((659, 82, 667, 91), 0.95), ((585, 92, 594, 101), 0.25),
]
# where the layer lies in the islets' picture (its `shiftX` and `offsetY` in the scene), and its frames
BOX, FRAMES = (583, 50, 669, 103), 8
# a pod is never this dark: it is the twig behind it
TWIG = 104


def cut_out(values):
    """each pair in a picture of its own, taken out of the islets'"""
    parts = []
    for (left, top, right, foot), late in PODS:
        part = np.zeros_like(values)
        area = np.s_[top:foot, left:right]
        seen = (values[area][..., 3] > 0) & (values[area][..., 0] >= TWIG)
        part[area][seen] = values[area][seen]
        values[area][seen] = 0
        parts.append((part, top, foot, late))

    return parts


def swung(part, top, foot, swing):
    # held where it hangs, it gives way further down
    out = np.zeros_like(part)
    for y in range(top, foot):
        out[y] = np.roll(part[y], round(swing * 1.2 * (y - top) / (foot - top)), axis=0)

    return out


def held(parts):
    # the rows no swing reaches
    out = np.zeros_like(parts[0][0])
    for part, top, foot, _ in parts:
        still = top + (foot - top) // 3
        seen = part[top:still, :, 3] > 0
        out[top:still][seen] = part[top:still][seen]

    return out


def part_of(values):
    left, top, right, foot = BOX

    return values[top:foot, left:right]


def let_swing(islets):
    values = np.asarray(islets).copy()
    parts = cut_out(values)
    frames = []
    for number in range(FRAMES):
        frame = np.zeros_like(values)
        for part, top, foot, late in parts:
            moved = swung(part, top, foot, np.sin((number / FRAMES + late) * 2 * np.pi))
            frame[moved[..., 3] > 0] = moved[moved[..., 3] > 0]

        frames.append(part_of(frame))

    save(Image.fromarray(np.concatenate(frames, axis=1), 'RGBA'), f'{FOLDER}/raft-pods.png')
    save(Image.fromarray(part_of(held(parts)), 'RGBA'), f'{FOLDER}/raft-pods-held.png')

    return Image.fromarray(values, 'RGBA')
