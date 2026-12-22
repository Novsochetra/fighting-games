"""The raiders' brick hoist (sp_rides.py runs it): its deck dark and lit, the brick basket that passes it, the
way it climbs out of the Dig and the temple's four layers over that, and the opening it comes up through.
"""
import numpy as np
from PIL import Image

import sp_art as art
import sp_ride_mouths as mouths
import sp_ride_walls as walls
import sp_ride_wells as wells
import sp_zone_terrace_shaft
from sp_layers_east import Strip, glowing, toned
from sp_ride_diggings import AMBER, MAKERS, lamps_of
from sp_ride_fall import cut, finish, shaded, snapped_box
from sp_zone_dig_hoist_cuts import HOIST_CUTS
from sp_zone_dig_piers import hoist_pier
from sp_zone_terrace_hoist_shade import hoist_shade

BACK = 'backdrops/sambor-prei-kuk'


def hoist():
    whole = cut('sp-hoist-r2', (60, 160, 985, 870))
    values = np.asarray(whole).copy()
    print('hoist', whole.size)

    return Image.fromarray(values, 'RGBA')


def narrowed(image, drops, axis=1):
    keep = np.ones(image.size[0] if axis == 1 else image.size[1], bool)
    for start, end in drops:
        keep[start:end] = False

    values = np.asarray(image)

    return Image.fromarray(values[:, keep] if axis == 1 else values[keep], 'RGBA')


def browned(image, share=0.75):
    # the painter's blue-grey posts, brought to the timber the raiders shore the dig with
    values = np.asarray(image).astype(float).copy()
    light = values[..., :3].mean(axis=2, keepdims=True)
    blue = (values[..., 2] >= values[..., 0] - 24)[..., None]
    wood = np.clip(light * np.array([[[1.2, 0.95, 0.68]]]) + np.array([[[2, 4, 8]]]), 0, 255)
    values[..., :3] += (wood - values[..., :3]) * share * blue * np.clip((light - 34) / 60, 0, 1)

    return Image.fromarray(np.clip(np.rint(values), 0, 255).astype(np.uint8), 'RGBA')


def carrier():
    whole = hoist()
    # the lantern is taken off (its slit reads as a mask), and plain beam and plank taken out
    values = np.asarray(whole).copy()
    values[24:60, 136:] = 0
    bare = Image.fromarray(values, 'RGBA').crop((0, 0, 146, whole.height))
    small = narrowed(bare, [(32, 52), (92, 112)])

    return lamplit(browned(narrowed(small, [(40, 60)], axis=0), 1.0))


def lamplit(image):
    # warm on the side its lamp and the Dig's fires light, teal kept for its shade side; the lashings and
    # the wheel no louder than the timber they hold
    values = np.asarray(image).astype(float).copy()
    rgb = values[..., :3]
    lit = np.clip(1.1 - np.arange(values.shape[1]) / values.shape[1], 0.3, 1)[None, :, None]
    rgb[:] = rgb * (1 + 0.12 * lit * np.array([1, 0.2, -0.9]))
    orange = (rgb[..., 0] > rgb[..., 2] + 70)[..., None]
    grey = rgb.mean(axis=2, keepdims=True)
    rgb[:] = np.where(orange, rgb * 0.72 + grey * 0.28, rgb)

    return Image.fromarray(np.clip(np.rint(values), 0, 255).astype(np.uint8), 'RGBA')


def lantern(lit):
    # a square clay lamp on a cord, its flame in an open front: low while the hoist waits, and it burns up as he
    # steps aboard
    clay, shade, rim = (176, 106, 62), (96, 58, 44), (222, 160, 98)
    flame, glow = ((255, 246, 214), (255, 206, 104)) if lit else ((255, 196, 104), (84, 48, 38))
    values = np.zeros((19, 9, 4), np.uint8)
    values[0:6, 4] = (*shade, 255)

    values[6:18, 1:8] = (*clay, 255)
    values[6, 2:7] = (*rim, 255)
    values[7:17, 1] = (*rim, 255)
    values[7:18, 7] = (*shade, 255)
    values[17, 1:8] = (*shade, 255)
    values[9:16, 3:6] = (*glow, 255)
    values[slice(11, 15) if lit else slice(13, 16), 4] = (*flame, 255)
    if not lit:
        values[14:16, 3] = values[12, 4] = values[15, 5] = (216, 122, 54, 255)

    return Image.fromarray(values, 'RGBA')


LAMP_AT = (74, 24)
# on the terrace's white noon its rail read as a brass pipe and its beam ends' meanders as letters:
# the rail is the grey timber of its posts, and each beam end a plain peg
RAIL = (slice(59, 74), slice(20, 85))
WEATHERED = np.array([0.94, 0.84, 0.72])
BEAM_ENDS = [11, 88]


def plain(image):
    values = np.asarray(image).copy()
    rail = values[RAIL].astype(float)
    warm = rail[..., 0] - rail[..., 2] > 50
    grey = rail[..., :3] @ np.array([0.3, 0.59, 0.11])

    rail[warm, :3] = grey[warm][:, None] * WEATHERED + 6
    values[RAIL] = np.clip(np.rint(rail), 0, 255).astype(np.uint8)
    for left in BEAM_ENDS:
        values[79, left:left + 8, :3] = (39, 41, 60)
        values[80:86, left:left + 8, :3] = (28, 26, 51)
        values[81:84, left + 3:left + 6, :3] = (124, 79, 57)
        values[81, left + 3:left + 5, :3] = (174, 113, 72)
        values[83, left + 5, :3] = (97, 50, 44)

    return Image.fromarray(values, 'RGBA')


