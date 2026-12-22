"""The foot of the court where the terrace has come down against it: what fell lies on its steps and before
them in the flood, a lump of the wall on the first tread, a length of the vault's ring in the water with its bricks
heaped in it. The fighters stand before it."""
import numpy as np
from PIL import Image

from pd_kit_terrace import PAVING
from pd_zone_terraces_fallen import greened, length_of_ring, loose, lump, shaded, soaked
from pd_zone_terraces_hollow import DRAIN
from pd_zone_terraces_wall import GROUND

# where the picture starts in the zone, its top row, and the row the flood first stands at
LEFT, TOP, SIZE, FLOOD = 494, 128, (98, 84), 200
# the steps it lies on, [offset, rise]
STEPS = ((536, 16), (552, 32), (568, 48))
# single bricks, back to front: [offset, row, long, tall, turned by]
IN_THE_WATER = ((574, 189, 11, 5, -24), (566, 193, 10, 5, 12), (578, 197, 12, 5, 6), (558, 199, 11, 5, -34), (532, 199, 11, 5, 20),
                (524, 203, 10, 5, -8), (569, 200, 10, 5, -12), (581, 203, 11, 6, -20))
# stones of the drain's own ring, [offset, row, turned by]
VOUSSOIRS = ((503, 201, 24), (513, 197, -38), (519, 181, 12), (540, 189, -20))
ON_THE_STEPS = ((563, 149, 9, 5, 0), (530, 181, 10, 5, 0), (526, 177, 9, 4, 28))
# the first two treads up out of the drain, level under the feet whatever has come down on them: [left, row]
TREADS = ((536, 168), (552, 152))


def court_steps():
    """Where the court's own steps stand behind it: over the open water nothing takes a shade."""
    rows, columns = np.mgrid[TOP:TOP + SIZE[1], LEFT:LEFT + SIZE[0]]

    return np.any([(columns >= at) & (rows >= GROUND - rise) for at, rise in STEPS], axis=0)


def tread(pixels, spot, seed, wide=16, tall=6):
    """A slab of the kerb's own stone, a pixel proud of its step, its top edge lit and its shade under it."""
    x, row = spot
    grain = np.random.default_rng(40 + seed).normal(0, 0.3, (tall, wide + 1))
    tones = 4.1 - np.arange(tall)[:, None] * 0.34 + grain
    tones[0], tones[-1], tones[1:, 0] = 5.6, 1.2, 4.8
    tones[1:, 11 - seed * 5] = 1.4
    tones[0, 0] = np.nan
    seen = ~np.isnan(tones)
    slab = pixels[row:row + tall, x - 1:x + wide]
    slab[seen, :3], slab[seen, 3] = PAVING[np.clip(np.round(tones[seen]), 0, len(PAVING) - 1).astype(int)], 255
    for by, ink in ((0, 130), (1, 70)):
        under = pixels[row + tall + by, x:x + wide]
        under[under[:, 3] == 0] = (28, 16, 16, ink)
        under[:, :3] *= 1 - ink / 420


def wreck():
    pixels = np.zeros((*SIZE[::-1], 4))
    here = lambda x, row: (x - LEFT, row - TOP)
    for x, row, long, tall, turn in IN_THE_WATER[:4]:
        loose(pixels, here(x, row), (long, tall), turn, base=2.8)
    length_of_ring(pixels, here(560, 174), 25, (92, 180), 3)
    for x, row, long, tall, turn in IN_THE_WATER[4:]:
        loose(pixels, here(x, row), (long, tall), turn)
    for x, row, turn in VOUSSOIRS:
        loose(pixels, here(x, row), (8, 6), turn, DRAIN, 4)
    # a stone of the kerb, gone in on its corner
    loose(pixels, here(540, 202), (18, 7), -28, PAVING, 3.4)
    lump(pixels, here(547, 162), (16, 12), -7, 4)
    for x, row, long, tall, turn in ON_THE_STEPS:
        loose(pixels, here(x, row), (long, tall), turn, base=3.7)
    greened(pixels)
    shaded(pixels, court_steps())
    soaked(pixels, FLOOD - TOP)
    for i, (left, row) in enumerate(TREADS):
        tread(pixels, here(left, row), i)

    return Image.fromarray(pixels.round().clip(0, 255).astype(np.uint8))


WRECK = {'wreck': wreck}
