"""The low arch over the glowing pool of the Shrine Cave, one piece of a painting (chatgpt/ground/shrine-ways-2) toned to
the cream and teal of the cave's own block, so it stands with the old tiles. The user's Pixelize makes the pixels.

    ~/flux3-env/bin/python -B pb_shrine_arch.py     # writes decks/zsArch80.png
"""
import numpy as np
from PIL import Image

from pb_art import cleared, save
from pb_one_sheet import pixelized
from pb_painted_parts import GROUND, LIGHT, boxes

COLOURS, SIZE = 20, (80, 59)
STEPS = np.linspace(0, 1, 9)


def kinds(values):
    """The painting's cream and its teal, each on its own."""
    solid, cream = values[..., 3] > 0, values[..., 0].astype(int) > values[..., 2].astype(int) + 8

    return solid & cream, solid & ~cream


def ramp(pixels):
    """The colours of one kind from its darkest to its lightest."""
    ordered = pixels[np.argsort(pixels @ LIGHT)]

    return np.array([ordered[round(step * (len(ordered) - 1))] for step in STEPS])


def toned(piece, model):
    """Each kind keeps its order of light and dark, and takes the model's colours for it."""
    values, theirs = np.asarray(piece).astype(float).copy(), np.asarray(model).astype(float)
    for spots, wanted in zip(kinds(values), kinds(theirs)):
        light, steps = values[spots][:, :3] @ LIGHT, ramp(theirs[wanted][:, :3])
        order = np.argsort(np.argsort(light, kind='stable'), kind='stable') / max(len(light) - 1, 1)
        # alike before, alike after
        for shade in np.unique(light.round()):
            order[light.round() == shade] = order[light.round() == shade].mean()
        values[spots, :3] = np.stack([np.interp(order, STEPS, steps[:, channel]) for channel in range(3)], -1)

    return Image.fromarray(values.clip(0, 255).astype(np.uint8), 'RGBA')


def build():
    painted = cleared(Image.open(GROUND / 'shrine-ways-2.png'))
    arch = painted.crop(max(boxes(painted), key=lambda box: box[0]))
    model = cleared(Image.open(GROUND / 'shrine-block.png')).crop((40, 140, 790, 280))
    save(pixelized('shrine-arch', [(toned(arch, model), SIZE)], COLOURS)[0], 'decks/zsArch80.png')


if __name__ == '__main__':
    build()
