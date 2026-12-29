"""The big ordered pieces: the fishers' long house, the gallery arch, the great rain tree, the
frangipani trees and the wheel's channel."""
import numpy as np
from PIL import Image

from pb_dress_day_tools import canvas, columns, graded, keep, lay, noise, rows, small
from pb_dress_day_ordered import aged, olive, thing


def fisher_house():
    """A shorter house than painted, its posts inside the stage's 160 columns and its ridge 47 over
    the floor, where the roof deck is walked. The caged bird's bay is left out."""
    house = thing('fisher-house')
    short = columns(house, (0, 30), (60, 198), (340, 379))
    low = rows(short, (0, 30), (36, 64), (67, 72))
    thatch = graded(low.crop((0, 0, low.width, 29)), (0.95, 0.98, 1.02), 0.8)
    lay(low, thatch, 0, 0)
    keep('fisher-house', low, 'bridge', behind=True, sink=3, lit=[[76, 37]])
    lean = rows(columns(house, (0, 30), (60, 120), (340, 379)), (0, 30), (36, 64), (67, 72))
    lay(lean, graded(lean.crop((0, 0, lean.width, 29)), (0.95, 0.98, 1.02), 0.8), 0, 0)
    keep('fisher-leanto', lean, 'bridge', behind=True, sink=3, lit=[[76, 37]])


def gallery():
    gate = olive(thing('laterite-gate'))
    low = rows(gate, (0, 36), (46, 104), (138, 171))
    wide = columns(low, (10, 150), (195, 262), (296, 326))
    narrow = columns(low, (60, 150), (195, 262))
    for name, picture in (('gallery-arch', wide), ('gallery-arch-narrow', narrow),
                          ('gallery-stump', columns(low, (256, 326)))):
        keep(name, broken_left(picture), 'stair', behind=True, sink=3)


def broken_left(picture):
    """A block's cut left side broken into stones, so that it is no straight edge."""
    pixels = np.asarray(picture.convert('RGBA')).copy()
    for y in range(picture.height):
        pixels[y, :int(noise(y // 9, 2, 7) * 8 + noise(y // 3, 3, 7) * 3)] = 0

    return Image.fromarray(pixels)


def rain_tree():
    """Without the earth painted under it: its roots go down into the bank's own ground."""
    tree = graded(olive(thing('rain-tree')), (0.95, 0.96, 1.0), 0.84)
    keep('rain-tree', small(tree.crop((0, 0, tree.width, 208)), factor=0.56), 'river', behind=True,
         sink=4)


def frangipanis():
    names = ('frangipani-young', 'frangipani', 'frangipani-great', 'frangipani-old')
    factors = (0.8, 0.9, 0.96, 0.8)
    for index, (name, factor) in enumerate(zip(names, factors)):
        tree = thing('frangipani', index, 418)
        keep(name, small(tree, factor=factor), 'stair', behind=True, sink=3)


def axle_post():
    """The post that holds the axle, taken off the painted wheel: it stands while the wheel turns."""
    wheel = thing('water-wheel', 0, 418)
    out = canvas(26, wheel.height - 70)
    lay(out, wheel.crop((70, 90, 90, wheel.height)), 4, 20)
    hub = wheel.crop((66, 70, 92, 91))
    round_hub = canvas(*hub.size)
    for y in range(hub.height):
        for x in range(hub.width):
            if (x - 13) ** 2 + (y - 9) ** 2 <= 150:
                round_hub.putpixel((x, y), hub.getpixel((x, y)))
    lay(out, round_hub, 0, 0)

    return out


def wheel_channel():
    channel = small(aged(thing('water-wheel', 1, 418)), factor=0.55)
    keep('wheel-channel', channel, 'river', behind=True, sink=2)
    keep('wheel-post', small(aged(axle_post()), factor=0.6), 'river', sink=2)


def build():
    fisher_house()
    gallery()
    rain_tree()
    frangipanis()
    wheel_channel()
