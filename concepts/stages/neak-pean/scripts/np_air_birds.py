"""The mission's birds in one hand, all cut from paintings: the egrets on the wing on a plane
behind the road and far, landing and on their feet (np_air_birds_small.py), the ones that stand
about the road or on a raider's cover (`chatgpt/egret-fly.png`), and the swallows (`life-birds`).

    PYTHONDONTWRITEBYTECODE=1 ~/flux3-env/bin/python np_air_birds.py
"""
import numpy as np
from PIL import Image

import np_art
from np_air_birds_small import small
from np_art import graded, save
from np_dress_water_motion import nudged
from np_settle_together import settled_together
from np_small_cut import CHATGPT, lifted_at

EGRET = CHATGPT / 'egret-fly.png'
# the six poses of the one painted bird, in the painting's own pixels
STAND, CROUCH = (42, 246, 266, 560), (328, 338, 590, 560)
UP, LEVEL = (652, 152, 942, 526), (952, 272, 1364, 524)
DOWN, GLIDE = (1386, 284, 1702, 532), (1758, 284, 2168, 490)
BEAT = (UP, UP, LEVEL, LEVEL, DOWN, DOWN, GLIDE, UP)
# where the painter put the eye of each: that spot stays still while the wings beat
EYES = {UP: (878, 286), LEVEL: (1238, 288), DOWN: (1634, 298), GLIDE: (2076, 298)}
LIFTED = (DOWN,)
LIFE_BIRDS = np_art.RAW / 'neak-pean/np-life-birds_00001_.png'
SWALLOWS = ((678, 400, 800, 518), (378, 418, 500, 496), (528, 418, 650, 500), (832, 412, 952, 500))

# (canvas, painting px to a game px, the eye's column and row in flight, wash)
NEAR = (34, 12.0, (24, 14), ((1, 1, 1), 0))

# (painting px to a game px, canvas, where the bill begins in flight, (the haze, how deep the bird is in it))
MID = (12, 26, (20, 11), ((186, 194, 176), 0.12))
FAR = (14, 22, (17, 9), ((198, 192, 158), 0.42))

SLATE = (82, 108, 116)


def cooled(picture):
    """The painter's lavender shade turned to the lake's jade grey: nothing here is plum."""
    pixels = np.asarray(picture.convert('RGBA')).copy()
    red, green, blue = (pixels[..., i].astype(int) for i in range(3))
    plum = (pixels[..., 3] > 0) & (blue > green + 2) & (red > green - 6)
    pixels[..., 0][plum] = (red * 0.9).astype(np.uint8)[plum]
    pixels[..., 1][plum] = blue.astype(np.uint8)[plum]
    pixels[..., 2][plum] = (blue * 0.98).astype(np.uint8)[plum]

    return Image.fromarray(pixels)


def slated(picture):
    """A bird this small keeps no black: its bill, legs and rim in slate, or they read as specks."""
    pixels = np.asarray(picture).copy()
    dark = (pixels[..., 3] > 0) & (pixels[..., :3].max(-1) < 90)
    pixels[dark, :3] = SLATE

    return Image.fromarray(pixels)


def bird(box, look):
    _, per, _, (multiply, lift) = look

    return graded(slated(cooled(lifted_at(EGRET, box, per, colours=14))), multiply, lift=lift)


def eye_of(box, per):
    return tuple(round((EYES[box][axis] - box[axis]) / per - 0.5) for axis in (0, 1))


def flying(box, look):
    """Held by the eye; a wing that is longer than the canvas loses a pixel or two of its tip."""
    size, per, eye, _ = look
    piece = bird(box, look)
    across, down = eye_of(box, per)
    canvas = Image.new('RGBA', (size, size))
    canvas.paste(piece, (eye[0] - across, eye[1] - down - (box in LIFTED)))

    return canvas


def on_feet(piece, width, height):
    canvas = Image.new('RGBA', (width, height))
    canvas.paste(piece, ((width - piece.width) // 2, height - piece.height))

    return canvas


def stands(look):
    """Upright, the head dipped to look round, fishing low and crouched to leap."""
    upright, crouched = bird(STAND, look), bird(CROUCH, look)
    dipped = nudged(upright, (upright.width // 2, 0, upright.width, upright.height // 4), down=1)

    return [upright, dipped, crouched, crouched]


def about_the_road():
    """Three rests and the crouch, then the beat; the one on a cover, and its going up."""
    rests = [on_feet(one, 34, 34) for one in stands(NEAR)]
    beat = [flying(box, NEAR) for box in BEAT]
    upright, looking, _, crouched = stands(NEAR)

    return {
        **{f'dress/egret-bolting-{i}': picture for i, picture in enumerate([*rests, *beat])},
        **{f'dress/egret-tell-{i}': on_feet(one, 22, 29) for i, one in enumerate((upright, looking, crouched))},
        **{f'dress/egret-flight-{i}': picture for i, picture in enumerate(beat)},
    }


def swallows():
    """Wings spread, level, level and gathered, about one middle."""
    cut = [graded(cooled(lifted_at(LIFE_BIRDS, box, 13.6, colours=10)), (1.15, 1.3, 1.3), lift=14)
           for box in SWALLOWS]
    width, height = max(one.width for one in cut), max(one.height for one in cut)
    out = {}
    for i, one in enumerate(cut):
        canvas = Image.new('RGBA', (width, height))
        canvas.paste(one, ((width - one.width) // 2, (height - one.height) // 2))
        out[f'dress/swallows-{i}'] = canvas

    return out


def build():
    return {**settled_together(about_the_road(), 0.04), **settled_together(swallows(), 0.045),
            **small('air-egret-mid', *MID), **small('air-egret-far', *FAR)}


if __name__ == '__main__':
    pictures = build()
    for name, picture in pictures.items():
        save(picture, f'{name}.png')

    print(len(pictures), 'birds')
