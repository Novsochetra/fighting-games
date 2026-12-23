"""The court as the game lays it, looked at for its lights (bm_scene_sanctuary_relit.py): what stands there, which way
each edge of it faces, and which stone every pixel is of."""
import json
import subprocess
from functools import lru_cache
from pathlib import Path

import numpy as np
from PIL import Image

from bm_art import BACKDROPS, home_of
from bm_pieces import WEIGHTS, labelled
from bm_scene_sanctuary_adit import OPENING
from bm_scene_sanctuary_gate import AT, DOOR, FLOOR, STEP
from bm_scene_sanctuary_trees import inside

HERE = Path(__file__).resolve().parent
SHEETS = HERE.parent / 'sheets'
PAD, WIDE, TALL, ROAD = 16, 384, 216, 184
LINE = 50
# light steps of the court's inks, from its darkest face to where the moon is on it
LIGHTS = ((LINE, 0.6), (78, 1.5), (104, 2.4), (132, 3.3), (165, 4.3), (205, 5.4), (240, 6.4))
# where the adit's picture starts on the screen, and the hoist's
MOUTH, HOIST_AT = (8, 162), (6, 62)
# the bat under the bough moves about before what is lit: (left, top, right, bottom)
BAT = (270, 52, 288, 78)


@lru_cache
def places():
    done = subprocess.run(['node', str(HERE / 'bm_scene_sanctuary_court.mjs')], cwd=HERE.parents[3], capture_output=True, text=True, check=True)

    return json.loads(done.stdout)


@lru_cache
def play(thorns=True):
    """All that stands on the court, a pixel for a pixel of the scene's, with its thickets or without."""
    name = 'court-play' if thorns else 'court-bare'
    pixels = np.asarray(Image.open(SHEETS / f'{name}.png').convert('RGBA'))[::2, ::2].astype(float)
    left, top, right, bottom = BAT
    pixels[top:bottom, left:right] = 0
    pixels[pixels[..., 3] < 255] = 0

    return pixels


@lru_cache
def standing():
    """What stands through the fight. The thickets are torn down in it, so no light may keep them: where they were, a
    stone keeps the dark they threw on it."""
    pixels = play(False).copy()
    pixels[(play() != play(False)).any(-1)] = 0

    return pixels


@lru_cache
def stones():
    """Every face between its dark lines by a number, and the middle of each."""
    labels, count = labelled(crossless(faces(play())[0]))
    rows, columns = np.mgrid[:TALL, :WIDE]
    sizes = np.maximum(np.bincount(labels.ravel(), minlength=count + 1), 1)
    middle = lambda of: np.bincount(labels.ravel(), of.ravel(), minlength=count + 1) / sizes

    return labels, middle(columns.astype(float)), middle(rows.astype(float)), sizes


def crossless(mask):
    """A face that touches the next only at a corner is a stone by itself."""
    out = mask.copy()
    out[1:, 1:] &= ~(mask[:-1, :-1] & ~mask[:-1, 1:] & ~mask[1:, :-1])
    out[1:, :-1] &= ~(mask[:-1, 1:] & ~mask[:-1, :-1] & ~mask[1:, 1:])

    return out


@lru_cache
def behind():
    """The great trees and the heap right behind the court, where nothing of the court hides them."""
    out = Image.new('RGBA', (WIDE + 2 * PAD, TALL))
    for name in ('heap-near', 'heap-crown-left', 'heap-fig'):
        out.alpha_composite(Image.open(home_of(BACKDROPS / f'{name}.png')).convert('RGBA'))

    pixels = np.asarray(out)[:, PAD:PAD + WIDE].astype(float)
    pixels[play()[..., 3] > 0] = 0

    return pixels


def facing(pixels, x, y):
    """1 on a face's edge that looks at the light, -1 on one that looks away. `x`, `y`: how far each pixel is from
    the light."""
    light = np.where(pixels[..., 3] > 0, pixels[..., :3] @ WEIGHTS, 0)
    dark = light < LINE
    away = np.maximum(np.hypot(x, y), 1)
    rows, columns = np.mgrid[:light.shape[0], :light.shape[1]]
    out = np.zeros(light.shape)
    for step, much in ((1, 1.0), (2, 0.5)):
        at = lambda way: (
            np.clip((rows + way * y / away * step).round().astype(int), 0, light.shape[0] - 1),
            np.clip((columns + way * x / away * step).round().astype(int), 0, light.shape[1] - 1),
        )
        out += (~dark & dark[at(-1)]) * much - (~dark & dark[at(1)]) * 0.6

    return np.clip(out, -1, 1)


def faces(pixels):
    """(what is a face and no line, its step on the ramp of the hour)."""
    light = pixels[..., :3] @ WEIGHTS

    return (pixels[..., 3] > 0) & (light >= LINE), np.interp(light, *zip(*LIGHTS))


def relief(steps, face, reach=4):
    """How much lighter or darker each pixel is than the stone round it: what is cut into a stone that the evening made pale
    is seen again when a light comes near."""
    around = lambda of: sum(np.roll(of, (down, across), (0, 1)) for down in range(-reach, reach + 1) for across in range(-reach, reach + 1))
    mean = around(steps * face) / np.maximum(around(face.astype(float)), 1)

    return np.where(face, np.clip(steps - mean, -1.2, 1.2), 0)


def coloured(pixels):
    """What is not stone keeps its own hue in any light: cloth, flowers, wood, leaves."""
    red, _, blue = np.moveaxis(pixels[..., :3], -1, 0)

    return red > blue + 26


def far_in(left, top, half):
    """What is seen through the adit and through the gate is out of any lamp's reach."""
    y, x = np.mgrid[top:top + 2 * half[1], left:left + 2 * half[0]]
    seen = lambda box, by: inside((WIDE, TALL), [(corner_x + by[0], corner_y + by[1]) for corner_x, corner_y in box])
    open_there = seen(OPENING, MOUTH) | seen(((DOOR[0] + 3, DOOR[1]), (DOOR[2] - 4, DOOR[1]), (DOOR[2] - 4, DOOR[3] - 3), (DOOR[0] + 3, DOOR[3] - 3)), (AT[0] + FLOOR + STEP, AT[1]))
    there = (y >= 0) & (y < TALL) & (x >= 0) & (x < WIDE)
    out = np.zeros(y.shape, bool)
    out[there] = open_there[y[there], x[there]]

    # clay in its way is lit all the same
    return out & ~(there & coloured(play()[np.clip(y, 0, TALL - 1), np.clip(x, 0, WIDE - 1)]))


# the first column of every level of the court's floor, and its row
LEVELS = ((0, 152), (104, 168), (120, 184), (264, 168), (280, 152))


def under_floor(left, top, half):
    """What is under the slabs one walks on: no lamp over them shines through to it."""
    y, x = np.mgrid[top:top + 2 * half[1], left:left + 2 * half[0]]
    firsts, rows = zip(*LEVELS)
    level = np.array(rows)[np.clip(np.searchsorted(firsts, x, 'right') - 1, 0, None)]

    return y > level + 3


@lru_cache
def deck():
    """Where the raiders' hoist stands in the court. On its way up it is not there yet, so its light is apart."""
    hoist = Image.open(BACKDROPS / 'ride/hoist-dusk.png').convert('RGBA')
    out = Image.new('RGBA', (WIDE + 200, TALL + 200))
    out.paste(hoist, (HOIST_AT[0] + 100, HOIST_AT[1] + 100))

    return np.asarray(out)[..., 3] > 0
