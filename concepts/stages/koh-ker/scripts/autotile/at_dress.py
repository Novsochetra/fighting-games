"""Koh Ker's small dressing set on the autotile tops: each standing piece (`rd-` road, `mt-` moat,
`tr-` lower tiers, `tp-` upper tiers, `sm-` summit) gets a contact shadow in a new
last row, falling a pixel to the right of its foot as the sun is on the upper left, and a few
blades of its zone's own grass in front of its foot, so it stands in the mat and not on it.

    python3 at_dress.py   rewrites assets/backdrops/koh-ker/dress/<piece>.png from the committed ones

It reads every piece from git (HEAD), never from the folder, so it can run again. The game sinks
these pieces 3 px (`GROUND_SINK` in koh-ker-dress.js): the shadow row and 2 px into the mat.
"""
import io
import random
import re
import subprocess

import numpy as np
from PIL import Image

from at_kits import OUT

DRESS = OUT.parent / 'dress'
REPO = OUT.parents[7]
GROUNDED = re.compile(r'^(rd|mt|tr|tp|sm)-')
# in water, hung, set into a face, or a step of its own
LEFT_ALONE = re.compile(r'^(rd-inset|rd-nose|mt-lotus|mt-ripple|mt-foam|tr-hangtuft|sm-hatch)')
# birds that may take wing keep their feet out of the grass
BARE_FOOT = re.compile(r'^mt-egret')
KIT_OF = {'rd': 'earth', 'mt': 'laterite', 'tr': 'sandstone', 'tp': 'upper', 'sm': 'summit'}
SHADOW = np.array([28, 52, 64], dtype=np.uint8)
SHADOW_ALPHA = (150, 90)


def committed(path):
    relative = path.relative_to(REPO).as_posix()
    data = subprocess.run(['git', '-C', str(REPO), 'show', f'HEAD:{relative}'], capture_output=True, check=True).stdout

    return np.asarray(Image.open(io.BytesIO(data)).convert('RGBA'))


def mat_colours(kit):
    atlas = np.asarray(Image.open(OUT / f'kit-auto-{kit}.png').convert('RGBA'))
    mat = atlas[16:19, 16:80].reshape(-1, 4)

    return mat[mat[:, 3] > 0]


def foot(piece):
    solid = piece[..., 3] > 0
    bottom = np.where(solid.any(axis=1))[0][-1]
    columns = np.where(solid[max(0, bottom - 1):bottom + 1].any(axis=0))[0]

    return bottom, columns


def shadowed(piece):
    height, width = piece.shape[:2]
    out = np.zeros((height + 1, width + 2, 4), dtype=np.uint8)
    out[:height, 1:width + 1] = piece
    _, columns = foot(piece)
    if columns.size:
        for x in range(columns[0] + 1, min(width + 2, columns[-1] + 4)):
            alpha = SHADOW_ALPHA[0] if x <= columns[-1] + 1 else SHADOW_ALPHA[1]
            out[height, x] = [*SHADOW, alpha]

    return out


def in_grass(piece, colours, chooser):
    # a few one- and two-pixel blades over the foot, in the mat's own colours
    out = piece.copy()
    bottom, columns = foot(piece[:-1])
    for x in columns:
        if chooser.random() < 0.45:
            tall = chooser.choice((1, 1, 2))
            for dy in range(tall):
                out[bottom - dy, x] = colours[chooser.randrange(len(colours))]

    return out


def dressed(name, piece):
    kit = KIT_OF[name.split('-')[0]]
    chooser = random.Random(re.sub(r'-\d+$', '', name))
    out = shadowed(piece)
    if kit != 'summit' and not BARE_FOOT.match(name):
        out = in_grass(out, mat_colours(kit), chooser)

    return out


def pieces():
    return sorted(path for path in DRESS.glob('*.png') if GROUNDED.match(path.stem) and not LEFT_ALONE.match(path.stem))


if __name__ == '__main__':
    for path in pieces():
        Image.fromarray(dressed(path.stem, committed(path)), 'RGBA').save(path, optimize=True)
        print('dressed', path.stem)
