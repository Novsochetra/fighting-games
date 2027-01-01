"""The far trees of the Sugar-Palm Road: `road-haze.png` (the pale line) and `road-far.png` (the village wood).

Run with `~/flux3-env/bin/python`. The painting is one screen wide and a layer is wider, so part of each strip
is set before it, a whole screen away from where it comes again.
"""
import numpy as np
from PIL import Image

from sd_art import BACKDROPS, CACHE, MISSION, painting

SOURCE = MISSION / 'chatgpt/far/road-far.png'
ACROSS = 384
SCREEN = 216
COLOURS = 14
# where the wood is cut for its second part: in the gap where one looks through, so no tree is cut in two
GAP = 172
HAZE_GAP = 190


def cooler():
    """The palest line is lilac as painted; it turns to the sky's own blue-grey."""
    rgb = np.asarray(Image.open(SOURCE).convert('RGB')).astype(float)
    red, green, blue = np.moveaxis(rgb, -1, 0)
    lilac = ((blue > green + 14) & (blue > red + 20) & (green > 120))[..., None]
    out = CACHE / 'toned-road-trees.png'
    Image.fromarray(np.where(lilac, rgb * [0.9, 1.02, 0.94], rgb).clip(0, 255).astype(np.uint8)).save(out)

    return out


def strips(sheet):
    solid = np.asarray(sheet)[..., 3].any(1)
    edges = np.flatnonzero(np.diff(np.r_[False, solid, False]))

    return [sheet.crop((0, top, sheet.width, foot)) for top, foot in edges.reshape(-1, 2) if foot - top > 8]


def lengthened(strip, gap):
    part = strip.crop((gap, 0, strip.width, strip.height))
    out = Image.new('RGBA', (part.width + strip.width, strip.height))
    out.paste(part, (0, 0))
    out.paste(strip, (part.width, 0))

    return out


def standing(strip, foot):
    """A layer is as tall as the screen; the strip's foot stands on row `foot` of it, at the water's far edge."""
    layer = Image.new('RGBA', (strip.width, SCREEN))
    layer.paste(strip, (0, foot - strip.height))

    return layer


haze, wood = strips(painting(cooler(), width=ACROSS, colours=COLOURS))
for name, strip, foot in (('road-haze', lengthened(haze, HAZE_GAP), 168), ('road-far', lengthened(wood, GAP), 176)):
    layer = standing(strip, foot)
    layer.save(BACKDROPS / f'{name}.png')
    print(name, layer.size, len({c for _, c in layer.getcolors(1 << 18) if c[3]}), 'colours')
