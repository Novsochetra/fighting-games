"""The skies of the western zones: back-forest (two aeroplane trails painted out), back-moat, back-ravine
(the same morning gone white with heat).

    ~/ComfyUI-Installs/ComfyUI/ComfyUI/.venv/bin/python3 sp_layers_west_plates.py [name ...]
"""
import sys

import numpy as np
from PIL import Image

from sp_art import onto, painting, palette_of, save
from sp_layers_west_clouds import new_clouds
from sp_layers_west_kit import FOLDER, rgba

SIZE = (504, 216)
HAZE = (244, 240, 220)
TRAIL_ROWS = 190


def without_trails(picture):
    # above the trees the sky is one smooth sweep of light: it is fitted to what is no trail, then laid whole
    values = np.asarray(picture).astype(float)
    ys, xs = np.mgrid[0:TRAIL_ROWS, 0:values.shape[1]]
    down, across = ys / TRAIL_ROWS, xs / values.shape[1]
    terms = np.stack([down ** i * across ** j for i in range(4) for j in range(4 - i)], axis=2)
    sky = values[:TRAIL_ROWS]
    clear = np.ones(sky.shape[:2], bool)
    for _ in range(6):
        fit = terms @ np.linalg.lstsq(terms[clear][::7], sky[clear][::7], rcond=None)[0]
        clear = np.abs(sky - fit).mean(axis=2) < 5

    blend = np.clip((TRAIL_ROWS - ys[..., None]) / 14, 0, 1)
    values[:TRAIL_ROWS] = fit * blend + sky * (1 - blend)

    return Image.fromarray(np.clip(np.rint(values), 0, 255).astype(np.uint8))


def without_horizon(picture, row, reach=60):
    # the painted woods stand in the layers now: from this row down the sky only pales into the haze, so no
    # dark crown of the plate is left hanging over them
    values = np.asarray(picture).astype(float)
    last = values[row - reach:row].mean(axis=(0, 1))
    down = np.clip(np.arange(len(values) - row) / 60, 0, 1)[:, None, None]
    edge = np.median(values[row - 6:row], axis=0)[None]
    values[row:] = edge + (last * 0.4 + np.array(HAZE) * 0.6 - edge) * down
    # what little cloud the last rows held goes with it
    values[row - reach:row] += (values[row] - values[row - reach:row]) * np.linspace(0, 1, reach)[:, None, None]

    return Image.fromarray(np.clip(np.rint(values), 0, 255).astype(np.uint8))


# raw boxes of the plate's own palms, dark crowns that would hang over the layers' woods
PALMS = [(346, 404, 414, 660), (450, 420, 506, 660), (1210, 404, 1268, 660)]


def without_palms(picture, beside=74):
    # the same rows a little further on take their place
    values = np.asarray(picture).copy()
    for left, top, right, bottom in PALMS:
        values[top:bottom, left:right] = values[top:bottom, left - beside:right - beside]

    return Image.fromarray(values)


def raised(picture, share):
    # the clouds stand over the trees, not behind them: the foot row runs on down
    values = np.asarray(picture)
    rows = round(len(values) * share)

    return Image.fromarray(np.concatenate([values[rows:], np.repeat(values[-1:], rows, axis=0)]))


def plate(picture, colours=40):
    small = picture.resize(SIZE, Image.Resampling.LANCZOS).convert('RGBA')

    return onto(small, palette_of([small], colours)).convert('RGB')


def heated(picture, top=(222, 244, 240), low=(255, 248, 226), share=(0.62, 0.84)):
    # paler toward the horizon, where the dust stands
    values = rgba(picture)[..., :3]
    down = np.linspace(0, 1, len(values))[:, None, None]
    haze = np.array(top) + (np.array(low) - np.array(top)) * down
    values += (haze - values) * (share[0] + (share[1] - share[0]) * down)

    return Image.fromarray(np.rint(values).astype(np.uint8))


PLATES = {
    'back-forest': lambda: plate(without_horizon(without_trails(painting('sp-sky-forest')), 296)),
    'back-moat': lambda: new_clouds(plate(raised(without_palms(painting('sp-sky-moat')), 0.2))),
    'back-ravine': lambda: plate(heated(raised(without_palms(painting('sp-sky-moat')), 0.12))),
}

if __name__ == '__main__':
    for name in sys.argv[1:] or PLATES:
        save(PLATES[name](), f'{FOLDER}/{name}.png', 40)
