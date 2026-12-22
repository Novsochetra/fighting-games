"""The fig's roots as the lions wake them under the flags (`sprites/fx/spLionRoot.png`): the road's struck root
(`figRoot.png`) in the bark of the fig that grips the terrace, dry brown from its foot up, and only its tips still
burning with the amber that calls it.

    ~/ComfyUI-Installs/ComfyUI/ComfyUI/.venv/bin/python3 sp_zone_terrace_root.py [--look <file>]
"""
import sys

import numpy as np
from PIL import Image

import sp_art as art

FX = art.GAME / 'sprites/fx'
FRAME, FOOT = 96, 98
# the painted root's own colours, and each as bark: its lines, its wood from shade to light, its moss
WOOD = {
    (17, 14, 7): (36, 38, 44), (46, 38, 21): (56, 50, 50), (74, 61, 33): (86, 68, 60), (104, 87, 46): (116, 92, 76),
    (136, 116, 62): (146, 120, 96), (169, 146, 82): (178, 154, 122), (78, 80, 47): (84, 88, 62), (102, 101, 54): (106, 110, 72),
    (131, 124, 69): (138, 134, 90),
}
# the light that runs up it, from the brightest: dry bark at its foot, warmer over its middle, itself at the tip
LIGHT = [(255, 253, 242), (255, 246, 200), (255, 240, 154), (255, 225, 94), (255, 201, 60), (255, 168, 44), (227, 132, 26), (168, 83, 11)]
BARK = [(214, 192, 154), (206, 182, 142), (196, 170, 130), (184, 156, 118), (170, 140, 106), (146, 114, 88), (122, 90, 74), (94, 70, 64)]
WARM = [(244, 222, 164), (238, 206, 140), (230, 190, 116), (222, 174, 98), (206, 152, 84), (184, 124, 70), (152, 96, 62), (116, 74, 56)]
# how far up it each of them starts, give or take a few rows from grain to grain
WARMS, BURNS = 0.56, 0.74
UNEVEN = 0.07


def as_bark(frame, rng):
    """one frame of it, every colour changed whole by how far up the root it lies"""
    rows = np.nonzero(frame[..., 3].any(axis=1))[0]
    top, tall = rows[0], max(24, FOOT - rows[0])
    grain = np.repeat(rng.uniform(-UNEVEN, UNEVEN, FRAME // 3 + 1), 3)[:FRAME]
    out = frame.copy()
    for y, x in zip(*np.nonzero(frame[..., 3])):
        tone = tuple(int(v) for v in frame[y, x, :3])
        up = 1 - (y - top) / tall + grain[x]
        if tone in WOOD:
            out[y, x, :3] = WOOD[tone]
        elif up < BURNS:
            out[y, x, :3] = (BARK if up < WARMS else WARM)[LIGHT.index(tone)]

    return out


def strip():
    root = np.asarray(Image.open(FX / 'figRoot.png').convert('RGBA'))
    rng = np.random.default_rng(12)
    frames = [as_bark(root[:, x:x + FRAME], rng) for x in range(0, root.shape[1], FRAME)]

    return Image.fromarray(np.concatenate(frames, axis=1), 'RGBA')


if __name__ == '__main__':
    roots = strip()
    if '--look' in sys.argv:
        ground = Image.new('RGBA', roots.size, (176, 190, 186, 255))
        ground.alpha_composite(roots)
        ground.resize((roots.width * 2, roots.height * 2), Image.NEAREST).save(sys.argv[-1])
    else:
        roots.save(FX / 'spLionRoot.png', optimize=True)
