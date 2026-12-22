"""The morning the old moat is left in: the forest's gold haze over its first water, which thins as the rafts sail until
the day stands blue over the landing. Each picture here is the day's own (same place, same outline, pixel for pixel) in
the morning's colours, laid over it and faded out by how far the ferry has come (`fadeOut`), so only the light changes.

    ~/ComfyUI-Installs/ComfyUI/ComfyUI/.venv/bin/python3 sp_zone_raft_dawn.py [name ...]
    raft-dawn-sky, -cream, -pale, -far, -mid, -water, -mist, -swell, -haze, -light.png; after raft-far, raft-mid, raft-water and back-moat
"""
import sys

import numpy as np
from PIL import Image

from sp_art import GAME, onto, palette_of, save
from sp_layers_west_kit import FOLDER, image, rgba
from sp_zone_raft_dawn_mist import banks, haze, light, swell

GOLD = np.array((250.0, 228.0, 176.0))
# the day's sky, clouds and far wood, and what each is before the sun has burnt the haze off; the last row is the
# mist the wood stands in
MORNING = [
    ((79, 149, 204), (227, 206, 157)), ((102, 165, 212), (230, 211, 164)), ((130, 185, 218), (232, 216, 171)),
    ((169, 209, 226), (234, 221, 178)), ((194, 223, 232), (242, 226, 180)), ((206, 230, 235), (250, 232, 184)),
    ((218, 235, 237), (252, 238, 194)), ((252, 253, 253), (255, 249, 220)), ((126, 150, 150), (200, 186, 160)),
    ((156, 186, 210), (232, 210, 164)), ((150, 170, 165), (222, 198, 150)), ((135, 130, 85), (214, 184, 126)),
    ((105, 116, 100), (198, 174, 126)), ((184, 202, 193), (246, 226, 178)), ((157, 191, 191), (242, 222, 174)),
]
# gold laid thin over blue is a muddy grey, so between the two the sky is a warm cream and then a pale clear blue, both
# lighter than either
CREAM = [
    (247, 237, 219), (248, 239, 220), (250, 241, 221), (251, 243, 222), (252, 245, 223), (253, 246, 224), (254, 248, 228),
    (255, 254, 246), (220, 209, 187), (236, 225, 203), (224, 213, 185), (206, 191, 147), (188, 177, 145), (242, 233, 206), (238, 229, 205),
]
PALE = [
    (152, 197, 238), (170, 207, 240), (190, 218, 242), (212, 230, 242), (228, 237, 238), (238, 243, 234), (248, 247, 234),
    (255, 255, 252), (178, 192, 188), (196, 212, 218), (186, 198, 184), (164, 156, 110), (140, 146, 122), (212, 220, 204), (194, 212, 206),
]
# the low sun stands in the haze over the wood, left of the middle: its column and row in the sky's picture
SUN = (118, 92)


def turned_to(tones, values):
    """every colour of the day's plate goes the way the colours nearest to it went"""
    day, dawn = np.array([side for side, _ in MORNING], float), np.array(tones, float)
    away = np.linalg.norm(values[..., None, :3] - day, axis=-1)
    weight = 1 / (away + 3) ** 3
    values[..., :3] = (weight[..., None] * dawn).sum(axis=-2) / weight.sum(axis=-1)[..., None]

    return values


def sunlit(values, strength=0.6):
    # rings of light round the sun, each one's edge broken, no disc of its own
    rows, columns = np.indices(values.shape[:2]).astype(float)
    turn = np.arctan2(rows - SUN[1], columns - SUN[0])
    away = np.hypot((columns - SUN[0]) * 0.72, rows - SUN[1]) * (1 + 0.03 * np.sin(turn * 9) + 0.02 * np.sin(turn * 23 + 1))
    broken = ((columns * 7 + rows * 13) % 5) * 0.05
    share = np.floor(np.clip(1 - away / 96, 0, 1) * 7 + broken) / 7 * strength
    values[..., :3] += (np.array((255.0, 246.0, 214.0)) - values[..., :3]) * share[..., None]

    return values


def sky(tones, strength):
    values = turned_to(tones, rgba(Image.open(GAME / FOLDER / 'back-moat.png')))

    return folded_to(image(sunlit(values, strength)), 40)


def folded_to(picture, colours):
    return onto(picture, palette_of([picture], colours))


# the wood's own light and shade once the haze is in it, from its deepest shade to the sun on a leaf
DUSTY = np.array([(92, 92, 86), (150, 134, 108), (206, 178, 130), (246, 224, 174), (255, 247, 214)], float)


def gilded(name, *, share, veil, foot=0.0, width=None, colours=32):
    """`share` of a colour goes to the same light in gold and umber, then `veil` of it to the haze, `foot` more low down"""
    picture = Image.open(GAME / FOLDER / f'{name}.png').convert('RGBA')
    values = rgba(picture.crop((0, 0, width or picture.width, picture.height)))
    light = values[..., :3] @ (0.3, 0.59, 0.11)
    warm = np.stack([np.interp(light, np.linspace(28, 240, len(DUSTY)), DUSTY[:, i]) for i in range(3)], axis=-1)
    values[..., :3] += (warm - values[..., :3]) * share
    down = np.linspace(0, 1, values.shape[0])[:, None, None] ** 2
    values[..., :3] += (GOLD - values[..., :3]) * np.clip(veil + foot * down, 0, 1)
    values[values[..., 3] == 0] = 0

    return folded_to(image(values), colours)


# only as much of each as is on the screen before it has faded
PICTURES = {
    'raft-dawn-sky': lambda: sky([gold for _, gold in MORNING], 0.6),
    'raft-dawn-cream': lambda: sky(CREAM, 0.4),
    'raft-dawn-pale': lambda: sky(PALE, 0),
    'raft-dawn-far': lambda: gilded('raft-far', share=0.7, veil=0.46),
    'raft-dawn-mid': lambda: gilded('raft-mid', share=0.5, veil=0.3, foot=0.14, width=704, colours=36),
    'raft-dawn-water': lambda: gilded('raft-water', share=0.62, veil=0.24),
    'raft-dawn-mist': banks,
    'raft-dawn-swell': swell,
    'raft-dawn-haze': haze,
    'raft-dawn-light': light,
}

if __name__ == '__main__':
    for name in sys.argv[1:] or PICTURES:
        done = PICTURES[name]()
        save(done, f'{FOLDER}/{name}.png')
        print(name, done.size)
