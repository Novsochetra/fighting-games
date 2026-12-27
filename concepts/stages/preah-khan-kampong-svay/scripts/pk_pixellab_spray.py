"""The jet of water out of the elephant's lifted trunk (`boats/elephant-spray`), painted by PixelLab (`pixellab/spray`): it shoots up, tears
open and falls while the trunk is held up (eight frames), lets go of the trunk, comes down on the pool, is torn into rags and drops, and the
pool is flat again.

    ~/flux3-env/bin/python pk_pixellab_spray.py
"""
from pk_pixellab_strips import SPRITES, coloured, inks, packed, painted, without_specks

BLOWS = [*(f'rise-{i}' for i in range(1, 6)), *(f'blows-{i}' for i in range(1, 4))]
LETS_GO = ['lets-go', 'comes-down-1', 'comes-down-2', 'torn', 'drops', 'splash', *(f'sinks-{i}' for i in range(1, 5))]
# whose splash a moment stands in, from which row of that one, and the row its own water ends at: its own was cut by the picture's edge
# (`lets-go`), or smaller than the one before it (`torn`)
SPLASH_OF = {'lets-go': ('lands', 158, 158), 'torn': ('leaps', 144, 157)}
# drops hung over the splash once more after the last of them had fallen: nothing is in the air above this row
AIR_TO = {'splash': 95, 'sinks-1': 112, 'sinks-2': 135, 'sinks-3': 155, 'sinks-4': 165}
# as it was painted, and the same in the olive of this evening's lake; the last three are the low sun on it
WATER = inks('#3f5c55', '#55786f', '#6f9488', '#8bab9b', '#a9c2ad', '#d9dcc0', '#f6e2c0', '#fff4d8', '#f2c684')
LAKE = inks('#46543f', '#5e6e51', '#7a8a68', '#98a67f', '#b6bf98', '#dfdab5', '#f6e2c0', '#fff4d8', '#f2c684')
SPECK = 2


def moment(name):
    water = painted(f'spray/{name}')
    water[:AIR_TO.get(name, 0)] = 0
    if name in SPLASH_OF:
        other, first, last = SPLASH_OF[name]
        splash = painted(f'spray/{other}')
        water[last:] = 0
        splash[:first] = 0
        water = water * (splash[..., 3:] == 0) + splash

    return coloured(without_specks(water, SPECK), WATER, LAKE)


if __name__ == '__main__':
    packed('elephant-spray', [moment(name) for name in BLOWS + LETS_GO], SPRITES.parent / 'boats')
