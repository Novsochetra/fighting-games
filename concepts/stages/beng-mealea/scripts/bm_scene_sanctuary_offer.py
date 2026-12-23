"""What somebody still tends in the court: the altar with fresh marigolds, which the moon finds when the lamps are
out, and the gate's own lamp, bronze gone green, with a garland round its neck, waiting to be lit."""
import numpy as np
from PIL import Image

from bm_art import BACKDROPS, home_of, outlined, trimmed
from bm_inks import BRONZE, MARIGOLD, MOSS, OUTLINE, STONE, in_light
from bm_kit_matter import ramp
from bm_light import shifted
from bm_pieces import WEIGHTS
from bm_scene_sanctuary_masonry import laid
from bm_scene_sanctuary_pillars import farther

LINE = np.array(OUTLINE['heap'], float)
# stone with the moon full on it, and what is in the altar's own shade
MOONLIT = ramp('#123e48', '#1f5b62', '#3c8483', '#74b2a4', '#b0d9be', '#dcf1d6', '#f6fbe8')
LIGHTS = ((44, 0), (70, 1), (105, 2.1), (140, 3.1), (175, 4.2), (205, 5.2), (232, 6))
VERDIGRIS = ramp('#13363a', '#1f534f', '#3b7a66', '#7a9a5c', '#c0b866', '#f0e6a8')


def lying(name):
    pixels = np.asarray(Image.open(home_of(BACKDROPS / f'dress/{name}.png')).convert('RGBA')).copy()
    # a prop's own shadow is a veil; here each lies on stones that are drawn
    pixels[pixels[..., 3] < 255] = 0

    return trimmed(Image.fromarray(pixels))


# what a court lamp stands on, one course on another, under the bowl and the stem as they were cut
DISCS = ((3, 31, 17, 34, 0), (1, 33, 19, 38, 0))


def court_lamp():
    """Its disc is a tone under the walk line it lies on, or one would step on the disc."""
    pixels = np.asarray(Image.open(BACKDROPS / 'dress/heap-lamp-court-dark.png').convert('RGBA')).copy()
    pixels[DISCS[0][1]:] = 0
    out = Image.fromarray(pixels)
    out.alpha_composite(outlined(laid(out.size, (0, 0), DISCS, 33, base=2.4, moss=0), LINE))
    pixels = np.asarray(out).copy()
    pale = (pixels[..., :3] @ WEIGHTS > 128) & (np.arange(out.height)[:, None] >= DISCS[0][1])
    pixels[pale, :3] = STONE['heap'][4]

    return farther(Image.fromarray(pixels))


def altar():
    pixels = np.asarray(lying('heap-pedestal')).copy()
    rgb = pixels[..., :3].astype(float)
    light = rgb @ WEIGHTS

    # the moon stands to the right of it and high, so its right end goes into the shade first
    across = np.arange(pixels.shape[1])[None] / pixels.shape[1]
    # its front is a tone under its top and its foot another, or it would be brighter than the flowers and the floor
    rows = np.arange(len(pixels))[:, None]
    low = np.select([rows >= len(pixels) - 8, rows >= 7], [1.7, 1.2], 0.3)
    tones = np.interp(light, *zip(*LIGHTS)) + 0.3 - np.where(across > 0.82, 1, 0) - low
    # what is cut into its middle is only just seen, right under the gold
    tones = np.where((rows >= 7) & (rows < len(pixels) - 8), 2.2 + (tones - 2.2) * 0.62, tones)

    solid = pixels[..., 3] > 0
    grown = solid & (rgb[..., 1] > rgb[..., 2] + 14)
    pixels[solid, :3] = MOONLIT[np.clip(tones.round().astype(int), 0, 6)][solid]
    pixels[grown, :3] = MOSS['heap'][np.interp(light, (80, 130, 200), (2, 4, 5)).round().astype(int)][grown]
    pixels[solid & (light < 50), :3] = LINE

    return Image.fromarray(pixels)


# a garland let fall round its neck, and a few flowers of it on the foot: (column, row, tone)
GARLAND = ((5, 11, 3), (6, 12, 4), (7, 13, 3), (8, 13, 4), (9, 14, 3), (10, 13, 4), (11, 13, 3), (12, 12, 4), (13, 11, 3), (14, 12, 3), (14, 14, 4), (14, 16, 3), (13, 18, 3))


def gate_lamp():
    """The court's own stand, cast instead of cut."""
    pixels = np.asarray(lying('heap-lamp-court-dark')).copy()
    solid = pixels[..., 3] > 0
    light = pixels[..., :3] @ WEIGHTS
    stone = np.arange(len(pixels))[:, None] >= len(pixels) - 8
    tones = np.interp(light, (30, 60, 95, 125, 165, 215), (0, 1, 2, 2.9, 3.9, 5))
    bronze = solid & ~stone & (light > 45)
    pixels[bronze, :3] = VERDIGRIS[tones.round().astype(int)][bronze]
    rim = bronze & ~shifted(bronze, 1, 0)
    pixels[rim, :3] = in_light(BRONZE, 'heap')[5]

    out = Image.fromarray(pixels)
    gold = in_light(MARIGOLD, 'heap')
    draw = np.asarray(out).copy()
    for x, y, tone in GARLAND:
        for across, down, step in ((0, 0, 0), (1, 0, -1), (0, 1, -2)):
            if y + down < draw.shape[0] and x + across < draw.shape[1]:
                draw[y + down, x + across] = (*gold[tone + step].astype(int), 255)

    return Image.fromarray(draw)


OFFERED = {'dress/heap-lamp-court-dark': court_lamp, 'dress/heap-altar': altar, 'dress/heap-lamp-gate': gate_lamp}
