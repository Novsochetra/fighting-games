"""What one sees out of the forest's last door: the evening over the treetops, a bank of cloud lit from below, far
trees and the temple's towers (bm_scene_field_temple.py). The sky of the Gallery Roofs, where he comes out."""
import numpy as np
from PIL import Image

from bm_glow import light, rounded, threshold
from bm_kit_matter import ramp
from bm_scene_field_arch import arch
from bm_scene_field_leaves import bank
from bm_scene_field_temple import FAR_STONE, temple
from bm_scene_field_tones import in_tones, picture

SKY = ramp('#dfb35c', '#e0c06a', '#e2d07c', '#ecdf92', '#f6e8a8', '#fdf5cb')
TREES = ramp('#1f4a42', '#2f5f4b', '#4c7649', '#7f9448', '#c0b455')
# rows of the zone: where the light is strongest, where the sky begins to burn, and from where on the wood has no gaps
SUN_ROW, LOW, THICK = 94, 108, 122
TOPS = [(1020, 118), (1082, 110), (1087, 113), (1093, 119), (1104, 121), (1113, 120), (1120, 117), (1127, 113), (1134, 115), (1210, 118)]


def evening(size, at, where):
    width, tall = size
    y, x = np.mgrid[0:tall, 0:width]
    row, column = y + at[1], x + at[0]
    near = 1 - np.hypot((column - 1113) / 44, (row - SUN_ROW) / 34)
    grain = (threshold(tall, width) - 0.5) * 0.4
    step = 2.3 + near * 3.2 - np.clip(row - LOW, 0, 9) * 0.22 + grain
    out = SKY[np.clip(np.floor(step), 0, len(SKY) - 1).astype(int)]
    for middle, at_row, half in ((1117, 90, 8), (1112, 104, 13)):
        cloud = np.abs(row - at_row - 1.4 * np.sin(column / 3.7)) < 1.9 - np.abs(column - middle) / half
        out[np.roll(cloud, 1, 0)], out[cloud] = SKY[2], SKY[5]

    stone = temple(row, column)
    out = np.where(np.isnan(stone)[..., None], out, FAR_STONE[np.nan_to_num(stone).astype(int)])
    wood = bank(width, tall, [(x_ - at[0], row_ - at[1]) for x_, row_ in TOPS], 5, radius=(2.6, 4.4), light=(0.08, 0.8))
    wood = np.where(np.isnan(wood) & (row > THICK), 0.4, wood)
    out = np.where(np.isnan(wood)[..., None], out, in_tones(np.nan_to_num(wood), TREES))

    return picture(out, where)


# the glow that comes out of the door, light on black: its size, its middle is the door's
GLOW = (112, 92)


def glow():
    width, tall = GLOW
    cover = rounded(width, tall, 1.25)

    return light(np.clip(cover, 0, 0.94), (255, 206, 112), 0.4)


# swifts over the far treetops, seen through the door and no further: (where each starts, its row, how fast)
DOOR, FLIGHT = (42, 34), 14
# its upper left corner in the zone
DOOR_AT = (1084, 77)
SWIFTS = ((9, 24, 3.1), (-12, 17, 3.5), (-20, 25, 3.6))
WINGS = (((-1, -1), (0, 0), (1, -1)), ((-1, 1), (0, 0), (1, 0)))


def swifts(beat):
    """Dark flecks in the door's air, and none where its corbels are."""
    width, tall = DOOR
    out = np.zeros((tall, width, 4), np.uint8)
    for i, (start, row, speed) in enumerate(SWIFTS):
        middle = start + speed * beat
        for dx, dy in WINGS[(beat + i) % 2]:
            x, y = round(middle) + dx, row + dy - beat // 4
            first, last = (edge - DOOR_AT[0] for edge in arch(y + DOOR_AT[1]))
            if max(0, first) <= x < min(last, width) and 0 <= y < tall:
                out[y, x] = (92, 88, 54, 255)

    return Image.fromarray(out)


EVENING = {'field-evening': glow, **{f'field-swifts-{beat}': lambda beat=beat: swifts(beat) for beat in range(FLIGHT)}}
