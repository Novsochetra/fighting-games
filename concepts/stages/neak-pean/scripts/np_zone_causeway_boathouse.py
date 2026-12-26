"""The raiders' boat house under their quay (`cw-boathouse`), out of ../chatgpt/rework/cw-boathouse.png: its
slabs, lintel, piers and the room with its shelves, rope, lamp and oars. The boat painted in it is cut out along its
own rim, ropes and rings with it; a deeper one (np_zone_causeway_boat.py) floats there with its keel in the lake,
over its own image and the lamp's. Under the
line the two piers go down to the bed on their own courses, with the dark between them.
Run: PYTHONDONTWRITEBYTECODE=1 ~/flux3-env/bin/python np_zone_causeway_boathouse.py"""
import numpy as np
from PIL import Image, ImageDraw

from np_art import MISSION, pieces, save
from np_fit import onto, palette_of, shrunk
from np_planes import calmed
from np_settle import settled
from np_zone_causeway_boat import boat
from np_zone_causeway_boatwater import SUNK, image_of, under_water
from np_zone_causeway_painted import LIGHT, LINE, drowned, masonry, stone, tinted, walked

REWORK = MISSION / 'chatgpt/rework'
TOP, FOOT = 128, 216
# so wide the painting's paving is as long as the quay; its px from the picture's corner to a game px
WIDE = 134
CORNER, PX = (28, 60), 1536 / WIDE
# in the painting's own px: the room between the stones, and in it the boat with its ropes and rings
ROOM = [(268, 206), (246, 236), (240, 268), (212, 296), (208, 636), (1322, 636), (1326, 356), (1318, 300), (1284, 262),
        (1276, 232), (1252, 206)]
BOAT = [(292, 470), (322, 476), (352, 506), (520, 512), (650, 494), (648, 470), (668, 468), (760, 510), (1160, 512), (1206, 480),
        (1243, 470), (1228, 512), (1262, 540), (1306, 540), (1318, 522), (1346, 526), (1342, 588), (1312, 588), (1304, 556), (1250, 556),
        (1212, 520), (1160, 596), (1090, 624), (420, 624), (372, 596), (330, 528), (278, 554), (222, 546), (214, 582), (192, 580),
        (188, 520), (214, 520), (226, 540), (276, 542), (314, 518)]
# the first column of the boat in the picture, and how many of its rows lie under the line
BERTH, KEEL = 17, 1
# the room is so small that each of its pixels has to be one whole colour of the painting, and those are few:
# the painter's own pixels across the painting, and the colours of the room
OWN, COLOURS = 384, 20
# wood keeps more of its colour than the stones round it, and less of the painting's orange
WOOD = dict(multiply=(0.86, 0.94, 0.98), saturation=0.74)
# the room is duller than the boat in it
DULL = dict(multiply=(0.88, 0.95, 0.96), saturation=0.8)
# what the still water gives back of the lamp: its colour, (row, column, how long)
GLOW, STREAKS = (138, 98, 62), ((3, 73, 9), (6, 77, 6), (10, 75, 4))
JOINT, COOL = 78, np.array((1.0, 1.02, 0.9))
# how the rows of the hull under the line look
SUNKEN = (0.62, 0.82, 0.8)
# the paving's dark outline over its lit edge, which has to be the road's line
RIM = 1
# the rows of the slabs one walks on, with that outline
PAVING = 7
# the room's own dark corner
CORNER_DARK = (18, 44, 25, 50)


def shape(size, corners):
    mask = Image.new('L', size, 0)
    ImageDraw.Draw(mask).polygon([((x - CORNER[0]) / PX, (y - CORNER[1]) / PX) for x, y in corners], fill=255)

    return mask


def jointed(picture):
    """The painting's red-brown joints in the cool dark of the road's other stones."""
    pixels = np.asarray(picture).astype(float)
    light = pixels[..., :3] @ LIGHT
    dark = (light < JOINT) & (pixels[..., 3] > 0)
    pixels[dark, :3] = light[dark, None] * COOL

    return Image.fromarray(pixels.round().astype(np.uint8))


def painted():
    """The house in the road's stone with its room in old wood."""
    pale, brown = (pieces(tone('cw-boathouse', WIDE), gap=2, smallest=60)[0] for tone in (stone, masonry))
    house = calmed(settled(jointed(walked(pale, brown, PAVING))))
    house.paste(room().crop((0, 0, *house.size)), (0, 0), shape(house.size, ROOM))

    return house


def room():
    """By whole colours, so that jars, ropes and planks keep their edges."""
    whole = Image.open(REWORK / 'cw-boathouse.png').convert('RGBA')
    small = whole.resize((OWN, round(whole.height * OWN / whole.width)), Image.BOX)
    corners = [round(edge * OWN / whole.width) for edge in (180, 190, 1360, 646)]
    few = onto(small, palette_of([small.crop(corners)], COLOURS))
    left, top = (round(edge / PX) for edge in CORNER)
    wood = tinted(tinted(shrunk(few, width=WIDE), **WOOD), **DULL)

    return wood.crop((left, top, *wood.size))


def emptied(house):
    """The room without its boat: the dark of its corner goes on there."""
    dark = Image.new('RGBA', house.size)
    corner = house.crop(CORNER_DARK)
    for x in range(0, house.width, corner.width):
        for y in range(0, house.height, corner.height):
            dark.paste(corner, (x, y))

    empty = house.copy()
    empty.paste(dark, (0, 0), shape(house.size, BOAT))

    return empty


def boathouse():
    empty = emptied(painted())
    empty = empty.crop((0, RIM, *empty.size))
    line = LINE - TOP
    out = under_water(empty, line, FOOT - TOP)
    floating, moored = Image.new('RGBA', out.size), boat()
    floating.paste(moored, (BERTH, line + KEEL - moored.height))

    # the tide darkens the piers, not the room behind them
    wet = drowned(out, TOP)
    wet.paste(out.crop((0, 0, out.width, line)), (0, 0), shape(out.size, ROOM).crop((0, 0, out.width, line)))
    wet.alpha_composite(image_of(floating, line))
    for down, column, long in STREAKS:
        wet.paste(GLOW, (column, line + SUNK + down, column + long, line + SUNK + down + 1))

    wet.alpha_composite(drowned(floating, TOP, deep=SUNKEN).crop((0, line, *out.size)), (0, line))
    wet.alpha_composite(floating.crop((0, 0, out.width, line)))

    return wet


if __name__ == '__main__':
    picture = boathouse()
    print(save(picture, 'dress/cw-boathouse.png').name, picture.size)
