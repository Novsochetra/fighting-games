"""Balaha upside down in the lake, at his gallop and in his poses. What the raft and his hooves throw up is
in np_water_raft.py, the False Naga that swims under it in np_false_naga_lake.py, the trees that pass before the island in
np_gallop_covers.py."""
import numpy as np
from PIL import Image

from np_art import grown
from np_gallop_horse import LAKE, row
from np_whole import whole

DEEP_LAKE = np.array([58, 122, 120], float)
# sums of red, green and blue: his outline's ink, the slate a stray bit of it has, and his white
INK, SLATE, WHITE = 110, 230, 500


def without_outline(frame):
    """The ink round him goes, and what is left of it on his white; his eye and nostril stay."""
    frame = frame.copy()
    tone, solid = frame[..., :3].sum(-1), frame[..., 3] > 0
    frame[(tone < INK) & solid & grown(~solid, 2)] = 0
    solid = frame[..., 3] > 0
    frame[(tone < SLATE) & solid & grown(~solid, 1) & grown(solid & (tone > WHITE), 1)] = 0

    return frame


def mirrored_frames(name, width, height, anchor):
    """Each frame upside down in the lake, squashed to half, its outline gone and deeper in the lake's teal
    the further it is from his hooves; its first row is where his hooves stand. The game breaks it into ripples (reflection.js)."""
    sheet = np.asarray(Image.open(LAKE / name).convert('RGBA')).astype(int)
    cells = []
    for i in range(sheet.shape[1] // width):
        frame = without_outline(sheet[:anchor, i * width:(i + 1) * width])[::-1]
        flat = frame[(np.arange(int(anchor * 0.56)) / 0.56).astype(int)]
        cell = np.zeros((height, width, 4), np.uint8)
        for y in range(min(height, len(flat))):
            cell[y] = flat[y]
            sunk = np.interp(y / height, [0, 1], [0.42, 0.62])
            cell[y, :, :3] = flat[y, :, :3] * (1 - sunk) + DEEP_LAKE * sunk

        cells.append(whole(Image.fromarray(cell)))

    return row(cells)


def main():
    mirrored_frames('np-horse.png', 148, 58, 104).save(LAKE / 'np-horse-mirror.png', optimize=True)
    mirrored_frames('np-horse-poses.png', 148, 76, 136).save(LAKE / 'np-horse-poses-mirror.png', optimize=True)


if __name__ == '__main__':
    main()
