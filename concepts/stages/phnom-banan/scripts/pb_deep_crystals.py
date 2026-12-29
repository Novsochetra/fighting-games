"""The Deep's crystals, cut out of their painting (chatgpt/crystals): the stone they stand in toned to the cave's own
(pb_deep_tones.py), the gems deeper, then the pixels and colours by the user's Pixelize. After that only a line of light
runs over each, in the brightest colours it has.

    ~/flux3-env/bin/python -B pb_deep_crystals.py       # writes dress/dp-crystal-*.png
"""
import numpy as np

from pb_art import save
from pb_deep_tones import rock_of
from pb_one_sheet import pixelized
from pb_deep_cuts import CRYSTALS, crop_of
from pb_zone_deep_tones import luminance, pictured, rgb

STEPS = [0, 62, 104, 146, 184, 218, 255]
GEMS = {
    'aqua': ['11303a', '1b4e5a', '27737c', '3f9b9c', '71c4b9', 'aee6d9', 'effff6'],
    'honey': ['34221a', '65401f', '9c6426', 'cd9138', 'eec063', 'fbe3a2', 'fffbe6'],
}
COLOURS = 14
GLINTS = 5
# how many rows from the top are stone, whatever their colour
HELD = 12


def ramped(light, tone):
    colours = np.array([rgb(one) for one in GEMS[tone]], float)

    return np.stack([np.interp(light, STEPS, colours[:, channel]) for channel in range(3)], -1)


def crystal(name):
    values, spots = crop_of('crystals', CRYSTALS[name])
    light = luminance(values)
    spread = values[..., :3].max(-1).astype(int) - values[..., :3].min(-1)
    stone = (spread < 26) & (light < 125)
    stone[:HELD * spots if name.endswith('hang') else 0] = True
    values[..., :3] = np.where(stone[..., None], rock_of(light * 1.15), ramped(light, name.split('-')[0])).clip(0, 255)

    return values


def glinting(picture):
    """The crystal at rest, then a slanting line of light over its faces."""
    values = np.asarray(picture)
    light = luminance(values)
    high, low = values[..., :3].max(-1).astype(int), values[..., :3].min(-1).astype(int)
    faces = (values[..., 3] > 0) & (high - low > 40) & (light > 60)
    bright, brightest = [values[faces][order, :3] for order in np.argsort(light[faces])[[-len(light[faces]) // 12, -1]]]
    rows, columns = np.indices(light.shape)
    reach = values.shape[1] + values.shape[0] // 2
    frames = [values]
    for step in range(1, GLINTS + 1):
        out, band = values.copy(), columns + rows // 2 - round(reach * step / (GLINTS + 1))
        out[faces & (band >= 0) & (band < 4), :3] = bright
        out[faces & (band >= 0) & (band < 2) & (light > 100), :3] = brightest
        frames.append(out)

    return frames


def sized(boxes):
    return [(right - left, bottom - top) for left, top, right, bottom in boxes]


def build():
    for tone in GEMS:
        names = [name for name in CRYSTALS if name.startswith(tone)]
        parts = zip([pictured(crystal(name)) for name in names], sized(CRYSTALS[name][0] for name in names))
        for name, picture in zip(names, pixelized(f'deep-crystals-{tone}', list(parts), COLOURS)):
            for number, frame in enumerate(glinting(picture)):
                save(pictured(frame), f'dress/dp-crystal-{name}-{number}.png')


if __name__ == '__main__':
    build()
