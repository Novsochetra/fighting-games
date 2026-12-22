"""The village's outlying house in the old canal, flat from the side and up to its floor in the flood:
one lit window, a lamp under its eave, and on its right the fishers' walk with their traps. Light from the
left."""
import numpy as np

from pd_art import graded
from pd_back_water_fields import tones
from pd_back_water_kit import aired, picture_of, pixels_of
from pd_back_water_land import blank
from pd_back_water_lit import jetty, lit, openings
from pd_back_water_pieces import thing
from pd_zone_canal_things import drawn

AIR = (128, 150, 156)
ACROSS = 76
# the rows of the house over the water: its roof, its room, and a hand's breadth of its posts
SHOWN = 78
# only the panes: under them the window frames run into the wall posts
WINDOW_ROWS = (43, 53)
BOARDS = tones('333738', '51524d', '716f62', '9a9682')
CANE = tones('3f4641', '6a6b59', '908c6e', 'b9b48c')
CORD = (192, 198, 184)
FLAME = [(255, 214, 128), (252, 236, 178)]
# the eave lamp's hook on the house's picture
HOOK = (5, 39)


def rainy(picture, share=0.1):
    return aired(graded(picture, (0.76, 0.85, 0.89), 0.82), AIR, share, share + 0.08)


# the thatch's rows, soaked: darker and colder than the ferry's, which sails by before it
THATCH = 39
SOAKED = (0.78, 0.86, 0.95)
SHUTTER = tones('3a3d3b', '5a594d', '767260')
# across the shutter: a board, the crack between, a board in its shade, its edge
LEAF = (1, 1, 0, 1, 0)
ROOM = tones('2c3338', '3b4346', '4c5250')


# the storm's slate over all of it: nothing of it is darker than this, nor as warm as the wood on the ferry's way
MIST, SEEN_THROUGH, KEEPS_COLOUR = np.array((28, 38, 43)), 0.87, 0.8


def misted(pixels):
    rgb = pixels[..., :3].astype(float)
    grey = rgb.mean(-1, keepdims=True)
    pixels[..., :3] = (grey + (rgb - grey) * KEEPS_COLOUR) * SEEN_THROUGH + MIST

    return pixels


def soaked(picture):
    pixels = pixels_of(picture)
    pixels[:THATCH, :, :3] = (pixels[:THATCH, :, :3] * SOAKED).astype(np.uint8)

    return pixels


def shuttered(pixels, box, only=8):
    """The dark window: a shutter of two boards half drawn over it, a peg through the one, and beside it the room's
    back wall with a post, a little of the other room's lamp on it; or no more than its first columns (`only`)."""
    left, top, right, foot = box
    right = min(right, left + only)
    for row in range(top, foot):
        for column in range(left, right):
            step = column - left
            leaf = SHUTTER[LEAF[min(step, 4)] + (row == top) * (step % 2 == 0)]
            wall = ROOM[0 if row == top else 2 if step == 6 else 1]
            pixels[row, column] = (*(leaf if step < 5 else wall), 255)


def house(lamps):
    plain = thing('hut', ACROSS)
    window, other = openings(plain, WINDOW_ROWS, (4, 6))
    pixels = misted(soaked(rainy(plain)))
    has_light = 'outlier-room' in lamps
    if not has_light:
        shuttered(pixels, other)

    boxes = [box for box, shines in ((window, 'outlier' in lamps), (other, has_light)) if shines]
    pixels = pixels_of(lit(picture_of(pixels), boxes, 8) if boxes else picture_of(pixels))
    if has_light:
        shuttered(pixels, other, 3)
    eave_lamp(pixels, 'outlier-eave' in lamps)

    return picture_of(pixels[:SHOWN])


def eave_lamp(pixels, is_lit, hook=HOOK):
    """A small lantern on a cord under an eave: dark, or with its flame in it."""
    x, y = hook
    pixels[y:y + 3, x + 1] = (*CORD, 255)
    pixels[y + 3:y + 9, x - 1:x + 4] = (*CANE[0], 255)
    if is_lit:
        pixels[y + 4:y + 8, x:x + 3] = (*FLAME[0], 255)
        pixels[y + 5:y + 7, x + 1] = (*FLAME[1], 255)


def trap(across=11, tall=15, tones=CANE):
    """A bell of split cane stood on its mouth, narrow at its neck, two hoops round it."""
    pixels = drawn(across, tall)
    for row in range(tall):
        half = 1.5 + (across / 2 - 1.5) * min(1, (row + 1) / (tall * 0.6)) ** 0.7
        for column in range(across):
            off = column - (across - 1) / 2
            if abs(off) <= half:
                hoop = row in (4, 10)
                slat = (column + row // 6) % 2 == 0
                pixels[row, column] = (*tones[(2 if off < 0 else 1) if hoop or slat else 0], 255)

    return picture_of(pixels)


STAGE = 72


def fishers_stage():
    """The plank walk on its posts, and their traps stood on it by the house's wall."""
    canvas = blank(STAGE, 30)
    walk = canvas.height - 15
    for picture, column in ((trap(), 8), (trap(9, 12), 18)):
        canvas.alpha_composite(picture, (column, walk - picture.height))

    planks = jetty(STAGE, 15, BOARDS, 4, 3)
    canvas.alpha_composite(planks, (0, canvas.height - planks.height))

    return canvas
