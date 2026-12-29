"""The stalagmites of the Deep, cut out of the great painting and taken into the cave's own umber, each dry and,
for near the fall, wet and paler.

    python pb_zone_deep_spires.py          # writes dress/dp-spire-<letter>.png and dp-spire-<letter>-wet.png
"""
import numpy as np

from pb_art import grown, save
from pb_layers_cave_kit import read
from pb_zone_deep_labels import labels_of
from pb_zone_deep_tones import pictured, relit

# the painting is read this wide, and the boxes are on it
DRAWN = 624
BOXES = {'a': (142, 149, 163, 176), 'c': (206, 179, 226, 206), 'g': (20, 143, 36, 171)}


def spire(name):
    left, top, right, bottom = BOXES[name]
    piece = np.asarray(read('cavern-deep', DRAWN))[top:bottom, left:right].copy()
    red, blue = piece[..., 0].astype(int), piece[..., 2].astype(int)
    labels, count = labels_of(red > blue + 4)
    sizes = np.bincount(labels.ravel(), minlength=count + 1)
    kept = (labels > 0) & (sizes[labels] > 24)
    piece[~(grown(kept, 1) & (red > 0.3 * blue))] = 0

    return piece


def main():
    for name in BOXES:
        piece = spire(name)
        flat = np.zeros(piece.shape[:2])
        level = np.interp(np.arange(piece.shape[0]), [0, piece.shape[0] * 0.5, piece.shape[0]], [0.4, 0, -0.6])
        shade = np.repeat(level[:, None], piece.shape[1], axis=1)
        save(pictured(relit(piece, shade, flat, flat + (name != 'g'))), f'dress/dp-spire-{name}{"-wet" if name != "g" else ""}.png')


if __name__ == '__main__':
    main()
