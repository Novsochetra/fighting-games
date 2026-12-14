"""Cutting tools for the Koh Rong paintings: Bokor's (`bk_cut.py`, on Preah Vihear's and Phnom
Kulen's) pointed at ~/ComfyUI-Shared/output/koh-rong, with each zone's air (plan.md, "Mood and
light"). The light is from the upper RIGHT on this stage: the sun going down, then the moon.
"""
import sys
from pathlib import Path

import numpy as np
from PIL import Image

HERE = Path(__file__).resolve().parent
STAGES = HERE.parents[1]
for folder in ('bokor', 'preah-vihear', 'phnom-kulen'):
    sys.path.insert(0, str(STAGES / folder / 'scripts'))

import bk_cut  # noqa: E402
import pv_cut  # noqa: E402
from bk_cut import glow, leaned, no_pink  # noqa: E402,F401
from pv_cut import (  # noqa: E402,F401
    array, colour_count, despeckled, fold, keyed, matched, painting, picture, pieces, resized, sheet_pieces,
    sliced_edges, trimmed, unkeyed,
)
from kulen_cut import strip, hazed  # noqa: E402,F401

PAINTINGS = Path.home() / 'ComfyUI-Shared/output/koh-rong'
pv_cut.PAINTINGS = PAINTINGS
bk_cut.PAINTINGS = PAINTINGS
WIDE = 504 / 1568
GAME = HERE.parents[3] / 'apps/web/games/steel-and-dust'
OUT = GAME / 'assets/backdrops/koh-rong'
ART = HERE.parent / 'art'

# each zone's air: the haze its far layers sink into and the tint its keyed sheets lean toward
AIR = {
    'beach': (244, 184, 120),
    'village': (95, 159, 176),
    'pier': (95, 159, 176),
    'hill': (86, 150, 160),
    'cove': (95, 159, 176),
}
# the warm and cool rims: sun on the beach, moon after
RIM = {
    'beach': (255, 196, 120),
    'village': (176, 214, 226),
    'pier': (200, 222, 236),
    'hill': (196, 222, 230),
    'cove': (200, 222, 236),
}


def lit_right(piece, colour, share=0.5):
    # a 1 px rim on every edge open to the upper right, where the sun or the moon catches it
    values = array(piece.convert('RGBA'))
    solid = values[..., 3] > 0
    right_open = solid & ~np.pad(solid, ((0, 0), (0, 1)))[:, 1:]
    top_open = solid & ~np.pad(solid, ((1, 0), (0, 0)))[:-1, :]
    edge = right_open | top_open
    values[edge, :3] += (np.array(colour) - values[edge, :3]) * share

    return picture(values)


def save(image, path, notes=None):
    path.parent.mkdir(parents=True, exist_ok=True)
    image.save(path, optimize=True)
    line = f'{path.relative_to(GAME)} {image.size} {colour_count(image)} colours'
    print(line)
    if notes is not None:
        notes.append(line)


def scaled(image, scale):
    size = (max(1, round(image.width * scale)), max(1, round(image.height * scale)))

    return image.resize(size, Image.Resampling.LANCZOS)
