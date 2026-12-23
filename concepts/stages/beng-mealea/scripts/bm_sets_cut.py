"""The second paintings (chatgpt/*.png) taken apart at their own pixels and turned into drawings: how
light each pixel is, apart from the ink it is in, so one cut is painted in the light of any zone.

    logs = matter(cut('raft', (9, 40, 313, 63)), 'new_timber bamboo rope')
    save(in_zone(outlined(columns(logs, [(0, 40), (250, 304)])), 'moat'), ...)

A pixel of outline is LINE, darker than any ink: `in_zone` paints it in the zone's own outline.
"""
from pathlib import Path

import numpy as np
from PIL import Image

from bm_art import snapped
from bm_inks import OUTLINE, SHARED, STONE
from bm_props_matter import Drawing, blank, edge_of, lay, painted

CHATGPT = Path(__file__).resolve().parents[1] / 'chatgpt'
LINE = -1.0
WEIGHTS = np.array([0.3, 0.59, 0.11])
# the paintings' own colours where they stray from ours: blue-grey stone, lime bamboo, orange timber
OWN = dict(
    stone=['#4b6d74', '#6f8e94', '#8aa4a0', '#5d7f88', '#b9c4a8', '#456a78'],
    bamboo=['#5a6a28', '#7f8f2c', '#a6b834', '#c6cf45', '#8b8a35', '#b6b05e', '#d8d488'],
    new_timber=['#8f5426', '#b26a28', '#cf8a32', '#e39a3a', '#f4b858', '#a35f2e'],
    rope=['#a07a4a', '#c89f64', '#e2bf86', '#f3dba6'],
    iron=['#3f5f6c', '#58788a', '#7d99a4', '#a9bcc0'],
    lotus=['#f6e6bd', '#fdf3d6', '#ead7a9'],
    clay=['#b3352c', '#e0483a', '#7a2a26'],
    moss=['#4a6a2c', '#6f8c2e', '#8fa83a'],
    bronze=['#6d5a2c', '#97762f', '#c39a3e', '#e6c262'],
)
DARK = 46


def cut(sheet, box):
    return snapped(CHATGPT / f'{sheet}.png').crop(box)


def lightness_steps(ink):
    ramp = STONE['moat'] if ink == 'stone' else SHARED.get(ink, SHARED['old_timber'])

    return ramp @ WEIGHTS


def nearest_ink(colours, names):
    refs = [(name, [int(code[i:i + 2], 16) for i in (1, 3, 5)]) for name in names for code in OWN[name]]
    table = np.array([colour for _, colour in refs], float)
    # hue matters more than light here: the ramp keeps the light
    apart = colours[:, None] - table[None]
    grey = (apart @ WEIGHTS)[..., None]
    away = ((apart - grey) ** 2).sum(-1) + 0.35 * grey[..., 0] ** 2

    return np.array([refs[i][0] for i in away.argmin(1)])


def matter(picture, names, lift=0.0):
    """The picture as a drawing in the inks named, its near-black lines as LINE."""
    pixels = np.asarray(picture.convert('RGBA'))
    solid = pixels[..., 3] > 0
    colours = pixels[solid][:, :3].astype(float)
    inks = nearest_ink(colours, names.split())
    light = colours @ WEIGHTS

    steps = np.empty(len(colours))
    for name in np.unique(inks):
        ramp = lightness_steps(name)
        mine = inks == name
        steps[mine] = np.interp(light[mine], ramp, np.linspace(0, 1, len(ramp)))

    out = blank(picture.width, picture.height)
    out.ink[solid] = inks
    out.light[solid] = np.where(light < DARK, LINE, np.clip(steps + lift, 0.08, 1))

    return out


def columns(drawing, spans):
    """Only these columns, side by side: how a long thing is made shorter and keeps its pixels."""
    keep = np.concatenate([np.arange(first, last) for first, last in spans])

    return Drawing(drawing.light[:, keep].copy(), drawing.ink[:, keep].copy())


def rows(drawing, spans):
    keep = np.concatenate([np.arange(first, last) for first, last in spans])

    return Drawing(drawing.light[keep].copy(), drawing.ink[keep].copy())


def lined(drawing, but=()):
    """Whatever touches the air as outline. `but` names inks that need none, a thin rope's."""
    ring = edge_of(drawing) & ~np.isin(drawing.ink, but)
    drawing.light[ring] = LINE

    return drawing


def ringed_round(drawing):
    """An outline one pixel outside the thing, for what is too small to give up its own edge."""
    out = lay(blank(drawing.width + 2, drawing.height + 2), drawing, 1, 1)
    solid = ~np.isnan(out.light)
    near = np.zeros_like(solid)
    near[1:] |= solid[:-1]
    near[:-1] |= solid[1:]
    near[:, 1:] |= solid[:, :-1]
    near[:, :-1] |= solid[:, 1:]
    ring = near & ~solid
    out.light[ring], out.ink[ring] = LINE, 'stone'

    return out


def in_zone(drawing, zone):
    drawing.ink[(drawing.light < 0) & (drawing.ink == '')] = 'stone'
    pixels = np.asarray(painted(drawing, zone)).copy()
    pixels[(drawing.light < 0) & (pixels[..., 3] > 0), :3] = OUTLINE[zone]

    return Image.fromarray(pixels)
