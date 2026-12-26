"""The stones of the roofs that give way, out of ChatGPT's sheet `weak-r`: the loose ones in the second roof, whole,
cracked, falling and gone, and the sagging ridge, whole and braced, in the tones of the roofs they lie in."""
import numpy as np

from bm_new_grade import graded, like_screen
from bm_new_join import shorter
from bm_new_roofs_things import ART, cuts, reduced
from bm_new_sheet import saved

# the roof under the fig and the ridge under the porch on the finished screens: (columns, rows)
ROOF, RIDGE = ((206, 262), (86, 108)), ((200, 300), (134, 146))
WIDTH, ROWS, STUMP = 72, 38, 13
# they lie a little in the shade of the tree on the sheet, and in the sun on the road
SUNNY = np.array([1.12, 1.09, 1.0])


def roof(part, width):
    # the ribs are longer on the sheet than on the road's roof
    return shorter(reduced(part, width, round(part.shape[0] * 0.92)), (14, 38), round(part.shape[0] * 0.92) - ROWS, 3)


def main():
    parts = cuts('weak-r')
    tone = like_screen(parts[0], *ROOF, 'fig-a')
    whole, cracked, falling, west, east = (graded(part, tone) for part in parts[:5])
    middle, stumps = np.zeros((ROWS, WIDTH, 4), int), np.zeros((ROWS, WIDTH, 4), int)
    middle[:, 12:60] = roof(falling, 48)
    stumps[:, :STUMP], stumps[:, -STUMP:] = roof(west, STUMP), roof(east, STUMP)
    for index, frame in enumerate((roof(whole, WIDTH), roof(cracked, WIDTH), middle, stumps)):
        frame[..., :3] = np.minimum(frame[..., :3] * SUNNY, 255)
        saved(frame, f'{ART}/dress/roofs-weak-{index}.png')

    tone = like_screen(parts[5], *RIDGE, 'porch-b')
    for index, part in enumerate(parts[5:7]):
        saved(graded(reduced(part, 82, 36), tone), f'{ART}/dress/roofs-ridge-{index}.png')


if __name__ == '__main__':
    main()
