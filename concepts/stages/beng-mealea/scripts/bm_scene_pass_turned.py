"""The kit's odd warm stones taken over to its damp ones, as the zone's light lies on them (bm_scene_pass_light.py)
and as the hoist's shaft lays them (bm_scene_hoist_foot.py)."""
import numpy as np
from PIL import Image

from bm_art import BACKDROPS
from bm_inks import ODD_STONE
from bm_kit_pass_inks import SAND, SHADE, WARM
from bm_scene_pass_parts import TALL
from bm_scene_pass_road import ROAD, SLID, SLID_AT, UNDERCUT, columns, floor_rows, underside

# the kit's odd warm stones would be the one dead grey in a blue wall: here they are its damp ones, step for step
TURNED = np.vstack([SAND, WARM]), np.vstack([ODD_STONE['pass'], ODD_STONE['pass']])
# the game lays the kit on the world's own columns and rows
WORLD, DEEP = 5628, 0.3
# what lies before the kit in the cellar (bm_scene_pass_mound.py): from, past the last, and past its last row
MOUND = 446, 522, 206


def turned_stones():
    """By how much each pixel's tone goes over to another ink: `hard-light` under a half is a product. The kit
    lies in its own shade by then (DEEP), so a stone goes over by less than its own two inks are apart."""
    fill = np.asarray(Image.open(BACKDROPS / 'fill-bm-pass.png').convert('RGB')).astype(float)
    rows, across = np.arange(TALL) % fill.shape[0], (WORLD + columns()) % fill.shape[1]
    stone = fill[np.ix_(rows, across)]
    out = np.ones(stone.shape)
    for before, after in zip(*TURNED):
        shaded = [colour * (1 - DEEP) + np.array(SHADE) * DEEP for colour in (after, before)]
        out[(stone == before).all(-1)] = np.clip(shaded[0] / shaded[1], 0.72, 1.12)

    out[~kit_stone()] = 1

    return out


def kit_stone():
    """Where the kit's own wall is seen: not over a cellar, under an arch or behind the roof that slid or the mound."""
    x, y = columns()[None], np.arange(TALL)[:, None]
    slid = (x >= SLID_AT[0]) & (x < SLID_AT[0] + SLID[0]) & (y >= SLID_AT[1])
    arch = np.logical_or.reduce([(x >= first) & (x < last) for first, last in UNDERCUT]) & (y >= ROAD - 8)

    mound = (x >= MOUND[0]) & (x < MOUND[1]) & (y < MOUND[2])

    return ((y >= floor_rows()[None] + 3) & ~arch & ~mound & (x > 100)) | ((y < underside()[None]) & ~slid)
