"""Round-4 pieces drawn at the game's pixel: rocks standing in the sea where the dusk water meets
the night water at the village's start, timber posts carrying the roof walk down to the landing,
and the warm wash of the lift's lantern on the shaft's wall.
"""
import numpy as np
from PIL import Image

from kr_gully import boulder

NIGHT_ROCK = {'dark': (26, 38, 48), 'mid': (46, 64, 74), 'light': (76, 98, 106), 'rim': (150, 196, 206)}
TIMBER = {'dark': (40, 34, 34), 'mid': (78, 64, 54), 'light': (112, 94, 76), 'rim': (150, 176, 182)}


def sea_rocks(width=46, height=34, seed=31):
    # a knot of wet rocks out of the water, lit by the moon on the right, a ring of glowing foam
    # round their foot (their lower rows sink under the sea strip)
    rng = np.random.default_rng(seed)
    values = np.zeros((height, width, 4))
    for centre, radius in (((14, 20), (11, 13)), ((30, 24), (10, 10)), ((40, 28), (6, 6)), ((6, 27), (6, 7))):
        boulder(values, rng, centre, radius, NIGHT_ROCK)
    foam = height - 9
    for x in range(width):
        if values[foam, x, 3] > 0 and rng.random() < 0.7:
            values[foam, x, :3] = (176, 236, 244)

    return Image.fromarray(np.clip(values, 0, 255).astype(np.uint8))


