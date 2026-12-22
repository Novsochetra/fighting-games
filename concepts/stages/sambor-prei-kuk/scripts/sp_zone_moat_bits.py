"""Small pieces of the Moat and Causeway zone alone:

    dress/mo-niche.png        the moat's candle niche set in laterite, darker than its candles
    dress/mo-gate-door.png    the north gate's doorway in depth: a dark passage, the ravine at its far end
                              (sp_zone_moat_gate.py) and its light along the floor; laid over `north-gate` at the same place, so it is
                              as big as that picture
    dress/mo-grip-nests.png   the roots of the nest tree over the lip of the stone it grew on

and what the small things of the dress were redrawn as, for the scripts that make them: `incense_pot`
(sp_dress.py), `unblacked` (sp_life.py's dragonfly, sp_breakables.py's rack).

    ~/ComfyUI-Installs/ComfyUI/ComfyUI/.venv/bin/python3 sp_zone_moat_bits.py
"""
import numpy as np
from PIL import Image

from sp_zone_moat_gate import DARK, TONES, passage, plain_gate
from sp_zone_moat_lib import FLAME, GAME, own_palette, rgb, save

DRESS = GAME / 'dress'
# the niche's pale cool stones, each to a laterite tone of the same rank
NICHE_TONES = {'968e78': '#6c3a30', 'c4ba9c': '#9c4f3d', 'decca4': '#a7664d', '545854': '#3a2427'}
# the north gate's doorway: its mouth, and the far door seen through it
MOUTH = {'382a29', '312725', '44302f', '5b3936'}
FAR = {'92553f', '814c3f', '8b5041'}
DOOR_BOX = (30, 53, 46, 92)
HOT = ['#2e2028', '#4a2a24', '#7a3a20', '#a8501c', '#c8702e', '#f0a45a', '#ffe0a8', '#ffeccc']


def hexed(values):
    return np.array([['%02x%02x%02x' % tuple(pixel[:3]) for pixel in row] for row in values])


def niche():
    values = np.asarray(Image.open(DRESS / 'wall-niche-moat.png').convert('RGBA')).astype(np.float64)
    names = hexed(values.astype(np.uint8))
    for old, new in NICHE_TONES.items():
        values[names == old, :3] = rgb(new)

    return values


def gate_door():
    gate = np.asarray(plain_gate()).astype(np.float64)
    names = hexed(gate.astype(np.uint8))
    left, top, right, bottom = DOOR_BOX
    seen = passage(right - left, bottom - top)
    out = np.zeros_like(gate)
    for y in range(top, bottom):
        for x in range(left, right):
            inside = names[y, x] in MOUTH | FAR
            # a pixel or two of the door's own dirt lie inside it
            if inside or (names[y, x - 1] in MOUTH | FAR and names[y, x + 1] in MOUTH | FAR):
                out[y, x] = seen[y - top, x - left]

    # the light comes on out over the sill and up the jamb it strikes
    solid = gate[..., 3] > 0
    for y, x, tone in [(bottom, x, 5) for x in range(left + 4, right - 2)] + [(bottom + 1, x, 5) for x in range(left + 1, right + 1)]:
        if solid[y, x]:
            out[y, x] = (*rgb(HOT[tone]), 255)

    return out


BARK = ['#2f3638', '#54524a', '#7c776c', '#aaa290']
# each root from under the trunk out along the stone and down its face: (x, y) in the picture, thick to thin
ROOTS = [
    [(20, 0), (13, 3), (6, 4), (2, 7), (1, 12)], [(22, 0), (20, 6), (15, 9), (14, 19)], [(27, 0), (34, 3), (40, 5), (45, 6)],
    [(25, 1), (27, 7), (32, 11), (31, 22)],
]


