"""The low amber sun of the dry lake on a picture of ChatGPT's: shade goes to dusty teal, hot orange calms
to amber, and edges that face the sun, on the right, take a warm rim.
"""
import numpy as np
from PIL import Image

from pk_boats_lib import LINE, lightness

SKIN = [(0, (14, 14, 24)), (24, (22, 28, 38)), (44, (38, 52, 58)), (62, (62, 74, 74)), (84, (92, 92, 82)), (106, (124, 112, 92)),
        (130, (154, 132, 100)), (158, (192, 156, 108)), (190, (228, 184, 118)), (225, (252, 220, 154)), (255, (255, 238, 190))]
WOOD = [(0, (14, 14, 24)), (26, (30, 32, 40)), (48, (56, 52, 50)), (72, (88, 70, 54)), (98, (122, 90, 58)), (126, (156, 112, 66)),
        (156, (190, 138, 78)), (190, (226, 176, 102)), (225, (250, 216, 146)), (255, (255, 238, 190))]
CLOTH = [(0, (14, 14, 24)), (26, (44, 26, 38)), (48, (92, 38, 46)), (66, (132, 48, 50)), (84, (164, 62, 54)), (104, (190, 82, 60)),
         (130, (214, 118, 74)), (255, (250, 214, 150))]


def ramped(light, ramp):
    stops = [stop for stop, _ in ramp]

    return np.stack([np.interp(light, stops, [colour[i] for _, colour in ramp]) for i in range(3)], axis=-1)


def hues(image):
    rgb = image[..., :3].astype(float)
    high, low = rgb.max(-1), rgb.min(-1)
    span = np.where(high == low, 1, high - low)
    red, green, blue = np.moveaxis(rgb, -1, 0)
    hue = np.where(high == red, ((green - blue) / span) % 6, np.where(high == green, (blue - red) / span + 2, (red - green) / span + 4)) * 60

    return hue, np.where(high == 0, 0, (high - low) / np.where(high == 0, 1, high)), high


def calmed(image, coat=SKIN, cloth=None):
    """Each pixel keeps its light and takes the colour of what it is: skin, wood and brass, or red cloth."""
    hue, vivid, high = hues(image)
    light = lightness(image)
    red = np.zeros_like(high, bool) if cloth is None else cloth & (vivid > 0.5) & ((hue < 11) | (hue > 340)) & (high > 60)
    # his freckles, the ropes, wood and brass are the vivid oranges
    amber = np.clip((vivid - 0.52) / 0.16, 0, 1) * ((hue < 60) | (hue > 340)) * (high > 70)
    colour = ramped(light, coat) * (1 - amber[..., None]) + ramped(light, WOOD) * amber[..., None]
    colour = np.where(red[..., None], ramped(light, CLOTH), colour)
    own = image[..., :3].astype(float)
    mixed = colour * 0.8 + own * 0.2
    out = image.copy()
    out[..., :3] = np.clip(mixed, 0, 255).astype(np.uint8)
    out[(high < 34) & (image[..., 3] > 0)] = LINE

    return out


def far_side(image):
    """A far limb: two steps darker, in the teal of the shade."""
    out = image.copy()
    solid = image[..., 3] > 0
    light = lightness(image)[solid]
    out[solid, :3] = ramped(light * 0.56, SKIN) * 0.75 + np.stack([light * 0.24, light * 0.36, light * 0.4], -1) * 0.5

    return out


def rimmed(image, rows, gain=1.28, wide=2):
    """The skin next to the outline on the sun's side, lit; `rows` are the rows it falls on."""
    solid = (image[..., 3] > 0) & (lightness(image) > 34)
    out = image.copy()
    for y in range(*rows):
        columns = np.nonzero(solid[y])[0]
        if len(columns) < 6:
            continue
        for step, x in enumerate(columns[-wide:][::-1]):
            strength = gain - 0.12 * step
            lit = out[y, x, :3] * strength + np.array([16, 8, 0])
            out[y, x, :3] = np.clip(lit, 0, 255)

    return out


def shaded(image, share):
    """Darkened to teal by a share for each pixel, 0 to 1: a shadow that lies on him."""
    out = image.copy()
    solid = image[..., 3] > 0
    dark = image[..., :3] * np.array([0.42, 0.52, 0.58])
    mixed = image[..., :3] * (1 - share[..., None]) + dark * share[..., None]
    out[solid, :3] = mixed[solid].astype(np.uint8)

    return out


def folded(images, colours):
    """All of them on one palette of so many colours, by k-means, clear staying clear."""
    solid = np.concatenate([image[image[..., 3] > 0][:, :3] for image in images])
    side = int(np.ceil(np.sqrt(len(solid))))
    square = np.zeros((side * side, 3), np.uint8)
    square[:len(solid)] = solid
    square[len(solid):] = solid[0]
    sample = Image.fromarray(square.reshape(side, side, 3), 'RGB')
    palette = sample.quantize(colours, method=Image.Quantize.MEDIANCUT, kmeans=4)
    out = []
    for image in images:
        flat = Image.fromarray(image[..., :3], 'RGB').quantize(palette=palette, dither=Image.Dither.NONE).convert('RGB')
        clean = np.dstack([np.array(flat), np.where(image[..., 3] > 0, 255, 0).astype(np.uint8)])
        clean[image[..., 3] == 0] = 0
        out.append(clean)

    return out
