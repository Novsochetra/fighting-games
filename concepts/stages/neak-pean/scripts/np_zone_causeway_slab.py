"""The paving slab tipped into the landing's gap (`cw-slab`), out of ../chatgpt/rework/cw-props.png. The painter
set it on a plate of stone: the road is its ground, so the plate goes.
Run: PYTHONDONTWRITEBYTECODE=1 ~/flux3-env/bin/python np_zone_causeway_slab.py"""
import numpy as np
from PIL import Image

from np_art import MISSION, painting, pieces, save, trimmed
from np_fit import folded, shrunk
from np_settle import settled
from np_zone_causeway_painted import tinted

# the painter's own pixels are two of the file's, whatever the order asked for
OWN = 768
# the rows of its plate
PLATE = (31, 36)
# how much smaller it stands in the game than on the painter's own pixels
SMALLER = 0.6
COLOURS, NEAR = 22, 0.025
# a tone of the gate's stone for each light, and how far a colour goes to it
STONE, SHARE = {44: (38, 46, 45), 112: (122, 110, 92), 184: (200, 185, 140)}, 0.88
MOSS = np.array((0.8, 0.94, 0.72))


def beside(picture):
    """The painting's rosy stone in the tones of the stone next to it here; moss stays moss."""
    raw = np.asarray(picture).astype(float)
    colours = np.asarray(tinted(picture)).astype(float)
    light = colours[..., :3] @ (0.3, 0.59, 0.11)
    there = np.stack([np.interp(light, [*STONE], [tone[i] for tone in STONE.values()]) for i in range(3)], axis=-1)
    colours[..., :3] += (there - colours[..., :3]) * SHARE
    red, green, blue, alpha = np.moveaxis(raw, -1, 0)
    moss = (green - blue > 24) & (green > red * 0.76) & (light < 150)
    colours[moss, :3] = (raw[..., :3] * MOSS)[moss]
    colours[alpha == 0] = 0

    return Image.fromarray(np.clip(colours, 0, 255).round().astype(np.uint8))


def slab():
    painted = pieces(painting(str(MISSION / 'chatgpt/rework/cw-props.png'), width=OWN, colours=56), gap=2, smallest=60, rows=True)[3]
    bare = np.asarray(painted).copy()
    bare[slice(*PLATE)] = 0
    toned = beside(Image.fromarray(bare))

    return trimmed(settled(shrunk(folded(toned, COLOURS), width=round(toned.width * SMALLER)), NEAR))


if __name__ == '__main__':
    print(save(slab(), 'dress/cw-slab.png').name)