def roof_post(height=50, seed=37):
    # a squared timber post from the landing up under the roof walk, a knee brace at its head
    rng = np.random.default_rng(seed)
    width = 14
    values = np.zeros((height, width, 4))
    for y in range(height):
        for x in range(5, 9):
            tone = TIMBER['light'] if x == 8 else TIMBER['mid'] if x > 5 else TIMBER['dark']
            values[y, x, :3] = np.array(tone) * (0.92 + 0.12 * rng.random())
            values[y, x, 3] = 255
    for i in range(9):
        for x, side in ((8 + i // 2 + 1, 1), (5 - i // 2 - 1, -1)):
            if 0 <= x < width:
                values[i, x, :3] = TIMBER['mid'] if side > 0 else TIMBER['dark']
                values[i, x, 3] = 255
    for y in (12, height // 2, height - 8):
        values[y, 5:9, :3] = TIMBER['dark']

    return Image.fromarray(np.clip(values, 0, 255).astype(np.uint8))


def lantern_wash(width=72, height=60):
    # the lift lantern's warm light on the wet rock round it, soft and round, as light
    ys, xs = np.mgrid[0:height, 0:width].astype(float)
    reach = np.sqrt(((xs - width / 2) / (width / 2)) ** 2 + ((ys - height / 2) / (height / 2)) ** 2)
    values = np.zeros((height, width, 4))
    values[..., :3] = (255, 150, 60)
    values[..., 3] = 255 * np.clip(1 - reach, 0, 1) ** 2 * 0.8

    return Image.fromarray(np.clip(values, 0, 255).astype(np.uint8))


def sky_spar(width=112, height=18, seed=43):
    # a gantry beam across the top of the screen, its two braces running up off it: what the
    # hanging decks' ropes and the pallets' chains hang from (round 5, rows 7 and 9)
    rng = np.random.default_rng(seed)
    values = np.zeros((height, width, 4))
    for y in range(4, 10):
        for x in range(width):
            tone = TIMBER['light'] if y == 4 else TIMBER['dark'] if y == 9 else TIMBER['mid']
            values[y, x, :3] = np.array(tone) * (0.9 + 0.15 * rng.random())
            values[y, x, 3] = 255
    # its ends lashed to two posts running up off the screen, so it never ends in the air (round 8,
    # row 11); the posts end a little under it, squared off
    for x0 in (0, width - 5):
        for x in range(x0, x0 + 5):
            tone = TIMBER['light'] if x == x0 + 4 else TIMBER['dark'] if x == x0 else TIMBER['mid']
            values[0:14, x, :3] = tone
            values[0:14, x, 3] = 255
        values[13, x0:x0 + 5, :3] = TIMBER['dark']
        for y in (3, 10):
            values[y, x0:x0 + 5, :3] = (58, 48, 40)
    for x in range(10, width - 10, 24):
        values[3:11, x:x + 3, :3] = (58, 48, 40)
        values[3:11, x:x + 3, 3] = 255
        values[10:height, x + 1, :3] = (88, 72, 56)
        values[10:height, x + 1, 3] = 255

    return Image.fromarray(np.clip(values, 0, 255).astype(np.uint8))


def ledge_pillar(height=26):
    # a stack of stones holding up the turf ledge off the fig boulder, which hung with nothing under
    # it (round 8, row 6): the arch painting's own pillar under its slab, fern at its foot
    from kr_cut import keyed, resized, trimmed
    from kr_props import finished

    column = trimmed(keyed('kr-tile-hill-arch').crop((1120, 292, 1295, 575)))

    return finished(resized(column, height / column.height), 'hill', 0.12, 32)


def ship_rib(height=36):
    # a frame timber standing proud of the hull where its deck steps down, over the joint where the
    # planks' shade changed on a straight line (round 9, row 10); iron bolts down it
    width = 5
    values = np.zeros((height, width, 4))
    for x in range(width):
        tone = TIMBER['light'] if x == width - 1 else TIMBER['dark'] if x == 0 else TIMBER['mid']
        values[:, x, :3] = tone
        values[:, x, 3] = 255
    values[0, :, :3] = TIMBER['light']
    for y in range(4, height, 7):
        values[y, 2, :3] = (150, 156, 150)

    return Image.fromarray(np.clip(values, 0, 255).astype(np.uint8))


def wall_niche(width=22):
    # a lantern burning in a niche cut in the cave wall of the gully and the hollow, so a fighter
    # down there stands against light (round 10, row 0); the lamp lift's own lit niche
    from kr_lift_shaft import piece
    from kr_props import finished

    return finished(piece('kr-shaft-dressing', 3, width), 'hill', 0.04, 32)


def cargo_boom(width=124, height=14, seed=47):
    # a cargo boom off the main mast over the main deck, which the spar's ropes and the pallet's
    # chains hang from (round 10, row 4): its heel lashed to the mast, a stay up off the screen
    rng = np.random.default_rng(seed)
    values = np.zeros((height, width, 4))
    for y in range(6, 11):
        for x in range(width):
            tone = TIMBER['light'] if y == 6 else TIMBER['dark'] if y == 10 else TIMBER['mid']
            values[y, x, :3] = np.array(tone) * (0.9 + 0.15 * rng.random())
            values[y, x, 3] = 255
    for x in range(0, 6):
        values[5:12, x, :3] = (88, 72, 56) if x % 2 else (58, 48, 40)
        values[5:12, x, 3] = 255
    for i in range(0, 7):
        values[6 - i, width - 3 - i * 4:width - 3 - i * 4 + 4, :3] = (88, 72, 56)
        values[6 - i, width - 3 - i * 4:width - 3 - i * 4 + 4, 3] = 255
    values[5:12, width - 3:width, :3] = (40, 44, 46)
    values[5:12, width - 3:width, 3] = 255

    return Image.fromarray(np.clip(values, 0, 255).astype(np.uint8))


def bits():
    return {
        'dress/cargo-boom': cargo_boom(),
        'dress/wall-niche': wall_niche(),
        'dress/ship-rib': ship_rib(),
        'dress/ledge-pillar': ledge_pillar(),
        'dress/sea-rocks': sea_rocks(),
        'dress/roof-post': roof_post(),
        'dress/sky-spar': sky_spar(),
        'fx/lantern-wash': lantern_wash(),
    }