def off_violet(image):
    # its darks were painted indigo: the Dig's own teal-black in their place, and on the beam under the deck a
    # little of the light of the torch that stands to the left of it
    values = np.asarray(image).astype(float).copy()
    rgb = values[..., :3]
    light = rgb @ np.array([0.3, 0.59, 0.11])
    blue = (rgb[..., 2] > rgb[..., 1] + 3) & (light < 110)
    rgb[blue] = np.clip(light[blue][:, None], 14, None) * np.array([0.82, 1.04, 1.14]) + np.array([0, 2, 4])
    under = np.zeros(values.shape[:2])
    under[78:] = np.clip(1 - np.arange(values.shape[1]) / 74, 0, 1)
    rgb += under[..., None] * np.array([34, 17, 4])

    return Image.fromarray(np.clip(np.rint(values), 0, 255).astype(np.uint8), 'RGBA')


def decks():
    deck = off_violet(plain(carrier()))
    for name, lit in (('sp-hoist', False), ('sp-hoist-lit', True)):
        sheet = deck.copy()
        sheet.alpha_composite(lantern(lit), LAMP_AT)
        art.save(finish(sheet, 28), f'{BACK}/{name}.png')

    print('deck', deck.size, 'lamp', (LAMP_AT[0] + 4, LAMP_AT[1] + 12))


def basket():
    body = art.shrunk(cut('sp-hoist-gear', (896, 49, 1136, 393)), width=30)
    out = Image.new('RGBA', (30, 230))
    rope = body.crop((0, 0, 30, 6))
    for y in range(0, 230 - body.height, 6):
        out.alpha_composite(rope, (0, y))

    out.alpha_composite(body, (0, 230 - body.height))
    art.save(finish(out, 16), f'{BACK}/sp-basket.png')


# what the first hoist passes in the earth beside its way: (its kind, its left side, its top row, its size)
CLIMBED = [('washing', 4, 52), ('bricks', 10, 158), ('bunk', 296, 92, 80, 58), ('strands', 272, 34, 26, 40, 5), ('ropes', 306, 159)]
STANDS = {**MAKERS, **HOIST_CUTS}
# the Gallery's ground reaches this far under its walk line, and the way is broken on up through it
UNDER = 32
# the way's sides [row, left, right], from the Gallery's floor down to the Dig's roof as the zone has it
WAY = [(0, 140, 236), (32, 133, 246), (92, 129, 252), (172, 133, 292), (248, 136, 328)]


def in_its_colours(image, seen):
    # a cut changed, the wall keeps the colours it has and the way its own: found anew, every stone of it would shift
    low, shaft = (np.asarray(Image.open(art.GAME / BACK / f'{name}.png').convert('RGBA')) for name in ('sp-shaft-dig-low', 'hoist-low-shaft'))
    under = seen[UNDER:]
    day = np.concatenate([low[under], shaft[shaft[..., 3] > 0]])
    out = image.copy()
    for part, has in ((seen, day), (~seen, low[~under])):
        out.paste(art.onto(image, np.unique(has[:, :3], axis=0).astype(float)), mask=Image.fromarray(part))

    return out


def low_way():
    # the Dig's earth from its own roof up to the Gallery's floor, and through it the very well he stood in: its
    # brick, its great root and its day, up to where that comes in
    height = 216 + UNDER
    depth = np.clip((np.arange(height) + 8) / 48, 0, 1)[:, None, None]
    earth = mouths.deep(mouths.joined(mouths.dig_earth(height, 8772, 432), mouths.dig_earth(height, 8088, 1024), 120, 26), depth)
    strip = Strip(walls.WIDTH, height)
    strip.hang(walls.opaque(earth), 0, 0)
    for name, x, top, *size in CLIMBED:
        strip.hang(toned(STANDS[name](*size), 0.92), x, top)

    behind = mouths.through(3, 124, 259, height, [
        (wells.pier(hoist_pier, height), 177), (wells.root(height, (0.55, 0.6), 210)[:, ::-1], 227),
    ])
    values, seen = mouths.opened(np.asarray(strip.image)[..., :3].astype(float), behind, WAY, np.random.default_rng(5))
    lamps = lamps_of(CLIMBED)
    lit = glowing(walls.opaque(mouths.lit_by(values, [('dig-day-wide', 175)])), [(x, y, 62, 46) for x, y in lamps], AMBER, 1.0, 0.12)
    print('low lamps', [(x, y - UNDER) for x, y in lamps])

    return in_its_colours(lit, seen), seen


def opening():
    # the terrace's own face goes on behind the hoist, in the shade it throws
    art.save(Image.fromarray(hoist_shade(), 'RGBA'), f'{BACK}/hoist-opening-shaft.png', 160)
    planks = shaded(snapped_box('sp-shaft-dig-r2b', (0, 972, 690, 1020)), (0.74, 0.74, 0.74), 0.62)
    art.save(finish(planks.crop((0, 0, 112, 8)), 12), f'{BACK}/hoist-low-curb.png')


def low():
    # its own way in the Gallery's floor is the top of the same picture, so the light goes on through it
    way, seen = low_way()
    art.save(way.crop((0, UNDER, walls.WIDTH, way.height)), f'{BACK}/sp-shaft-dig-low.png', 96)
    values = np.asarray(way).copy()
    values[~seen] = 0
    art.save(Image.fromarray(values, 'RGBA').crop((136, 0, 240, 2 * UNDER)), f'{BACK}/hoist-low-shaft.png')


def main():
    decks()
    basket()
    # the wall the last hoist rises along
    sp_zone_terrace_shaft.main()
    low()
    opening()
