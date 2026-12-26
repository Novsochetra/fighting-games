"""The hoist's small lights and dust, laid over its painted wall: the fire pot's glow on the wall and on
whoever stands by it (`fx/np-torchlight-*`, `ride/np-torchlight-over-*`), the Conduit's aqua light that
blooms under the cradle (`ride/np-hoist-bloom`), and crumbs off the broken roof (`ride/np-hoist-grit-*`);
what the raft's lamp warms of the well's wall (`fx/np-lamplight-*`); and the island's noon on the well's
water, which is painted (`ride/np-well-noon-*`)."""
import numpy as np
from PIL import Image

from np_art import BACKDROPS
from np_kit_tones import noise
from np_rides_matter import saved
from np_water_tools import picture
from np_zone_conduit_day import WATER, light, moved

BAYER = np.array(((0, 8, 2, 10), (12, 4, 14, 6), (3, 11, 1, 9), (15, 7, 13, 5))) / 16 - 0.47
SIDE, RADII, STEPS = 88, (40, 41.5, 39, 42), 6
# (colour, how strong at its middle, how much nearer it ends): behind the riders, and over them
BEHIND, OVER = ((255, 178, 92), 130, 0), ((255, 190, 112), 74, 6)
# the raft's lamp: how large its picture is and where in it the flame burns, so that its light lies behind whoever
# stands on the raft too; how far each of its three steps reaches as the flame leaps, how much
# lighter each makes the stone (the game divides by it, so a dark joint stays dark), and the flame's own oval, that
# is light enough
LAMP_SIZE, LAMP_AT, LAMP_REACHES = (128, 88), (47, 42), ((54, 36, 17), (57, 38, 18), (51, 34, 16))
LAMP_STEPS = ((44, 30, 12), (80, 55, 22), (112, 78, 32))
FLAME = (4.5, 9)
BLOOM, BLOOM_SIZE, BLOOM_MOST = (130, 232, 214), (120, 40), 84
GRIT_SIZE, CRUMBS = (150, 120), 34
NOON = (246, 226, 164)
GRIT = ((232, 206, 146), (186, 122, 68), (126, 82, 54), (190, 232, 214))


def dithered(level, colour, most):
    """A light in flat steps whose edges break up into single pixels."""
    tall, wide = level.shape
    grain = np.tile(BAYER, (tall // 4, wide // 4)) * 0.8
    steps = np.floor(level * STEPS + grain + 0.5) / STEPS
    lit = (steps > 0) & (level > 0)
    out = np.zeros((tall, wide, 4), np.uint8)
    out[lit, :3] = colour
    out[lit, 3] = (steps[lit].clip(0, 1) * most).astype(np.uint8)

    return Image.fromarray(out)


def round_light(side, radius, colour, most):
    rows, columns = np.indices((side, side)) - side / 2 + 0.5
    away = np.hypot(rows, columns) / radius

    return dithered(np.clip(1 - away, 0, 1) ** 1.35, colour, most)


def torchlight(radius, look):
    colour, most, nearer = look

    return round_light(SIDE, radius - nearer, colour, most)


def lamplight(reaches, look):
    """Warm steps round the lamp, their edges torn as the wall's own stones are, never a ring."""
    wide, tall = LAMP_SIZE
    rows, columns = np.indices((tall, wide))
    across, down = columns - LAMP_AT[0], rows - LAMP_AT[1]
    away = np.hypot(across * np.where(across > 0, 0.72, 1.2), down * 1.3)
    torn = noise((wide, tall), (11, 5), 60) * 9 + noise((wide, tall), (3, 2), 70 + look) * 4 - 6
    out = np.zeros((tall, wide, 4), np.uint8)
    for reach, colour in zip(reaches, LAMP_STEPS):
        out[away + torn < reach] = (*colour, 255)

    flame = np.hypot(across / FLAME[0], down / FLAME[1]) < 1
    out[flame, :3] = LAMP_STEPS[0]

    return Image.fromarray(out)


def bloom():
    """Strongest at the middle of its first row, which is the cradle's foot."""
    wide, tall = BLOOM_SIZE
    rows, columns = np.indices((tall, wide))
    away = np.hypot((columns - wide / 2 + 0.5) / (wide / 2), rows / tall)

    return dithered(np.clip(1 - away, 0, 1), BLOOM, BLOOM_MOST)


def grit(frame):
    """Crumbs and dust turning in the light as they drop: four pictures that go round."""
    random = np.random.default_rng(75)
    wide, tall = GRIT_SIZE
    out = np.zeros((tall, wide, 4), np.uint8)
    for i in range(CRUMBS):
        x = int(random.choice((random.normal(8, 6), random.normal(124, 9), random.uniform(16, 116))))
        start, tone, size = (int(random.integers(low, high)) for low, high in ((0, 30), (0, 4), (1, 3)))
        row = start + (i % 3 * 30 + frame * 30 // 4 + int(random.integers(0, 4)))
        if 0 <= x < wide - 2 and row < tall - 3:
            long = 1 + (row > 40)
            out[row:row + long, x:x + (size if tone < 3 else 1)] = (*GRIT[tone], 255 if tone < 3 else 200)

    return Image.fromarray(out)


def noon():
    """The painted light on dark water, in the island's gold: as strong as it is painted bright."""
    values = light(WATER, 1)
    values[..., 3] = values[..., :3].max(-1) * 3
    values[values[..., 3] > 0, :3] = NOON

    return values


def build():
    for frame, radius in enumerate(RADII):
        torchlight(radius, BEHIND).save(BACKDROPS / 'fx' / f'np-torchlight-{frame}.png', optimize=True)
        saved(torchlight(radius, OVER), f'np-torchlight-over-{frame}', 8)
        saved(grit(frame), f'np-hoist-grit-{frame}', 16)

    for frame, pool in enumerate((noon(), moved(noon()))):
        saved(picture(pool), f'np-well-noon-{frame}', 8)

    saved(bloom(), 'np-hoist-bloom', 8)
    for look, reaches in enumerate(LAMP_REACHES):
        lamplight(reaches, look).save(BACKDROPS / 'fx' / f'np-lamplight-{look}.png', optimize=True)
