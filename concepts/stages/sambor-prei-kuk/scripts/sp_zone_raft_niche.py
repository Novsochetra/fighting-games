"""The lamp niche in the far bank's face: the moat's own niche (`wall-niche-moat`), old and chipped, with its candles lit
and their light on the stones round it (cut from pass-bank, so it is redone after sp_zone_raft_bank.py), in three frames.

    ~/ComfyUI-Installs/ComfyUI/ComfyUI/.venv/bin/python3 sp_zone_raft_niche.py      dress/raft-niche-0..2.png
"""
import numpy as np
from PIL import Image
from scipy import ndimage

from sp_art import GAME, onto, palette_of, save
from sp_layers_west_kit import image, rgba
from sp_zone_raft_niche_age import aged, overgrown

DRESS = 'backdrops/sambor-prei-kuk/dress'
WAX = [(250, 236, 204), (226, 196, 150), (170, 124, 92)]
FIRE = [(255, 250, 214), (255, 214, 108), (246, 150, 54), (196, 84, 44)]
BACK, WARMED = (34, 38, 46), (112, 58, 44)
# (column, first row of its wax): three of a height of their own, all standing on the niche's floor
CANDLES, FLOOR = [(5, 10), (9, 8), (14, 11)], 14
# each flame's shape in each frame, from its tip down: (columns aside, tone)
FLAMES = [
    [[(0, 2)], [(0, 1), (1, 2)], [(0, 0), (1, 1)]],
    [[(1, 3)], [(1, 2), (0, 2)], [(0, 1), (1, 1)], [(0, 0), (1, 1)]],
    [[(0, 1), (-1, 3)], [(0, 0), (1, 2)]],
]
# how far the light reaches past the niche on each side, where the niche lies in the bank's picture, and the light
MARGIN, IN_BANK, AMBER = 6, (87, 12), np.array((250.0, 172.0, 92.0))


def frame(number):
    out = np.asarray(Image.open(GAME / DRESS / 'wall-niche-moat.png').convert('RGBA')).copy()
    inside = np.s_[3:FLOOR + 1, 4:16]
    rows, columns = np.mgrid[3:FLOOR + 1, 4:16]
    # the back of it glows round the candles, a row wider and narrower as they burn
    near = np.min([np.hypot(columns - x - 0.5, (rows - top + 1) * 0.9) for x, top in CANDLES], axis=0)
    out[inside][near < (3.5, 3.9, 3.3)[number], :3] = WARMED
    out[inside][near >= (3.5, 3.9, 3.3)[number], :3] = BACK
    for i, (x, top) in enumerate(CANDLES):
        for y in range(top, FLOOR + 1):
            out[y, x] = (*WAX[0 if y < FLOOR else 1], 255)
            out[y, x + 1] = (*WAX[1 if y < FLOOR else 2], 255)

        flame = FLAMES[(i + number) % 3]
        for up, row in enumerate(reversed(flame)):
            for aside, tone in row:
                out[top - 1 - up, x + aside] = (*FIRE[tone], 255)

    return out


def on_the_stones(number, niche):
    """the stones beside it in the candles' light: the edge each turns to the niche, and a little of its face"""
    tall, wide = niche.shape[0] + 2 * MARGIN, niche.shape[1] + 2 * MARGIN
    left, top = IN_BANK[0] - MARGIN, IN_BANK[1] - MARGIN
    bank = rgba(Image.open(GAME / DRESS / 'pass-bank.png').convert('RGBA').crop((left, top, left + wide, top + tall)))

    rows, columns = np.mgrid[0:tall, 0:wide]
    down, along = rows - MARGIN - 10, columns - MARGIN - 9.5
    away = np.hypot(np.maximum(np.abs(along) - 9.5, 0), np.maximum(np.abs(down) - 7.5, 0))
    stone = (bank[..., 3] > 0) & (bank[..., :3].mean(axis=-1) > 78)

    # the nearest thing on the way to the niche is a joint, so the light falls on this edge
    ahead = ndimage.map_coordinates(stone.astype(float), [rows - np.sign(down) * (np.abs(down) > 7), columns - np.sign(along) * (np.abs(along) > 9)], order=0)
    reach = MARGIN - (0.4, 0, 0.8)[number]
    share = np.where(stone & (away < reach), np.where(ahead < 0.5, 0.62, 0.2) * (1 - np.floor(away) / (MARGIN + 3)), 0)
    bank[..., :3] += (AMBER - bank[..., :3]) * share[..., None]
    bank[share == 0] = 0

    return bank


def lit(number):
    niche = aged(frame(number).astype(float))
    out = on_the_stones(number, niche)
    middle = out[MARGIN:-MARGIN, MARGIN:-MARGIN]
    middle[niche[..., 3] > 0] = niche[niche[..., 3] > 0]

    return image(overgrown(out, MARGIN))


if __name__ == '__main__':
    frames = [lit(number) for number in range(3)]
    # one palette for the three, so no stone changes its own colour as they burn
    palette = palette_of(frames, 46)
    for number, picture in enumerate(frames):
        save(onto(picture, palette), f'{DRESS}/raft-niche-{number}.png')
    print('raft-niche')
