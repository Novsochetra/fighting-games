"""The gallery's painted wall taken apart: its bays with the painting's own slope of light evened out, so
every stone is a step of one ramp and the zone's light is laid on afterwards, by the zone.

    bay = window_bay('pass-back', 'window')
    painted(bay, INKS)
"""
import numpy as np
from PIL import Image

from bm_art import snapped
from bm_inks import ROOT, in_light
from bm_kit_pass_inks import DAMP, MOSS, SLATE, WARM
from bm_pieces import labelled
from bm_props_matter import Drawing, cropped

WEIGHTS = np.array([0.3, 0.59, 0.11])
INKS = dict(slate=SLATE, damp=DAMP, warm=WARM, moss=MOSS, root=in_light(ROOT, 'pass'))
HOLE = 0.17
WIDTHS = {'pass-back': 528, 'pass-back-b': 707}

# where each part of the painted walls lies, in their own pixels: (left, right) of a bay with its
# pilasters left out, and the pilasters
PANELS = {
    'pass-back': dict(window=(26, 80), door=(109, 167), rooted=(195, 251), niche=(279, 336), plain=(362, 420), rubble=(447, 504)),
    'pass-back-b': dict(window=(12, 104), door=(138, 224), airy=(256, 343), niche=(377, 461), dark=(493, 576), rubble=(607, 692)),
}
PILASTERS = {
    'pass-back': [(81, 109), (167, 195), (251, 279), (336, 362), (420, 447)],
    'pass-back-b': [(104, 138), (224, 256), (343, 377), (461, 493), (576, 607)],
}
# the openings in them, (left, top, right, foot): what is near black in there is air
OPENINGS = {
    'pass-back': [(33, 83, 74, 139), (118, 77, 161, 156), (203, 83, 245, 139), (287, 84, 328, 146), (371, 83, 413, 139), (455, 84, 496, 154)],
    'pass-back-b': [(31, 118, 92, 190), (149, 105, 214, 212), (270, 118, 330, 190), (388, 117, 447, 190), (506, 118, 561, 190), (620, 104, 678, 209)],
}


def smooth(values, reach):
    for axis, size in enumerate(reach):
        pad = [(0, 0), (0, 0)]
        pad[axis] = (size, size)
        total = np.cumsum(np.pad(values, pad, mode='edge'), axis=axis)
        ahead, behind = [slice(None)] * 2, [slice(None)] * 2
        ahead[axis], behind[axis] = slice(2 * size, None), slice(0, -2 * size)
        values = (total[tuple(ahead)] - total[tuple(behind)]) / (2 * size)

    return values


def evened(light, solid, reach):
    """How light each pixel is beside the stones round it, about 1 for a plain face."""
    weight = solid.astype(float)

    return light / np.maximum(smooth(light * weight, reach) / np.maximum(smooth(weight, reach), 1e-3), 0.05)


def inks_of(rgb):
    red, green, blue = np.moveaxis(rgb, -1, 0)
    out = np.full(red.shape, 'slate', dtype='U12')
    out[(green > red + 5) & (green > blue + 4)] = 'damp'
    out[(green > red + 16) & (green > blue + 34)] = 'moss'
    out[(red > blue + 26) & (red > green + 2)] = 'root'

    return out


def wall(name, base=0.45, bite=0.95):
    """A whole painted wall as a drawing, its openings clear."""
    rgb = np.asarray(snapped(name, width=WIDTHS[name], keyed=False).convert('RGB')).astype(float)
    light = rgb @ WEIGHTS / 255
    even = evened(light, light > HOLE, (26, 34))
    out = Drawing(np.clip(base * even ** bite, 0.0, 1), inks_of(rgb))
    for left, top, right, foot in OPENINGS[name]:
        part = np.s_[top:foot, left:right]
        dark = light[part] < HOLE
        hole = dark & great(dark)
        out.light[part][dark] = 0.2
        out.light[part][hole], out.ink[part][hole] = np.nan, ''

    return out


def great(mask, least=14):
    """The parts of a mask that are more than a chink."""
    labels, count = labelled(mask)
    sizes = np.bincount(labels.ravel(), minlength=count + 1)

    return (sizes >= least)[labels] & mask


def panel(drawing, name, part):
    left, right = PANELS[name][part]

    return cropped(drawing, (left, 0, right, drawing.height))


def pilaster(drawing, name, place):
    left, right = PILASTERS[name][place]

    return cropped(drawing, (left, 0, right, drawing.height))


def painted(drawing, inks=INKS):
    out = np.zeros((drawing.height, drawing.width, 4), np.uint8)
    solid = ~np.isnan(drawing.light)
    for ink in np.unique(drawing.ink[solid]):
        mine, ramp = (drawing.ink == ink) & solid, inks[str(ink)]
        steps = np.clip((drawing.light[mine] * (len(ramp) - 1)).round().astype(int), 0, len(ramp) - 1)
        out[mine, :3], out[mine, 3] = ramp[steps], 255

    return Image.fromarray(out)
