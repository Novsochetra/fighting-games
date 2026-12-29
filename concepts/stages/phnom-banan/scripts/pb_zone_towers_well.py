"""The hoist's well under the landing: its back wall with the evening falling in from over the rim, the
landing's front that the hoist rises behind, the paving's face going on down the shaft, and the light
crane over it. Off the way up `pb_rides.py` made and the face `pb_zone_towers_paving.py` made.
"""
import numpy as np
from PIL import Image

from pb_art import BACKDROPS, save
from pb_fit import folded
from pb_rides_draw import lashing, rope, round_timber, set_on, stamp
from pb_rides_ends import wheel
from pb_zone_towers_paving import OUT, TOPS, paving

# the wall's column on the screen's first one as the ride ends, and how much of it is shown at rest
WALL_LEFT, SHOWN = 268, 64
# the lip is centred on the deck, whose middle stands 64 in from the zone's wall
LIP_LEFT, LIP_WIDE = -36, 200
WEIGHT_X = 130


def well_back():
    """The well's own rows out of the way up, lit from the open mouth and dimmer as it goes down."""
    wall = Image.open(BACKDROPS / 'ride/pb-hoist-wall.png').convert('RGBA')
    left = WALL_LEFT + LIP_LEFT
    values = np.asarray(wall.crop((left, 0, left + LIP_WIDE, SHOWN))).astype(float)
    ys, xs = np.mgrid[0:SHOWN, 0:LIP_WIDE]
    beam = np.clip(1 - np.abs(xs - 104 + (ys - 14) * 0.45) / 40, 0, 1) * np.clip(1 - (ys - 12) / 58, 0, 1)
    beam = np.round(beam * 4) / 4
    shade = np.where((ys < 18) | (np.abs(xs - 90) > 40), 0.42, 0.6)[..., None]
    teal = np.array([0x14, 0x2a, 0x36])
    values[..., :3] = values[..., :3] * shade + teal * (1 - shade)
    values[..., :3] += values[..., :3] * beam[..., None] * (1.7, 1.15, 0.5) + beam[..., None] * (26, 14, 0)
    values[..., 3] = 255
    # nothing of it stands over the step beside the landing
    values[:, 126 - LIP_LEFT:] = values[:8, 120 - LIP_LEFT:] = 0

    return folded(Image.fromarray(values.clip(0, 255).astype(np.uint8), 'RGBA'), 32)


def lip(face):
    left = OUT + LIP_LEFT
    piece = face.crop((left, 0, left + LIP_WIDE, SHOWN))
    values = np.asarray(piece).copy()
    # only what stands before the hoist: past the landing's last stone the zone's own picture lies there
    values[:, 128 - LIP_LEFT:] = 0

    return Image.fromarray(values, 'RGBA')


def going_on(face):
    """The face from the screen's foot down, its last courses broken away over the well's old bricks."""
    piece = np.asarray(face.crop((0, SHOWN, face.width, face.height))).copy()
    tall, wide = piece.shape[:2]
    random = np.random.default_rng(26)
    x = 0
    while x < wide:
        across = int(random.integers(12, 26))
        gone = int(random.choice([0, 12, 18, 30, 30, 42]))
        piece[tall - gone if gone else tall:, x:x + across] = 0
        x += across

    # the counterweight's rope runs over a wheel let into the wall, under what is seen from the paving
    stamp(piece, round_timber(20, 5, 7, 3.4, upright=False), WEIGHT_X + OUT - 10, 14)
    set_on(piece, wheel(15), WEIGHT_X + OUT - 7, 18)

    return Image.fromarray(piece, 'RGBA')


def crane():
    """A thin post at the screen's edge and one beam out over the well, a wheel for each rope, and what
    is left of the ropes; the towers stand clear under it."""
    out = np.zeros((108, 128, 4), np.uint8)
    set_on(out, round_timber(104, 5, 4, 3.6), 1, 4)
    set_on(out, round_timber(124, 5, 9, 4.2, upright=False), 0, 4)
    for x in (30, 105):
        stamp(out, rope(24, 3), x - 1, 14)
        set_on(out, wheel(11), x - 5, 8)
        stamp(out, lashing(3, 2), x - 2, 2)
    stamp(out, lashing(5, 4), 0, 3)

    return Image.fromarray(out, 'RGBA')


def notched():
    """The way up's wall ends under each stone of the paving, so none of it stands in the sunken court
    as the summit comes down into its place."""
    wall = Image.open(BACKDROPS / 'ride/pb-hoist-wall.png').convert('RGBA')
    for left, right, row in TOPS:
        if row:
            wall.paste((0, 0, 0, 0), (WALL_LEFT + left, 0, WALL_LEFT + right, row))

    return wall


def build():
    face = paving()
    save(face.crop((OUT, 0, OUT + 392, SHOWN)), 'dress/tw-paving.png')
    save(lip(face), 'ride/pb-well-lip.png')
    save(going_on(face), 'ride/pb-well-face.png')
    save(well_back(), 'ride/pb-well-back.png')
    save(notched(), 'ride/pb-hoist-wall.png')
    save(folded(crane(), 16), 'ride/pb-well-crane.png')
