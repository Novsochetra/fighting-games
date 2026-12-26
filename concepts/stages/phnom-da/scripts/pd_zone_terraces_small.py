"""Small moving things of the Brick Terraces, gathered from the cutters of each kind, and the flame in the
hoist's lantern."""
import numpy as np
from PIL import Image

from pd_kit_matter import ramp
from pd_painted_birds import terrace_mynas
from pd_zone_terraces_behind import behinds
from pd_zone_terraces_bowl import hung_bowls
from pd_zone_terraces_duck import ducks
from pd_zone_terraces_falls import falls
from pd_zone_terraces_gilt import gilded_water
from pd_zone_terraces_green import growths
from pd_zone_terraces_hearth import fired
from pd_zone_terraces_lamplight import lit_vault
from pd_zone_terraces_pool import pooled
from pd_zone_terraces_reeds import reeds
from pd_zone_terraces_roots import rooted
from pd_zone_terraces_stir import stirred
from pd_zone_terraces_water import waters

FRAMES = 4
FLAME = ramp('#b8521e', '#ee9a3a', '#ffd27a', '#fff4d0')


def glass(frame):
    """The flame in the hoist's lantern, seen through its round glass: 7 across."""
    shape = ('..#..', '.###.', '.###.', '#####', '.###.')
    sway = (0, 1, 0, -1)[frame]
    pixels = np.zeros((7, 7, 4), np.uint8)
    pixels[1:6, 1:6, :3], pixels[1:6, 1:6, 3] = FLAME[0], 120
    for row, line in enumerate(shape):
        for x, mark in enumerate(line):
            if mark == '#':
                column = min(max(x + 1 + (sway if row < 2 else 0), 0), 6)
                tone = 3 if row >= 3 and 1 <= x <= 3 else 2 if row >= 1 else 1
                pixels[row + 1, column, :3], pixels[row + 1, column, 3] = FLAME[tone], 255

    return Image.fromarray(pixels)


def smalls():
    out = waters() | stirred() | growths() | ducks() | terrace_mynas()
    out |= falls() | rooted() | pooled() | fired() | reeds() | gilded_water() | lit_vault() | behinds() | hung_bowls()
    for frame in range(FRAMES):
        out[f'hoist-glass-{frame}'] = glass(frame)

    return out
