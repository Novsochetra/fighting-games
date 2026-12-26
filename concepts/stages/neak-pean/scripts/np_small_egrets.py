"""The egrets the Gallop puts up, two pixels to a world pixel, legs and all as `chatgpt/egret-fly.png`
paints them.

    sprites/lake/np-egrets.png, np-egrets-far.png   standing, crouched, wings up, level and down, gliding

    ~/flux3-env/bin/python np_small_egrets.py
"""
import numpy as np
from PIL import Image

from np_air_birds import CROUCH, DOWN, EGRET, GLIDE, LEVEL, LIFTED, STAND, UP, cooled, eye_of
from np_gallop_horse import LAKE, row
from np_settle import settled
from np_small_cut import lifted_at

POSES = (STAND, CROUCH, UP, LEVEL, DOWN, GLIDE)
RIM = (52, 58, 66)
# (cell, painting px to a game px, the column a standing one's bill reaches, the feet's row, the eye in flight)
NEAR = ((68, 60), 6.5, 58, 56, (48, 22))
FAR = ((42, 38), 10.9, 35, 35, (29, 14))


def rimmed(picture):
    """The painter's black a step toward the lake's slate."""
    pixels = np.asarray(picture).copy()
    dark = (pixels[..., 3] > 0) & (pixels[..., :3].max(-1) < 60)
    pixels[dark, :3] = RIM

    return Image.fromarray(pixels)


def egrets(look):
    """Standing ones by their feet, flying ones by their eye, which stays still as the wings beat."""
    (width, height), per, tip, foot, eye = look
    cells = []
    for i, box in enumerate(POSES):
        piece = rimmed(cooled(lifted_at(EGRET, box, per, colours=18)))
        spot = (tip - piece.width, foot - piece.height)
        if i > 1:
            across, down = eye_of(box, per)
            spot = (eye[0] - across, eye[1] - down - (box in LIFTED))

        cell = Image.new('RGBA', (width, height))
        cell.paste(piece, spot)
        cells.append(cell)

    return row(cells)


def main():
    settled(egrets(NEAR), 0.045).save(LAKE / 'np-egrets.png', optimize=True)
    settled(egrets(FAR), 0.045).save(LAKE / 'np-egrets-far.png', optimize=True)


if __name__ == '__main__':
    main()
