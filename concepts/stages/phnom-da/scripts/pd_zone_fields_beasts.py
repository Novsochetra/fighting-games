"""The buffalo and her calf, belly-deep in the near water before the washed-out bank: the painting's
own drawing in wet hide, three warm grey-browns with the sky's light along her back, and what they
do there: she grazes, blows on the water, flicks an ear, lifts her head to look."""
import numpy as np
from PIL import Image

from pd_art import home
from pd_dress_water_life import nudged
from pd_zone_fields_tools import bezier, blank, picture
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


def tailed(pixels, reach):
    """Her tail against the flies: from the root of it over her rump, `reach` from -1 (hanging) to 3
    (flung out to her side), its tuft dark at the end. The painting's own hanging one goes."""
    out = np.pad(pixels, ((0, 0), (10, 0), (0, 0)))
    rump = np.flatnonzero(out[8, :, 3])[0]
    root = (rump + 1, 6)
    bend, end = {-1: ((-3, 7), (-2, 17)), 0: ((-5, 5), (-5, 16)), 1: ((-8, 3), (-9, 11)), 2: ((-8, -1), (-12, 4)), 3: ((-5, 2), (-10, 9))}[reach]
    path = bezier(root, (root[0] + bend[0], root[1] + bend[1]), (root[0] + end[0], root[1] + end[1]), 60)
    for i, (x, y) in enumerate(path):
        row, column = int(np.clip(round(y), 0, len(out) - 2)), int(np.clip(round(x), 0, out.shape[1] - 2))
        wide = 2 if i < 14 or i > 46 else 1
        out[row, column:column + wide] = (*(INK if i > 46 else HIDE[0 if i % 7 < 3 else 1].astype(int)), 255)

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
    """0-4 she grazes and blows, her tail going from her flank up over her back and down; 5 an ear goes;
    6-8 she looks up with it, 9 with an ear back. The calf 0-1 stands, 2 dips its head, 3 its tail is up."""
    read = lambda name: hide(Image.open(home(f'dress/{name}.png')), name.split('-')[0])
    grazing, looking, calf = (read(name) for name in ('buffalo-0', 'buffalo-2', 'calf-0'))
    flicked, listening = ear_up(grazing, (38, 14, 44, 18)), ear_up(looking, (46, 7, 52, 11))
    frames = [in_water(tailed(grazing, reach), beat % 4, muzzle=45) for beat, reach in enumerate((-1, 0, 1, 2, 3))]
    frames += [in_water(tailed(flicked, -1), 1, muzzle=45)]
    frames += [in_water(tailed(looking, reach), beat) for beat, reach in enumerate((-1, 1, 2))] + [in_water(tailed(listening, 0), 3)]
    dipped = np.asarray(nudged(Image.fromarray(calf), (13, 0, 25, 9), down=1))
    calves = [in_water(calf, 0), in_water(calf, 2), in_water(dipped, 1), in_water(tail_up(calf), 3)]

    return {**{f'fields-buffalo-{i}': turned(frame, 0.55) for i, frame in enumerate(frames)},
            **{f'fields-calf-{i}': turned(frame, 0.45) for i, frame in enumerate(calves)}}


def tail_up(calf):
    out = calf.copy()
    rump = np.flatnonzero(out[4, :, 3])[0]
    for step, (dx, dy) in enumerate(((0, 0), (-1, -1), (-1, -2), (-2, -3))):
        if 0 <= rump + dx < out.shape[1] and 4 + dy >= 0:
            out[4 + dy, max(0, rump + dx)] = (*(INK if step == 3 else HIDE[1].astype(int)), 255)

    return out
