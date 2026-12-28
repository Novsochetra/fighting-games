"""The Hive Titan's one set of colours, for every pose, claw and piece of him: some thirty, as true pixel art has few. He was
painted in violet; his plates take the night blue of the sky over the sanctuary, and where the painting lights them, the
amber of its horizon, a step fuller, as the shade of the eclipse is laid over him; his pipes take its slate and sand. His
cyan and orange light stay. Then the lone pixels a painting leaves join the shape they lie in. Nothing is drawn."""
import numpy as np
from PIL import Image

from bc_pieces import labelled
from bc_true_pixels import around, evened, joined

INK = '#05080f'
# from the darkest to the lightest, each used from halfway to the one before it
NIGHT = [INK, '#0f1b2e', '#1b3150', '#2b4d75', '#466d92', '#86a9bd']
AMBER = [INK, '#4a2a1e', '#a8622c', '#e08a34', '#ffb552', '#ffe09a']
PIPES = [INK, '#181d26', '#333a45', '#5d5a58', '#93836c', '#d0b789', '#fff0cc']
CYAN = [INK, '#0b2f3a', '#0d5f6e', '#12a3b4', '#38dcf2', '#a8f6ff', '#ffffff']
FIRE = [INK, '#4a1a0c', '#9c3410', '#e8641a', '#ffa62e', '#ffe27a', '#ffffff']
# how light the painting is where each of a set begins
NIGHT_STEPS = [12, 34, 60, 88, 150]
AMBER_STEPS = [30, 76, 116, 140, 178]
PIPE_STEPS = [18, 44, 76, 112, 154, 208]
LIGHT_STEPS = [16, 48, 96, 150, 192, 232]

VIOLET, GLOW = (232, 345), (150, 215)
PLATE_FROM = 0.3
# how light the most of a plate is where it faces the horizon
FACES_LIGHT, NONE = 116, 999
# a face of fewer pixels than this is no face, and takes the colour round it
SMALLEST = 90
GREY = 0.12


def inks(tones):
    return np.array([[int(ink[i:i + 2], 16) for i in (1, 3, 5)] for ink in tones], np.uint8)


def hue_and_fullness(rgb):
    most, least = rgb.max(axis=-1), rgb.min(axis=-1)
    span = np.maximum(most - least, 1e-6)
    red, green, blue = (rgb[..., i] for i in range(3))
    hue = np.where(most == red, (green - blue) / span % 6,
                   np.where(most == green, (blue - red) / span + 2, (red - green) / span + 4)) * 60

    return hue, (most - least) / np.maximum(most, 1)


def without_specks(lit, plate):
    for side in (lit, plate & ~lit):
        labels, _ = labelled(side)
        sizes = np.bincount(labels.ravel())
        small = side & (sizes[labels] < SMALLEST)
        # cut off by a pipe or a crack it keeps its own; only one that lies in the other colour changes
        beside = around((plate & ~side).astype(float), 1) > 0
        for label in np.unique(labels[small]):
            speck = labels == label
            if beside[speck].mean() > 0.3:
                lit = lit ^ speck

    return lit


def facing_light(seen, plate, light_from):
    """which plates are amber: by the light of a whole face, so its cracks and scratches never change its colour"""
    face = evened(np.repeat(seen[..., None], 3, axis=-1), plate, 30)
    for _ in range(11):
        face = evened(face, plate, 30)
    lit = plate & (face[..., 0] > light_from)
    for reach in (3, 2, 2):
        lit = plate & (around(lit.astype(float), reach) * 2 > around(plate.astype(float), reach))

    return without_specks(lit, plate)


def in_scene(picture, light_from=FACES_LIGHT):
    values = np.asarray(picture.convert('RGBA'))
    solid = values[..., 3] > 0
    rgb = evened(values[..., :3].astype(float), solid)
    hue, full = hue_and_fullness(rgb)
    light = rgb @ np.array([0.3, 0.59, 0.11])
    # a full violet is dark for how bright it looks, so its plates go by their brightest part too
    seen = light * 0.55 + rgb.max(axis=-1) * 0.45

    metal = ((hue > VIOLET[0]) & (hue < VIOLET[1])) | (full < GREY)
    plate = solid & metal & (full >= PLATE_FROM)
    lit = facing_light(seen, plate, light_from)
    sets = [(NIGHT, NIGHT_STEPS, seen, plate & ~lit), (AMBER, AMBER_STEPS, seen, lit),
            (PIPES, PIPE_STEPS, light, metal & ~plate),
            (CYAN, LIGHT_STEPS, seen, ~metal & (hue > GLOW[0]) & (hue <= VIOLET[0])),
            (FIRE, LIGHT_STEPS, seen, ~metal & ((hue <= GLOW[0]) | (hue >= VIOLET[1])))]
    index, colours = np.full(solid.shape, -1), []
    for tones, steps, measure, where in sets:
        where = where & solid
        index[where] = len(colours) + np.digitize(measure, steps)[where]
        colours += list(inks(tones))
    colours = np.array(colours)
    # one number for each colour, as the ink is in all the sets
    _, first = np.unique(colours, axis=0, return_index=True)
    same = np.array([first[(colours[first] == colour).all(axis=1)][0] for colour in colours])
    index = np.where(index >= 0, same[index], -1)
    # white is his light, not his metal
    index[solid & (light > 226)] = same[len(NIGHT) + len(AMBER) + len(PIPES) + len(CYAN) - 1]

    out = np.zeros_like(values)
    out[solid, :3] = colours[joined(index, colours)][solid]
    out[solid, 3] = 255

    return Image.fromarray(out)
