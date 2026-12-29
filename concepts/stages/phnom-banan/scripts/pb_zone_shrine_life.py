"""The Shrine Cave's smallest movers, a letter a pixel: the tokay in the fig's leaves on the cliff,
eleven pixels of it, the light that wanders on still water, and the evening's low gold at the mouth."""
import numpy as np
from PIL import Image

from pb_art import BACKDROPS, save
from pb_layers_day_kit import rgb
from pb_life_tools import changed, drawn

INKS = {'K': (38, 46, 44), 'd': (86, 106, 96), 'b': (132, 150, 128), 'c': (206, 208, 168),
        'o': (214, 122, 48), 'e': (18, 18, 16), 'r': (164, 66, 40)}
TOKAY = ['....KKK..',
         '...KbbeK.',
         'K..KobbcK',
         'bKKdbdKK.',
         '.dbobK...',
         '..KbbdKb.',
         '..KdobdK.',
         'bKdbbK...',
         '.KKobK...',
         '...KdbK..',
         '....KobK.',
         '.....KK..']
THROAT = changed(TOKAY, {(6, 3): 'c', (7, 3): 'o', (6, 4): 'K'})
CALL = changed(THROAT, {(7, 2): 'r', (8, 2): 'K', (7, 1): 'b', (8, 1): 'K'})
SHIMMER = [rgb(ink) for ink in ('#8fdccb', '#6cc4b4', '#dff8ea')]


def shimmer(frame, wide=72, tall=12):
    """Level dashes of light, each growing and going on a beat of its own."""
    chance = np.random.default_rng(19)
    out = np.zeros((tall, wide, 4), np.uint8)
    for _ in range(13):
        x, row, long = int(chance.integers(0, wide - 12)), int(chance.integers(0, tall)), int(chance.integers(4, 12))
        beat, ink = int(chance.integers(0, 8)), SHIMMER[int(chance.integers(0, 3)) if row < 3 else int(chance.integers(0, 2))]
        size = round(long * max(0, np.sin((frame + beat) / 8 * 2 * np.pi)))
        start = x + (long - size) // 2
        out[row, start:start + size] = (*(int(value) for value in ink), 255)

    return Image.fromarray(out, 'RGBA')


# the wedge by its columns: (across, its upper edge, its lower edge)
WEDGE = [(0, 0, 66), (60, 22, 92), (120, 46, 118), (196, 78, 146)]
GOLD, HOT = '#ffcc6c', '#ffe9ae'
# the wedge's left end and top row in the zone, and the cliff's picture's left end: the light lies
# behind the rock
AT, CLIFF = (10, 52), -420
# (share of the way down through the wedge, alpha) of its beams
BEAMS = [(0, 0.24), (0.14, 0.5), (0.3, 0.3), (0.42, 0.72), (0.62, 0.4), (0.76, 0.6), (0.92, 0.26)]


def wedge():
    """The sun stands low: its light comes in under the brow and lies far into the cave, in beams that
    fade a step at a time."""
    wide = WEDGE[-1][0]
    out = np.zeros((WEDGE[-1][2], wide, 4), np.uint8)
    across, highs, lows = zip(*WEDGE)
    rock = np.asarray(Image.open(BACKDROPS / 'cliff-face.png'))[..., 3] > 0
    for i in range(wide):
        high, low = np.interp(i, across, highs), np.interp(i, across, lows)
        fade = 1 - np.ceil(((i + 0.5) / wide) ** 1.2 * 9) / 10
        for row in range(round(high), round(low)):
            if AT[0] + i - CLIFF < rock.shape[1] and rock[AT[1] + row, AT[0] + i - CLIFF]:
                continue

            share = max(0, (row - high) / (low - high))
            alpha = [level for start, level in BEAMS if share >= start][-1]
            ink = rgb(HOT if alpha >= 0.6 and i < wide * 0.4 else GOLD)
            out[row, i] = (*(int(value) for value in ink), round(255 * alpha * fade))

    return Image.fromarray(out, 'RGBA')


if __name__ == '__main__':
    save(wedge(), 'fx/zs-wedge.png')
    for pose, rows in enumerate((TOKAY, THROAT, THROAT, CALL)):
        save(drawn(rows, INKS), f'dress/zs-tokay-{pose}.png')

    for frame in range(8):
        save(shimmer(frame), f'fx/zs-shimmer-{frame}.png')
