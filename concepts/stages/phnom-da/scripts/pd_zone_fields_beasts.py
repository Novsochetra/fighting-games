"""The buffalo and her calf, belly-deep in the near water before the washed-out bank: the painting's
own drawing in wet hide, three warm grey-browns with the sky's light along her back, and what they
do there: she grazes, blows on the water, swings her tail, flicks an ear, lifts her head to look."""
import numpy as np
from PIL import Image

from pd_art import home
from pd_dress_water_life import nudged
from pd_zone_fields_tools import blank, picture
from pd_zone_fields_warm import skylit

INK = (40, 32, 27)
# the hide from its dark side to its light one, the horns no lighter than that
HIDE = np.array([(62, 51, 44), (92, 79, 66), (124, 108, 88)], float)
HORN = np.array([(126, 117, 99), (168, 160, 138)], float)
WET = ((188, 188, 170), (152, 146, 128))
STRAP = (112, 74, 44)
PEWTER, SILT = (200, 204, 190), (150, 138, 108)
# the rows of each that are out of the water
SHOWN = {'buffalo': 27, 'calf': 13}
# each one's tail in its picture, as (left, top, right, foot), and the room it swings in
TAIL, TAIL_UP, CALF_TAIL = (0, 7, 3, 21), (0, 10, 2, 24), (0, 5, 2, 10)
SWING = 10


def hide(frame, name):
    """The painting's slate and mint by how light they are; its bone horns and the strap apart."""
    pixels = np.asarray(frame.convert('RGBA'))[:SHOWN[name]].copy()
    pixels[pixels[..., 3] < 255] = 0
    rgb = pixels[..., :3].astype(int)
    light = rgb.sum(-1) / 3
    solid = pixels[..., 3] > 0
    strap = (rgb[..., 0] > rgb[..., 2] + 28) & (light < 150)
    tones = np.select([light < 14, light < 40, light < 76], [-1, 0, 1], 2)
    out = HIDE[np.maximum(tones, 0)]
    out[tones < 0] = INK
    horn = light > 165
    out[horn] = HORN[(light[horn] > 215).astype(int)]
    out[strap] = STRAP
    pixels[solid, :3] = out[solid].round().astype(np.uint8)

    return wet_back(pixels, light)


def wet_back(pixels, light):
    """The pale sky on a wet back: broken runs along the topmost row of the hide, softer under it, and
    a shade along the belly, just over the water."""
    height, width = pixels.shape[:2]
    for column in range(width):
        rows = np.flatnonzero((pixels[:, column, 3] > 0) & (light[:, column] > 14) & (light[:, column] < 165))
        if not len(rows) or rows[0] > 11 or column > width * 0.66:
            continue
        if column % 9 not in (4, 5):
            pixels[rows[0], column, :3] = WET[0] if column % 9 < 7 else WET[1]
        if column % 7 < 3:
            pixels[rows[0] + 1, column, :3] = WET[1]
    pixels[-4:, :, :3] = (pixels[-4:, :, :3] * np.array([0.92, 0.84, 0.76, 0.7])[:, None, None]).astype(np.uint8)

    return pixels


def swung_out(pixels, tail, reach):
    """Her painted tail against the flies: hung from its root, each row of it further out than the one over it, its
    tuft `reach` pixels from where it hangs at rest. `tail` is its box."""
    left, top, right, foot = tail
    out = np.pad(pixels, ((0, 0), (SWING, 0), (0, 0)))
    hung = pixels[top:foot, left:right]
    out[top:foot, SWING + left:SWING + right] = 0
    for down, row in enumerate(hung):
        start = SWING + left - round(reach * ((down + 1) / len(hung)) ** 1.3)
        solid = row[:, 3] > 0
        out[top + down, start:start + len(row)][solid] = row[solid]

    return out


def in_water(pixels, beat, muzzle=None):
    """The animal over its waterline, the picture's third last row: a pale line against its body, broken,
    the rings it sends out to both sides, and one from its breath where its muzzle lies on the water."""
    height, width = pixels.shape[:2]
    out = blank(width + 24, height + 3)
    out[:height, 12:12 + width] = pixels
    feet = np.flatnonzero(pixels[-1, :, 3]) + 12
    first, last = feet[0], feet[-1]
    for x in range(first - 3, last + 4):
        if (x + beat * 2) % 7 not in (0, 1):
            out[height - (x < first or x > last), x] = (*PEWTER, 235)
    for ring, row in ((4 + beat * 2, height + 1), (1 + beat * 2, height + 2)):
        for x in (*range(first - ring - 4, first - ring), *range(last + ring, last + ring + 5)):
            if 0 <= x < out.shape[1] and (x + beat) % 6:
                out[row, x] = (*(PEWTER if row == height + 1 else SILT), 215 - beat * 30)
    for x in range(first, last, 2):
        if (x + beat * 3) % 11 < 6:
            out[height + 1, x:x + 2] = (*SILT, 210)
    if muzzle:
        for reach in (2 + beat * 2, beat * 2 - 2):
            for x in (muzzle + 12 - reach, muzzle + 13 - reach, muzzle + 11 + reach, muzzle + 12 + reach):
                if reach > 0 and 0 <= x < out.shape[1]:
                    out[height - 1 + (reach < 5), x] = (*PEWTER, 245 - reach * 16)

    return picture(out)


def ear_up(pixels, box):
    """The ear in `box` a pixel higher, over what was there, so no hole is left where it lay."""
    moved = np.asarray(nudged(Image.fromarray(pixels), box, down=-1))

    return np.where(moved[..., 3:] > 0, moved, pixels)


def turned(frame, strength):
    """Faced to the left, where the day comes from: its light down every edge turned that way."""
    return skylit(frame.transpose(Image.Transpose.FLIP_LEFT_RIGHT), strength)


def beast_pieces():
    """0-4 she grazes and blows, her tail going out from her flank and back; 5 an ear goes; 6-8 she looks up with
    it, 9 with an ear back. The calf 0-1 stands, 2 dips its head, 3 its tail is out."""
    read = lambda name: hide(Image.open(home(f'dress/{name}.png')), name.split('-')[0])
    grazing, looking, calf = (read(name) for name in ('buffalo-0', 'buffalo-2', 'calf-0'))
    flicked, listening = ear_up(grazing, (38, 14, 44, 18)), ear_up(looking, (46, 7, 52, 11))

    frames = [in_water(swung_out(grazing, TAIL, reach), beat % 4, muzzle=45) for beat, reach in enumerate((0, 1, 3, 5, 3))]
    frames += [in_water(swung_out(flicked, TAIL, 0), 1, muzzle=45)]
    frames += [in_water(swung_out(looking, TAIL_UP, reach), beat) for beat, reach in enumerate((0, 3, 5))]
    frames += [in_water(swung_out(listening, TAIL_UP, 1), 3)]

    dipped = np.asarray(nudged(Image.fromarray(calf), (13, 0, 25, 9), down=1))
    calves = [in_water(swung_out(one, CALF_TAIL, reach)[:, SWING - 2:], beat) for one, reach, beat in ((calf, 0, 0), (calf, 0, 2), (dipped, 0, 1), (calf, 2, 3))]

    return {**{f'fields-buffalo-{i}': turned(frame, 0.55) for i, frame in enumerate(frames)},
            **{f'fields-calf-{i}': turned(frame, 0.45) for i, frame in enumerate(calves)}}
