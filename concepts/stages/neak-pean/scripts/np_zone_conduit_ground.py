"""What is stone in the Conduit and what is air, read from the road's own spec, so a painted shade
lies on the stone and never on the halls behind it. Offsets start at FROM.
"""
import json
import subprocess

import numpy as np
from PIL import Image

from np_art import BACKDROPS, MISSION

FROM, TO, TALL = -300, 1184, 216
# the zone's left wall on the road
LEFT = 6492
SOURCE = MISSION.parents[2] / 'apps/web/games/steel-and-dust-2/src/data/missions'

READ = """
import { MISSIONS } from '%(source)s/index.js';
import { groundAt } from '%(source)s/terrain.js';
const mission = MISSIONS.find((one) => one.theme === 'neakPean');
const zone = mission.zones.find((one) => one.label === 'The Conduit');
const columns = Array.from({ length: %(wide)d }, (_, i) => zone.left + %(start)d + i);
const spans = (list) => list.map(({ from, to, top, bottom }) => [from - zone.left, to - zone.left, top ?? 0, bottom]);
console.log(JSON.stringify({
  ground: columns.map((x) => groundAt(mission.terrain, x)),
  blocks: spans(zone.tiles.blocks),
  hollows: spans(zone.tiles.hollows),
}));
"""


def read():
    code = READ % {'source': SOURCE, 'wide': TO - FROM, 'start': FROM}
    done = subprocess.run(['node', '--input-type=module', '-e', code], check=True, capture_output=True, text=True)

    return json.loads(done.stdout)


def stone():
    """Three masks, (row, offset - FROM): the ground, every block that hangs, and the ground's hollows."""
    road = read()
    roof = np.zeros((TALL, TO - FROM), bool)
    for left, right, top, bottom in road['blocks']:
        roof[max(0, top):max(0, bottom), max(0, left - FROM):max(0, right - FROM)] = True

    hollow = np.zeros_like(roof)
    for left, right, _, bottom in road['hollows']:
        hollow[bottom:, max(0, left - FROM):right - FROM] = True

    rows = np.arange(TALL)[:, None]
    ground = rows >= np.array(road['ground'])[None]

    return ground & ~hollow, roof, hollow


def standing(name, offset, foot):
    """A piece of dressing's own pixels where the road has it, its foot on the row `foot`."""
    piece = np.asarray(Image.open(BACKDROPS / f'dress/{name}.png').convert('RGBA'))
    out = np.zeros((TALL, TO - FROM), bool)
    left, top = offset - piece.shape[1] // 2 - FROM, foot - piece.shape[0]
    first = max(0, -top)
    out[top + first:foot, left:left + piece.shape[1]] = piece[first:, :, 3] > 0

    return out
