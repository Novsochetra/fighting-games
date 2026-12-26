"""The raiders' boat that lies in their boat house (np_zone_causeway_boathouse.py), out of
../chatgpt/rework/c-boathouse.png, where it has the deepest hull: cut out along its own rim, with its paddle, its
ropes and rings. Its planked side lies in the lamp's light and its inside in the shade, or so small it is only a
frame of bright laths."""
import numpy as np
from PIL import Image, ImageChops, ImageDraw

from np_art import MISSION
from np_fit import onto, palette_of, shrunk
from np_settle import settled
from np_zone_causeway_painted import tinted

PAINTING = MISSION / 'chatgpt/rework/c-boathouse.png'
# as wide as the house's own painting, whose px it shares; the painter's own pixels across it, and its few colours
WIDE, OWN, COLOURS = 134, 384, 14
PX = 1536 / WIDE
# in the painting's own px, from this corner on
CORNER = (205, 637)
BOAT = [(57, 8), (75, 3), (90, 20), (104, 42), (130, 55), (136, 66), (220, 84), (400, 92), (536, 97), (470, 66), (452, 74),
        (434, 66), (455, 27), (473, 36), (470, 50), (560, 97), (640, 100), (800, 110), (930, 118), (980, 112), (985, 100),
        (1000, 95), (1018, 74), (1040, 68), (1044, 76), (1022, 106), (1040, 125), (1065, 100), (1060, 60), (1085, 50),
        (1100, 60), (1115, 90), (1108, 120), (1080, 125), (1045, 135), (1012, 132), (990, 140), (960, 185), (920, 220),
        (880, 249), (240, 250), (190, 215), (150, 175), (135, 162), (105, 162), (65, 135), (50, 115), (20, 125), (5, 100),
        (10, 70), (28, 50), (60, 90), (75, 125), (116, 148), (100, 90), (85, 60), (70, 35)]
SIDE = [(112, 92), (140, 120), (190, 150), (270, 170), (400, 180), (560, 184), (700, 183), (850, 172), (930, 155), (985, 130),
        (960, 185), (920, 220), (880, 249), (240, 250), (190, 215), (150, 175)]
INSIDE = [(140, 72), (220, 84), (400, 92), (560, 97), (640, 100), (800, 110), (930, 118), (970, 120), (900, 148), (800, 162),
          (560, 168), (400, 164), (280, 152), (200, 130)]
OLD_WOOD = dict(multiply=(0.9, 1.05, 1.04), saturation=0.55)
SIDE_LIT = dict(multiply=(1.35, 1.42, 1.3), saturation=0.75)
INSIDE_DARK = dict(multiply=(0.55, 0.58, 0.6), saturation=0.8)


def shape(size, corners):
    mask = Image.new('L', size, 0)
    ImageDraw.Draw(mask).polygon([((x + CORNER[0]) / PX, (y + CORNER[1]) / PX) for x, y in corners], fill=255)

    return mask


def small():
    """By whole colours, as the room it lies in."""
    whole = Image.open(PAINTING).convert('RGBA')
    own = whole.resize((OWN, round(whole.height * OWN / whole.width)), Image.BOX)
    around = [round((edge + CORNER[i % 2]) * OWN / whole.width) for i, edge in enumerate((45, 0, 1060, 250))]

    return shrunk(onto(own, palette_of([own.crop(around)], COLOURS)), width=WIDE)


def boat():
    wood = tinted(small(), **OLD_WOOD)
    for corners, tone in ((SIDE, SIDE_LIT), (INSIDE, INSIDE_DARK)):
        wood.paste(tinted(wood, **tone), (0, 0), shape(wood.size, corners))

    alone = settled(wood, 0.03)
    alone.putalpha(ImageChops.darker(shape(wood.size, BOAT), wood.getchannel('A')))
    pixels = np.asarray(alone.crop(alone.getbbox())).copy()
    pixels[pixels[..., 3] == 0] = 0

    return Image.fromarray(pixels)
