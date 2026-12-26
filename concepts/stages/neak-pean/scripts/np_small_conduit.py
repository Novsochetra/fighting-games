"""The Conduit's oil lamp, cut from the painting: the clay lamp on its stone.

    dress/cz-lamp-0..2         17 x 18

    ~/flux3-env/bin/python np_small_conduit.py
"""
from PIL import Image

import np_art
from np_air_birds import cooled
from np_art import graded, save
from np_dress_water_motion import flickering
from np_settle import settled
from np_small_cut import lifted

LAMPS = np_art.RAW / 'neak-pean/np-lamps_00001_.png'
BOWLS = ((48, 206, 196, 332), (260, 194, 408, 332))


def on_canvas(piece, size):
    canvas = Image.new('RGBA', size)
    canvas.alpha_composite(piece, ((size[0] - piece.width) // 2, size[1] - piece.height))

    return canvas


def lamp():
    pair = [on_canvas(lifted(LAMPS, box, wide=16, colours=14), (17, 18)) for box in BOWLS]

    return {f'cz-lamp-{i}': frame for i, frame in enumerate([*pair, flickering(pair[0], room=0)[1]])}


def build():
    return {name: settled(graded(cooled(picture), (0.96, 0.95, 0.93), 0.92)) for name, picture in lamp().items()}


if __name__ == '__main__':
    for name, picture in build().items():
        save(picture, f'dress/{name}.png')
