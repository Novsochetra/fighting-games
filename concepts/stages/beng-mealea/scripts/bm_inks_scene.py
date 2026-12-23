"""One small view of each zone out of nothing but the inks and the trial kit: a terrace with a lit
hollow under it, a deck over water, a step up, leaves, cloth and lamps."""
import numpy as np
from PIL import Image

import bm_kit_trial
from bm_glow import dissolved, halo, relit, rounded, shaft
from bm_inks import (
    BAMBOO, CLAY, FLAME, HAZE, HER_LIGHT, KRAMA, LAMP, LAMPLIT, LEAF, MARIGOLD, MOSS, NEW_TIMBER, ODD_STONE,
    OLD_TIMBER, SHADE, SKY, STONE, SUN, WATER, in_light,
)
from bm_inks_things import CLAY_LAMP, FLAME_ROWS, cloth, crown, deck, drawn, fern, picture, sky, water
from bm_kit_atlas import CELL, HALF
from bm_kit_matter import paint
from bm_kit_preview import ground
from bm_kit_wood import post
from bm_kits import pictures_of
from bm_light import toward

SIZE = (256, 144)
GRID = (
    *('................',) * 5, '.............###', '............####', '............####', '#####......#####', '#####......#####',
    '#####......#####', '#...#......#####', '#...#......#####', '#...#......#####', '#...#.....######', '######....######',
    '######....######', '######....######',
)
HOLLOW = (CELL, 11 * HALF, CELL * 4, 15 * HALF)
IN_DAY = ('moat', 'roof')
WATER_OF = dict(moat='moat', field='moat', roof='flood', heap='blue', **{'pass': 'flood'})


def lit(canvas, glow, middle, foot):
    """Adds a light's colour to what is there, as the game does."""
    layer = Image.new('RGBA', canvas.size)
    layer.paste(glow, (round(middle - glow.width / 2), foot - glow.height))
    colours = np.asarray(canvas).astype(int)
    colours[..., :3] += np.asarray(layer).astype(int)[..., :3]

    return picture(np.clip(colours, 0, 255))


def put(canvas, values, x, foot):
    piece = values if isinstance(values, Image.Image) else picture(values)
    layer = Image.new('RGBA', canvas.size)
    layer.paste(piece, (round(x), foot - piece.height))
    canvas.alpha_composite(layer)


def far_tower(zone):
    """The temple's stepped tower, far off in the zone's air."""
    tones = np.full((62, 44), np.nan)
    top = 0
    for half, tall in ((1, 5), (3, 4), (5, 6), (8, 6), (10, 7), (12, 8), (14, 8), (20, 18)):
        face = np.linspace(5.6, 1.4, half * 2)[None] - np.arange(tall)[:, None] * 0.14
        tones[top:top + tall, 22 - half:22 + half] = face
        tones[top, 22 - half - 1:22 + half + 1] = np.linspace(7, 3, half * 2 + 2)
        tones[top + tall - 1, 22 - half:22 + half] = 1.2
        top += tall

    tones[50:60, 19:25] = 0.8

    return toward(picture(paint(tones, STONE[zone])), HAZE[zone], 0.42)


def distance(canvas, zone):
    """Two rows of trees, the far one paler, with the tower between them."""
    far = [((74, 46), x, 98, 40 + x) for x in (-20, 30, 170, 210)] + [((60, 34), x, 100, x) for x in (76, 112, 150)]
    near = [((80, 52), x, 124, 60 + x) for x in (52, 92, 134, 168)]
    for trees, haze in ((far, 0.66), (near, 0.36)):
        for size, x, foot, seed in trees:
            put(canvas, toward(picture(crown(size, LEAF[zone], seed, 26)), HAZE[zone], haze), x, foot)

        if trees is far:
            put(canvas, far_tower(zone), 124, 92)


def back_wall(canvas, zone, wall):
    """What the hollow shows behind it: the same stones, deep in the shade and warm round the lamp."""
    left, top, right, foot = HOLLOW
    stones = wall.crop((left, top, right, foot))
    warm = relit(stones, (STONE[zone], ODD_STONE[zone]), LAMPLIT)
    reach = rounded(68, 60, 0.8)[2:2 + foot - top, 13:13 + right - left]
    near = dissolved(toward(warm, SHADE[zone], 0.62), toward(warm, SHADE[zone], 0.3), np.clip(reach * 2 - 0.7, 0, 1))
    canvas.paste(dissolved(toward(stones, SHADE[zone], 0.72), near, reach * 1.5), (left, top))


def lamp(canvas, x, foot, stand=0):
    if stand:
        put(canvas, paint(post(stand, 3, 5, base=2.6), BAMBOO), x + 3, foot)

    put(canvas, drawn(CLAY_LAMP, CLAY), x, foot - stand)
    put(canvas, drawn(FLAME_ROWS, FLAME), x - 2, foot - stand - 5)


def growth(canvas, zone):
    leaf = LEAF[zone]
    put(canvas, crown((44, 26), leaf, 31, 12), 214, 5 * HALF + 3)
    put(canvas, fern((26, 17), leaf, 32), 66, 8 * HALF + 2)
    put(canvas, fern((22, 14), leaf, 33), 78, 15 * HALF + 2)
    put(canvas, fern((24, 18), MOSS[zone], 34), 172, 8 * HALF + 1)
    for x in (10, 14, 19, 23):
        put(canvas, drawn(('.45.', '3453', '2342', '.11.'), MARIGOLD), x, 8 * HALF - 1 + x % 2)


def lights(canvas, zone):
    if zone in ('field', 'pass'):
        canvas = lit(canvas, shaft(120, 112, SUN[zone], 0.5, 0.3 if zone == 'field' else 0.18), 146, 116)

    canvas = lit(canvas, halo(34, LAMP[2], 0.6), 36, 15 * HALF + 5)
    canvas = lit(canvas, halo(44, LAMP[3], 0.25 if zone in IN_DAY else 0.6), 198, 7 * HALF - 1)
    if zone in ('pass', 'heap'):
        canvas = lit(canvas, halo(52, HER_LIGHT[3], 0.3), 128, 86)
        canvas = lit(canvas, halo(20, HER_LIGHT[3], 0.6), 128, 70)
        put(canvas, drawn(('.35.', '3554', '4554', '.44.'), HER_LIGHT), 126, 62)

    return canvas


def view(zone):
    kit = pictures_of(bm_kit_trial.kit(zone), [STONE[zone], MOSS[zone]])
    canvas = picture(sky(SIZE, SKY[zone], 7))
    distance(canvas, zone)
    back_wall(canvas, zone, kit['fill'])

    put(canvas, water((80, 28), WATER[WATER_OF[zone]], 9), 88, 144)
    put(canvas, deck(62, 14, in_light(NEW_TIMBER, zone), 3), 78, 8 * HALF + 27)
    put(canvas, deck(40, 9, in_light(OLD_TIMBER, zone), 5), 138, 8 * HALF + 22)
    canvas.alpha_composite(ground(kit, SHADE[zone], GRID))

    growth(canvas, zone)
    put(canvas, cloth((15, 22), in_light(KRAMA, zone), 2), 44, 8 * HALF - 9)
    put(canvas, paint(post(32, 3, 8, base=3), in_light(BAMBOO, zone)), 42, 8 * HALF + 1)
    lamp(canvas, 34, 15 * HALF + 1)
    lamp(canvas, 194, 6 * HALF + 1, 14)

    return lights(canvas, zone)
