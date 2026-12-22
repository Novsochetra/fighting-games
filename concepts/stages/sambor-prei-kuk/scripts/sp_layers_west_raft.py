"""The Old Moat, crossed on a raft: the water at its widest under a low far wood, and the south group coming
nearer until its eight-sided tower stands over the landing.

    ~/ComfyUI-Installs/ComfyUI/ComfyUI/.venv/bin/python3 sp_layers_west_raft.py [name ...]
"""
import sys

import numpy as np
from PIL import Image

from sp_art import onto, palette_of
from sp_layers_west_kit import HEIGHT, finished, hazed, lead, piece, repeated, sheet, strip
from sp_layers_west_moat import SKY, brick, water_edge
from sp_layers_west_mock import gold_tree
from sp_layers_west_water import water
from sp_zone_raft_far import varied
from sp_zone_raft_groves import MARGIN, bladed, shrines
from sp_zone_raft_hedge import OVER, UNDER, grown_bank
from sp_zone_raft_isles import unrimmed
from sp_zone_raft_lotus import floating
from sp_zone_raft_palms import pair
from sp_zone_raft_round_tower import raft_tower


def raft_far():
    # the water at its widest: the far wood is a low band under the clouds
    start = lead(0.12)
    width, shore = 520 + start, 138
    # its towers thinned to groups and its line broken by hills (sp_zone_raft_far.py)
    trees = varied(hazed(repeated(sheet('moat-far').crop((0, 28, 312, 72)), width, 130), SKY, 0.36))
    moat = water(width, HEIGHT - shore, 25, reflections=[(trees, 0, 0.4)])

    return strip(520, [(moat, None, 215), (trees, None, shore)], start=start)


# the middle of each palm's crown in its picture
PALM_CROWNS = [(20, 40), (32, 20), (56, 38)]


def raft_mid():
    # the south group comes nearer, the causeway's own round tower among it, still far off as the raft lands; half the
    # far haze of the other zones, as the open water's air is clear (the art director's grading)
    start, foot = lead(0.25), 146
    width = 664 + start
    tower = raft_tower()
    towers = brick(piece('moat-mid', (0, 228, 535, 672), 84), 0.18, 0.9, 1.0)
    # the painting's two shrines, one at each place, so no two alike stand side by side
    shrine, crowned = shrines(towers)
    group = bladed(brick(unrimmed(piece('moat-mid', (996, 221, 1270, 672), 110)), 0.14, 0.9, 1.05), PALM_CROWNS)
    gold, side = brick(gold_tree('left'), 0.17, 0.9, 1.0), brick(gold_tree('right'), 0.17, 0.9, 1.0)
    shrubs = grown_bank(width)
    over = shrubs.crop((0, 0, width, OVER))
    shore = [(gold, 372, foot), (side, 250, foot), (side, 520, foot), (gold, 566, foot), (crowned, 610, foot)]

    return strip(664, [
        *shore, (pair(group), 132, foot), (shrine, 70 - MARGIN, foot), (gold, -96, foot), (tower, 390, foot + 2),
        (water(width, HEIGHT - foot - 8, 28, reflections=[(tower, 390 + start, 0.55), (over, 0, 0.5)]), None, 215),
        (shrubs, None, foot + 7 + UNDER),
    ], start=start)


def raft_water():
    start, shore = lead(0.6), 166
    width = 1060 + start
    open_water = water(width, HEIGHT - shore, 33, lit=1.05)

    return strip(1060, [(floating(open_water), None, 215)], start=start)


def raft_front():
    # fast past the raft, low: the fight stands close to the water
    names = 'reeds lotus reeds lotus grass lotus reeds lotus reeds'.split()

    return water_edge(1600, 224, zip(names, (20, 60, 330, 560, 760, 900, 1130, 1290, 1500)))


LAYERS = {'raft-far': raft_far, 'raft-mid': raft_mid, 'raft-water': raft_water, 'raft-front': raft_front}
# rows of clear sky left out of a low picture
TOPS = {'raft-water': 166, 'raft-front': 150}

COLOURS = {'raft-mid': 40}

# the sun on leaves, which so much teal and rust would crowd out of the palette
LEAF_LIGHT = [(158, 158, 102), (128, 135, 95), (182, 180, 122)]


def off_salmon(tones):
    # its lit brick, thinned by the haze, looks pink under a blue sky: each such tone goes a few degrees on to orange
    out = tones.copy()
    red, green, blue = tones.T
    brick = (red > green * 1.3) & (green > blue) & (green - blue < (red - blue) * 0.46)
    out[brick, 1] += (red - blue)[brick] * 0.08
    out[brick, 2] -= (red - blue)[brick] * 0.05

    return np.rint(out)


def folded_mid(picture):
    # fourteen colours for the tower, three for lit leaves, the rest for all else
    tower = palette_of([raft_tower()], 14)
    palette = np.concatenate([palette_of([picture], 23), tower, np.array(LEAF_LIGHT, float)])
    done = np.asarray(onto(picture, palette)).copy()
    for tone, turned in zip(tower, off_salmon(tower)):
        done[(done[..., :3] == tone).all(axis=-1), :3] = turned

    return Image.fromarray(done, 'RGBA')


if __name__ == '__main__':
    for name in sys.argv[1:] or LAYERS:
        drawn = folded_mid(LAYERS[name]()) if name == 'raft-mid' else LAYERS[name]()
        done = finished(drawn, name, COLOURS.get(name, 32), top=TOPS.get(name, 0))
        print(name, done.size)
