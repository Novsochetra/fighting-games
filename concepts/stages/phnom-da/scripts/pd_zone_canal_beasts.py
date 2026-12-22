"""The old canal's beasts: the far egrets, solid in the pale greys of the far bank; the landing's tabby asleep in
the dry; the duck and the water snake, each drawing its wake after it."""
import numpy as np
from PIL import Image

from pd_art import BACKDROPS
from pd_back_water_kit import picture_of
from pd_dress_water_motion import shadowed
from pd_zone_canal_things import drawn
from pd_zone_canal_wet import SILT, broken

# a far egret on the wing, seen from its side, heading left: l the lit pale, s its shaded one
FAR = {'l': (186, 197, 196), 's': (148, 163, 168)}
FAR_BEATS = [['........ll..',
              '.......lls..',
              '......lls...',
              'l....lls....',
              '.llllllssss.',
              '....sss.....'],
             ['............',
              '......lll...',
              '.....llls...',
              'l...llls....',
              '.llllllssss.',
              '....sss.....'],
             ['............',
              '............',
              '............',
              'l...........',
              '.lllllllssss',
              '...sssssss..'],
             ['............',
              '............',
              'l...........',
              '.llllllssss.',
              '....llss....',
              '.....ls.....']]


def far_egret(frame):
    pixels = drawn(12, 6)
    for row, line in enumerate(FAR_BEATS[frame]):
        for column, mark in enumerate(line):
            if mark in FAR:
                pixels[row, column] = (*FAR[mark], 255)

    return picture_of(pixels)


# a tabby curled up with its chin on its paws and its tail brought round: as it breathes out, as it breathes in, and
# with one ear turned to whoever steps ashore
TABBY = {'k': (14, 16, 18), 'd': (44, 34, 28), 's': (62, 44, 32), 'm': (98, 76, 50), 'b': (132, 107, 72), 'l': (166, 138, 94),
         'w': (221, 216, 192), 'g': (178, 170, 140), 'c': (196, 134, 122)}
ASLEEP = [['...................',
           '..........kkkkkk...',
           '..k...k.kklslslkk..',
           '.kbk.kbklbslsbsblk.',
           '.kbcklbkbbsbsbbbblk',
           '.kbbsbbbdbbbbbbmmbk',
           'kbbbbbbbdbbbbbmbbbk',
           'kwbddbbmdbbbbmbbbmk',
           'kcwwbbgmddmmmmbbmmk',
           '.kwwggdslllsllsllk.',
           '..kkkkkkkkkkkkkkk..'],
          ['..........kkkkkk...',
           '........kklslslkk..',
           '..k...k.klbslsbsblk',
           '.kbk.kbklbsbsbsbblk',
           '.kbcklbkbbsbsbbbbbk',
           '.kbbsbbbdbbbbbbmmbk',
           'kbbbbbbbdbbbbbmbbbk',
           'kwbddbbmdbbbbmbbbmk',
           'kcwwbbgmddmmmmbbmmk',
           '.kwwggdslllsllsllk.',
           '..kkkkkkkkkkkkkkk..']]
ASLEEP.append([*ASLEEP[0][:2], '....k.k.kklslslkk..', '..kbkkbklbslsbsblk.', *ASLEEP[0][4:]])


def cat(frame):
    lines = ASLEEP[frame]
    pixels = drawn(len(lines[0]), len(lines))
    for row, line in enumerate(lines):
        for column, mark in enumerate(line):
            if mark in TABBY:
                pixels[row, column] = (*TABBY[mark], 255)

    return shadowed(picture_of(pixels), spread=1)


def wake(pixels, stem, reach, frame):
    """A V on the water behind what swims to the right, its point at `stem` (column, row): a level far
    arm, a near one falling away toward the eye, both broken and slipping back."""
    x, line = stem
    for back in range(reach):
        fade = 1 - back / reach
        for down, seed in ((-round(back * 0.05), 12), (1 + round(back * 0.13), 47)):
            row, column = line + down, x - back
            shown = broken(back - frame * 2, seed) or back < 4
            if shown and 0 <= row < pixels.shape[0] and column >= 0 and pixels[row, column, 3] < 255:
                pixels[row, column] = (*SILT[3], round(90 + 150 * fade))
                if down > 0 and row + 1 < pixels.shape[0] and pixels[row + 1, column, 3] == 0:
                    pixels[row + 1, column] = (*SILT[0], round(130 * fade))


def swimming(name, frame, reach, line, room=5):
    """The swimmer at the right end of a wider picture, as long again on its left as its wake reaches and
    the same on its right, so that the game turns it about its own middle; the water's row under it."""
    body = np.array(Image.open(BACKDROPS / f'dress/{name}-{frame}.png').convert('RGBA'))
    solid = np.flatnonzero((body[..., 3] == 255).any(1))
    body = body[solid.min():solid.max() + 1]
    height = body.shape[0] + room
    pixels = drawn(body.shape[1] + reach * 2, height)
    pixels[:body.shape[0], reach:reach + body.shape[1]] = body
    columns = np.flatnonzero((body[line - body.shape[0]:, :, 3] == 255).any(0))
    wake(pixels, (reach + int(columns.max()), body.shape[0] - 1), reach + int(columns.max()), frame)

    return picture_of(pixels)


def duck(frame):
    return swimming('duck', frame, 30, 0)


def snake(frame):
    return swimming('snake', frame, 24, 0)
