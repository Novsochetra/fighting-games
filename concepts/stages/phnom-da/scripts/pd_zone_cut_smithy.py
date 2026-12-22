"""The quarry smith's place on the yard's bench: his forge of laterite under the overhang with the wedges heating in
it, the twin bamboo bellows beside it, the iron on its block with hammer and tongs, and what he left half sawn."""
import numpy as np

from pd_dress_hill_fire import warmed
from pd_dress_hill_lift import finished, lift, shadowed
from pd_dress_hill_tone import BARK, WOOD
from pd_hill_kit import picture_of, rgba
from pd_zone_cut_flames import FRAMES, fire, laid, warm_rim
from pd_zone_cut_hearth import EMBERS, heaped
from pd_zone_cut_half_cut import half_cut
from pd_zone_cut_stack import STONE, face
from pd_zone_cut_wares_drawn import CANE, STEEL
from pd_zone_cut_wood import pole

# the forge's picture: its table's top row, and the last row of it
WIDE, TALL, TABLE = 58, 46, 32
HEARTH = (36, 13, 5)
TONGUES = [(28, TABLE - 3, 2.6, 12, 0), (34, TABLE - 3, 4.2, 18, 2), (40, TABLE - 3, 3.2, 14, 4), (45, TABLE - 2, 2, 8, 1)]
FIRE = (36, TABLE - 6)
# how far the light reaches in each frame, a beat behind the flames
REACHES = (30, 28, 30, 32, 33, 31)
BLOCKS = [((17, 32, 20, 7), 3.5), ((38, 32, 18, 7), 3.2), ((18, 39, 12, 7), 2.8), ((31, 39, 24, 7), 2.6)]
# their stone goes a step toward wine from the coals down, where whoever fights stands before it
WINE = (0.94, 0.86, 1.0)
# the bellows' bamboo, as grey as the trestle's timber: straw would be the raiders' skin
WEATHERED = [tuple(round((cane + bark) / 2) for cane, bark in zip(*pair)) for pair in zip(CANE, BARK)]

IRON = [(30, 26, 30), (58, 56, 60), (98, 100, 102)]


def bar(pixels, start, end, hot, wide=2):
    """An iron bar from its cold end to its hot one."""
    (x, row), (to_x, foot) = start, end
    steps = max(abs(to_x - x), abs(foot - row))
    for step in range(steps + 1):
        share = step / steps
        column, down = round(x + (to_x - x) * share), round(row + (foot - row) * share)
        for side in range(wide):
            glows = share > 1 - hot
            tone = EMBERS[min(int((share - 1 + hot) / hot * 3), 2)] if glows else IRON[2 - side]
            pixels[down, column + side] = (*tone, 255)
        pixels[down, column + wide, :3] = IRON[0]


def table():
    """Four blocks of the quarry's own stone, their joints apart, and the lip that holds the coals."""
    pixels = np.zeros((TALL, WIDE, 4))
    pixels[TABLE:TALL, 18:55] = (*STONE[0], 255)
    for i, (box, light) in enumerate(BLOCKS):
        face(pixels, box, light, 130 + i)
    pixels[TABLE + 1:TALL, 17:56, :3] *= WINE
    for x, tall in ((18, 3), (19, 4), (20, 3), (53, 4), (54, 3)):
        pixels[TABLE - tall:TABLE, x, :] = (*STONE[3 if x < 30 else 1], 255)

    return pixels


def bellows(pixels):
    """Two bamboo cylinders side by side, the rod of one pushed down, the other's drawn up, and the pipe that
    blows into the coals."""
    for x, up, seed in ((5, 8, 3), (12, 3, 5)):
        pole(pixels, (x, 27), (x, 27 - up - 4), (1.6, 1.6), WOOD, seed)
        pixels[27 - up - 5:27 - up - 3, x - 2:x + 2] = (*WOOD[3], 255)
        pole(pixels, (x, TALL), (x, 24), (6, 6), WEATHERED, seed + 1, 0.4)
        pixels[24, x - 3:x + 3] = (*CANE[5], 255)
        for row in (31, 39):
            pixels[row, x - 3:x + 3, :3] = CANE[0]
            pixels[row + 1, x - 3:x + 3, :3] = CANE[4]
    pole(pixels, (13, 43), (22, TABLE + 1), (3, 2), WEATHERED, 8, 0.8)

    return pixels


def ironwork(pixels):
    """A splitting wedge and a bar in the coals, their ends red, and the tongs laid across the lip."""
    bar(pixels, (50, TABLE - 11), (41, TABLE - 3), 0.45)
    bar(pixels, (52, TABLE - 5), (44, TABLE - 1), 0.4)
    bar(pixels, (21, TABLE - 11), (29, TABLE - 3), 0.25, 1)
    bar(pixels, (24, TABLE - 13), (30, TABLE - 3), 0.25, 1)

    return pixels


def forge(frame):
    """`cut-forge`: its last row is the table's."""
    bed = heaped(ironwork(bellows(table())), frame, HEARTH, TABLE - 1)
    lit = warm_rim(warmed(picture_of(bed), *FIRE, REACHES[frame], 0.36), FIRE, 40)

    return picture_of(laid(rgba(lit), fire((WIDE, TALL), TONGUES, frame)))


ANVIL = (26, 28)
# the fire as the anvil's own picture counts it
FROM_ANVIL = (62, 8)


def anvil():
    """`cut-anvil`: an iron face let into a block of the stone, the hammer lying on it, the tongs leant on its side."""
    wide, tall = ANVIL
    pixels = np.zeros((tall, wide, 4))
    face(pixels, (5, tall - 13, 17, 13), 3.5, 141)
    for down, (left, right, tone) in enumerate(((3, 24, 4), (3, 24, 2), (5, 22, 1), (8, 19, 0))):
        pixels[tall - 17 + down, left:right] = (*STEEL[tone], 255)
    hammer = rgba(finished(lift('tile-foot-dress-r2', 3, 7), 'cut').rotate(90, expand=True))
    solid = hammer[..., 3] > 200
    pixels[tall - 17 - hammer.shape[0]:tall - 17, 6:6 + hammer.shape[1]][solid] = hammer[solid]
    for (x, row), (to_x, foot) in (((1, tall - 15), (4, tall - 1)), ((4, tall - 16), (3, tall - 1))):
        for step in range(foot - row + 1):
            pixels[row + step, round(x + (to_x - x) * step / (foot - row))] = (*STEEL[2 if step < 9 else 1], 255)

    return shadowed(warm_rim(picture_of(pixels), FROM_ANVIL, 60), 'cut')


def smithy():
    return {**{f'cut-forge-{frame}': forge(frame) for frame in range(FRAMES)}, 'cut-anvil': anvil(),
            'cut-half-cut': half_cut()}