def grip():
    """thick where it leaves the trunk, thin where it feels its way down the stone; lit along its upper side"""
    values = np.zeros((26, 48, 4))
    for points in ROOTS:
        path = [(x0 + (x1 - x0) * i / 12, y0 + (y1 - y0) * i / 12) for (x0, y0), (x1, y1) in zip(points, points[1:]) for i in range(12)]
        for i, (x, y) in enumerate(path):
            half = max(0.6, 2.3 * (1 - i / len(path)))
            for dy in range(int(np.floor(-half)), int(np.ceil(half)) + 1):
                for dx in range(int(np.floor(-half)), int(np.ceil(half)) + 1):
                    row, column = round(y) + dy, round(x) + dx
                    if dx * dx + dy * dy <= half * half + 0.5 and 0 <= row < 26 and 0 <= column < 48:
                        step = 3 if dy + dx < -half * 0.7 else 2 if dy + dx < half * 0.4 else 1
                        values[row, column] = (*rgb(BARK[step]), 255)

    solid = values[..., 3] > 0
    under = np.zeros_like(solid)
    under[1:, 1:] = solid[:-1, :-1] & ~solid[1:, 1:]
    values[under] = (*rgb(BARK[0]), 255)

    return values


STICKS = [(6, 1, '#8a6a4a'), (9, -1, '#6c4a38'), (12, 0, '#a07a50'), (8, 3, '#8a6a4a')]


def incense_pot(cut):
    """the painting's black prongs as what they were meant for: thin brown sticks, their tips alight,
    a thread of smoke off them"""
    values = np.asarray(cut.convert('RGBA')).astype(np.float64)
    light = values[..., :3].sum(axis=2)
    rim = next(y for y in range(values.shape[0]) if (light[y][values[y, :, 3] > 0] > 200).sum() > values.shape[1] * 0.35)
    values[:rim] = 0
    middle = values.shape[1] // 2 - 1
    for i, (x, lean, tone) in enumerate(STICKS):
        foot = middle - 9 + x
        top = 3 + i * 2 % 5
        for y in range(top, rim + 1):
            column = foot + round(lean * (rim - y) / rim)
            values[y, column] = (*rgb(tone), 255)

        values[top, foot + round(lean * (rim - top) / rim)] = (*rgb('#ffb050'), 255)
        values[top + 1, foot + round(lean * (rim - top - 1) / rim)] = (*rgb('#c8602a'), 255)

    for y, x in ((2, middle - 2), (1, middle - 1), (0, middle - 1)):
        values[y, x] = (*rgb('#d8ccb0'), 255)

    return Image.fromarray(values.astype(np.uint8), 'RGBA')


def unblacked(cut, darkest='#23343b', floor=70, gold=False):
    """no black in it: its darkest tones to the zone's blue-teal, and what shone yellow to dry gold"""
    values = np.asarray(cut.convert('RGBA')).astype(np.float64)
    solid = values[..., 3] > 0
    light = values[..., :3] @ (0.3, 0.59, 0.11)
    deep = solid & (light < floor)
    share = (light[deep] / floor)[:, None]
    values[deep, :3] = np.array(rgb(darkest)) * (1 - share) + np.array(rgb('#4d5048')) * share
    if gold:
        red, blue = values[..., 0], values[..., 2]
        loud = solid & (red > 150) & (red - blue > 70)
        values[loud, :3] = values[loud, :3] * 0.5 + np.array(rgb('#b08a5e')) * 0.5 * (light[loud, None] / 165)
        pale = solid & (light > 200)
        values[pale, :3] *= (0.9, 0.86, 0.78)

    return Image.fromarray(np.clip(values, 0, 255).round().astype(np.uint8), 'RGBA')


if __name__ == '__main__':
    save(niche(), 'mo-niche', own_palette(FLAME + HOT + ['#4a2a20', '#8a6a4a', '#9ac0a8']))
    save(gate_door(), 'mo-gate-door', own_palette(HOT + DARK + list(TONES.values())))
    save(grip(), 'mo-grip-nests', own_palette(BARK))
