"""What rides the flood up the shaft under the hoist: the raiders' own things swept out of the Cave, foam
where the water works round the pier, standing waves, and the hoist's lamp broken all the way down it. One
strip in four frames, laid with the ride's water (`phnom-da-hoist-flood.js`); its row `LINE` is the water's."""
import numpy as np
from PIL import Image

from pd_art import BACKDROPS
from pd_hill_kit import picture_of
from pd_kit_matter import noise

SIZE, LINE = (640, 84), 22
FOAM, PALE, DEEP = (238, 234, 216), (182, 181, 168), (68, 52, 34)
LAMP = [(255, 226, 150), (250, 184, 92), (214, 130, 58)]
# (picture, whether it plays, its middle, how many of its last rows lie on or under the line)
THINGS = [('cut-adrift-plank', True, 46, 5), ('canal-jar', True, 118, 3), ('court-crate-adrift', False, 176, 1), ('cut-adrift-runner', True, 402, 4),
          ('canal-coconuts', True, 470, 3), ('cut-adrift-plank', True, 548, 5), ('court-crate-adrift', False, 610, 1),
          ('cut-adrift-plank', True, 250, 34), ('cut-adrift-runner', True, 84, 46), ('canal-jar', True, 384, 38)]
# the lamp's column, the pier's edges; waves as (middle, rows under the line, half their width)
LIT, PIER = 333, (228, 268)
WAVES = [(92, 9, 38), (212, 16, 50), (300, 30, 44), (156, 36, 62), (420, 13, 46), (512, 27, 58), (590, 11, 30), (40, 28, 34), (366, 45, 52)]


def adrift(frame):
    scene = Image.new('RGBA', SIZE)
    waves(scene, frame)
    lamp(scene, frame)
    for i, (name, plays, middle, sunk) in enumerate(THINGS):
        piece = Image.open(BACKDROPS / f'dress/{name}{f"-{frame}" if plays else ""}.png').convert('RGBA')
        bob = (0, 1, 1, 0)[(frame + i) % 4]
        scene.alpha_composite(piece, (middle - piece.width // 2, LINE + sunk - piece.height + bob))

    return collar(scene, frame)


def waves(scene, frame):
    """Long low swells that stand where they are: a lit back, a dark face under it, broken at the ends."""
    pixels = np.asarray(scene).astype(float)
    for i, (middle, down, half) in enumerate(WAVES):
        slide = (0, 1, 2, 1)[(frame + i) % 4]
        for x in range(-half, half):
            share = 1 - abs(x) / half
            lift = int(round(share ** 0.8 * 2.6))
            held = noise((128, 8), (9, 8), 491 + i)[0][(x + half) % 128] + share * 1.3
            row, column = LINE + down - lift, middle + x + slide
            if held > 0.35 and 0 <= column < SIZE[0]:
                pixels[row, column] = (*(FOAM if held > 1.0 else PALE), 210)
                pixels[row + 1, column] = (*PALE, 90)
                for under in range(2, 3 + lift):
                    pixels[row + under, column] = (*DEEP, 120)
    scene.paste(picture_of(pixels))


def lamp(scene, frame):
    """The lamp's light in dashes that drift off its line, longest near the top."""
    pixels = np.asarray(scene).astype(float)
    random = np.random.default_rng(500 + frame)
    for step, down in enumerate(range(3, 56, 4)):
        half = max(1, round(8 - step * 0.45 + random.uniform(-1.5, 1.5)))
        middle = LIT + round(random.uniform(-1, 1) * (1 + step * 0.4))
        pixels[LINE + down, middle - half:middle + half] = (*LAMP[min(step // 4, 2)], 215 - step * 11)
        pixels[LINE + down + 1, middle - half // 2:middle + half // 2] = (*LAMP[min(step // 3 + 1, 2)], 150 - step * 8)
    scene.paste(picture_of(pixels))


def collar(scene, frame):
    """Foam worked up against both sides of the pier, trailing off along the water."""
    pixels = np.asarray(scene).astype(float)
    wave = noise((160, 32), (4, 3), 511 + frame)
    for x in range(PIER[0] - 26, PIER[1] + 27):
        off = max(PIER[0] - x, x - PIER[1], 0)
        tall = 3.2 * np.clip(1 - off / 26, 0, 1) ** 1.5 + wave[0, x % 160] * 1.3
        for up in range(-1, int(round(tall))):
            pixels[LINE - up, x] = (*(FOAM if up > 0 else PALE), 240)

    return picture_of(pixels)
