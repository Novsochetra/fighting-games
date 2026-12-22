"""The raiders' cooking fire on the gate terrace: the parapet they broke down for a hearth, black where the
smoke has been, the fire's light on its bricks and on the paving, and the smoke itself."""
import numpy as np
from PIL import Image

from pd_kit_matter import noise, ramp
from pd_kit_terrace import BRICK
from pd_zone_terraces_openings import broken, rests
from pd_zone_terraces_wall import GROUND, Wall, shifted

FRAMES = 8
# behind the pot, from its left end; the pot's own middle and the paving's rise
HEARTH = dict(left=874, wide=46, foot=64, middle=897)


def hearth():
    """What is left of the parapet behind the pot: three courses and four, broken by hand."""
    left, wide, foot = HEARTH['left'], HEARTH['wide'], HEARTH['foot']
    wall = Wall(left, left + wide, [(-99, 96)], foot=foot, seed=19)
    line = np.interp(wall.x - left, (0, 4, 8, 13, 18, 23, 28, 33, 38, 42, 46), (85, 89, 87, 83, 87, 84, 81, 84, 90, 88, 92))
    broken(wall, GROUND - wall.row > line, 0.6)
    rests(wall, wall.x < left + wide)
    across = (wall.x - HEARTH['middle']) / 17
    wander = noise((64, 64), (6, 6), 4)[:wall.height, :wall.width]
    soot = np.clip(1.25 - across ** 2 * 1.5 - wander * 0.5, 0, 1)
    wall.darken(wall.solid, np.floor(soot * 5) / 5 * 0.66, (26, 18, 20))
    lip = wall.solid & ~shifted(wall.solid, (1, 0))
    wall.lay(lip & (np.abs(across) < 0.8), np.full(lip.shape, 2.2), BRICK, 0.8)
    picture = wall.picture()

    return picture.crop((0, picture.height - 28, picture.width, picture.height))


GLOW = dict(left=858, top=94, size=(78, 34))


def glow():
    """The fire's light where there is something for it to fall on: the hearth's bricks, the parapet's ends
    and the kerb. Light on black, to be added, in five flat steps."""
    wide, tall = GLOW['size']
    rows, columns = np.mgrid[0:tall, 0:wide] + np.array((GLOW['top'], GLOW['left']))[:, None, None]
    far = np.hypot((columns - HEARTH['middle']) / 36, (rows - 113) / 21)
    light = np.floor(np.clip(1.06 - far, 0, 1) * 5) / 5
    pixels = np.asarray(hearth())
    solid = rows >= 104
    box = (columns >= HEARTH['left']) & (columns < HEARTH['left'] + HEARTH['wide']) & (rows < 120)
    bricks = pixels[np.clip(rows - 92, 0, 27), np.clip(columns - HEARTH['left'], 0, HEARTH['wide'] - 1), 3] > 0
    light = light * np.where(box, bricks, solid) * np.where(rows >= 120, 1.15, 1)
    out = np.dstack([light[..., None] * np.array((128, 62, 18)), np.where(light > 0, 255, 0)])

    return Image.fromarray(out.round().clip(0, 255).astype(np.uint8))


SMOKE = ramp('#878583', '#a5a199', '#c4beaf')
PUFFS = 6
# each puff is five rounds: [across, down, how big], in shares of its size
ROUNDS = ((0, 0, 1), (-0.8, 0.3, 0.7), (0.75, 0.15, 0.74), (0.2, -0.65, 0.66), (-0.3, 0.8, 0.6))


def smoke(frame, size=(48, 62)):
    """Six puffs one after the other off the pot: each grows as it climbs over the crossbar, leans away to the
    right with the wind and is eaten through from its lee side until it is gone. Three flat greys, hard edges."""
    wide, tall = size
    out = np.zeros((tall, wide, 4), np.uint8)
    for puff in reversed(range(PUFFS)):
        part = (puff + frame / FRAMES) / PUFFS
        middle = 9 + 27 * part ** 1.5 + 2.2 * np.sin(part * 8 + 0.4), tall - 5 - 48 * part ** 0.9
        cloud(out, middle, 1.5 + 4.3 * part ** 0.8, part)

    return Image.fromarray(out)


def cloud(out, middle, big, part):
    """Lit on its upper left, in its own shade under it; past half its way holes open in it."""
    rows, columns = np.mgrid[0:out.shape[0], 0:out.shape[1]].astype(float)
    down = np.full(rows.shape, -9.0)
    for across, drop, share in ROUNDS:
        near = 1 - np.hypot(columns - middle[0] - across * big, rows - middle[1] - drop * big) / (big * share)
        down = np.maximum(down, near)
    eaten = noise((64, 64), (4, 3), 23)[(rows - round(middle[1])).astype(int) % 64, (columns - round(middle[0])).astype(int) % 64]
    solid = down > np.clip((part - 0.4) * 1.5, 0, 1) * (0.6 + 0.75 * eaten)
    lit = (columns - middle[0]) * 0.55 + (rows - middle[1]) * 0.85
    tone = np.where(lit < -big * 0.35, 2, np.where(lit < big * 0.45, 1, 0))
    here = solid & (down > 0)
    out[here, :3], out[here, 3] = SMOKE[tone[here]], 255 if part < 0.75 else 215


def fired():
    return {'hearth': hearth(), 'hearth-glow': glow()} | {f'smoke-{frame}': smoke(frame) for frame in range(FRAMES)}
