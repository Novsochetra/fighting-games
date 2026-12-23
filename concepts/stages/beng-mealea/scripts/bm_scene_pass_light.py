"""The zone's light, laid over its wall, its stones and its dressing at once with the canvas's `hard-light`:
a grey of a half leaves a stone as it is, darker sinks it into slate-blue, lighter lifts it, and amber
turns blue stone to warm stone and not to grey.

    ~/ComfyUI-Installs/ComfyUI/ComfyUI/.venv/bin/python3 bm_scene_pass_light.py

`fx/pass-shade`: the gloom of the whole zone and the day that falls into it, as wide as the wall.
What a lamp turns warm is worked out from what this leaves (bm_scene_pass_lamps.py).
"""
import numpy as np
from PIL import Image

from bm_art import BACKDROPS, save
from bm_kit_matter import noise, ramp
from bm_scene_pass_far import THRESHOLD
from bm_scene_pass_parts import LEFT, TALL, WIDE, overscanned
from bm_scene_pass_road import ROAD, SLAB_DEEP, SLAB_TOP, SLID, SLID_AT, UNDERCUT, columns, floor_rows, slab_over, underside
from bm_scene_pass_turned import turned_stones

# from the deepest gloom to the heart of a shaft
TONES = ramp('#232f49', '#33435d', '#45566f', '#586a80', '#6b7a89', '#7c8890', '#8f9da2', '#a3b4b7', '#b7cacb', '#c8dbd8')
LEVEL = 5
# over the roof that slid there is one tone, as all its light is in its own picture (bm_scene_pass_vault.py)
UNDER_SLID = 3
# the day through the vault: where it comes in on row 0 and lands on its floor, its half width there, how strong,
# and on which row it is whole: under the hoist's shaft none of it may start on the hall's first row
SHAFTS = ((-20, 50, 34, 0.5), (256, 300, 20, 0.55), (408, 502, 20, 0.95), (1010, 1070, 50, 0.3, 40), (984, 994, 13, 0.34, 40))
# the one that comes down where the floor is broken off
FALLS_IN = 502
# where it is darker or lighter than the rest: (middle, row, half width, half height, how much)
PLACES = (
    (20, 110, 110, 120, 0.12), (560, 60, 90, 60, -0.06), (1080, 90, 110, 130, 0.16), (230, 40, 70, 40, -0.16),
    (412, 118, 34, 44, -0.24), (560, 110, 34, 40, 0.16), (652, 160, 62, 30, 0.2), (720, 60, 60, 60, -0.12), (930, 60, 40, 60, -0.1), (986, 158, 40, 24, -0.3),
    # the blue dark between two lamps
    (186, 130, 30, 50, -0.2), (312, 110, 40, 56, -0.16), (764, 40, 60, 40, -0.12), (908, 140, 26, 44, -0.14),
    # what the day that falls into the cellar gives back
    (506, 198, 58, 30, 0.4), (424, 190, 30, 40, -0.12), (780, 190, 60, 34, 0.06),
)
# the hall's upper half is seen through more air than what one walks on there: (from, to, first row, last), how much
UPSTAIRS, AIRY = (398, 584, 46, 146), 0.2
# the heap in the cellar (bm_scene_pass_mound.py), (from, past the last, its first row under its edge, last), the paving's own
# edge there, and the most light on its faces
HEAP, HEAP_FLOOR, HEAPED = (446, 580, 187, 203), 192, 0.2
# the walk over the hall, (from, past the last) of both its lengths and its first row, and its ends the day comes by
WALKS, WALK, BY_THE_DAY = ((372, 436), (468, 564)), 88, (452, 34)


def field():
    """How light every pixel of the zone is, 0 the ordinary half-light by a wall."""
    x, y = np.arange(WIDE)[None] + LEFT, np.arange(TALL)[:, None].astype(float)
    floor = floor_rows()[None]
    out = np.full((TALL, WIDE), -0.2)
    out -= 0.4 * np.clip((74 - y) / 60, 0, 1)
    out -= 0.4 * np.clip((y - floor - 7) / 34, 0, 1)
    # the edge he walks on is the clearest line of the picture
    out += np.where((y >= floor) & (y < floor + 5), 0.1, 0) + np.where((y >= floor) & (y < floor + 2), 0.24, 0)

    # what hangs over the road is nearer than the wall and turned from the light, and the wall right under it
    # lies in its shade
    lip = underside()[None]
    out -= 0.34 * (y < lip - 3) * np.clip(lip / 24, 0, 1) + 0.2 * (lip > 0) * np.clip(1 - (y - lip) / 13, 0, 1) * (y >= lip - 3)
    out += under_floors(y) + upstairs(x, y)
    for middle, row, wide, tall, much in PLACES:
        out += much * np.clip(1.3 - np.hypot((x - middle) / wide, (y - row) / tall), 0, 1)

    for start, land, half, strong, *whole in SHAFTS:
        foot = np.interp(land, np.arange(WIDE) + LEFT, floor[0])
        middle = start + (land - start) * y / foot
        across = np.abs(x - middle) / (half * (0.7 + 0.3 * y / foot))
        # it lands on whatever lies there, and thins out down the faces of that and over the water alike
        ends = np.maximum(floor, foot) if land == FALLS_IN else floor
        body = np.clip(1.35 - across, 0, 1) * np.clip(1 - (y - ends - 2) / 9, 0, 1)
        out += strong * body * np.clip((y + 2) / (whole[0] if whole else 1), 0, 1)

    out = np.where(on_the_heap(x, y), np.minimum(out, HEAPED), out)

    return out + 0.05 * noise((WIDE, TALL), (22, 12), 7)


def on_the_heap(x, y):
    """The faces of what lies under the shaft in the cellar: they look at us and not up, and keep their joints and edges."""
    left, right, top, foot = HEAP

    return (x >= left) & (x < right) & (y >= top) & (y < foot) & ((y < HEAP_FLOOR) | (y >= HEAP_FLOOR + 2))


def upstairs(x, y):
    """The air of the hall before all that stands behind its walk, and the day along the walk's own lip."""
    left, right, top, foot = UPSTAIRS
    walked = np.logical_or.reduce([(x >= first) & (x < last) for first, last in WALKS]) & (y >= WALK)
    edge = np.clip(np.minimum(np.minimum(x - left, right - x), np.minimum(y - top, foot - y)) / 10, 0, 1)
    middle, reach = BY_THE_DAY
    near = np.clip(1.5 - np.abs(x - middle) / reach, 0, 1)

    return AIRY * edge * ~(walked & (y < WALK + 16)) + 0.5 * near * walked * (y < WALK + 3) + 0.2 * near * walked * (y < WALK + 8)


def under_floors(y):
    """The floors that are left over the cellars, lit along their walk line and dark below, the shade right
    under them, and the water the gallery stands in."""
    top = ROAD - SLAB_TOP
    foot = top + SLAB_DEEP
    out = np.where((y >= top) & (y < top + 5), 0.3, 0) + np.where((y >= top) & (y < top + 2), 0.24, 0) - np.where((y >= top + 6) & (y < foot), 0.16, 0)
    out = out - 0.34 * np.clip(1 - (y - foot) / 20, 0, 1) * (y >= foot)
    out = out * slab_over()[None]
    x = columns()[None]
    for first, last in UNDERCUT:
        out = out + ((x >= first) & (x < last) & (y > 176)) * 0.3

    return out


def grid(height, width):
    return np.tile(THRESHOLD, (height // 4 + 1, width // 4 + 1))[:height, :width]


def slid_there():
    """Where the roof that slid is seen, and not what grows on it."""
    out = np.zeros((TALL, WIDE), bool)
    left, top = SLID_AT
    heap = np.asarray(Image.open(BACKDROPS / 'dress/pass-slid.png').convert('RGBA'))[..., 3] > 0
    out[top + SLID[1] - len(heap):top + SLID[1], left - LEFT:left - LEFT + SLID[0]] = heap

    return out


def shade():
    steps = np.clip(LEVEL + field() * 5, 0, len(TONES) - 1.01)
    whole = np.floor(steps)
    part = np.clip((steps - whole - 0.5) / 0.3 + 0.5, 0, 1)
    level = (whole + (part > grid(TALL, WIDE))).astype(int)

    # over a half `hard-light` is no product any more: there the day washes a stone's own ink out
    tones = np.where((level > LEVEL)[..., None], TONES[level], TONES[level] * turned_stones())
    tones[slid_there()] = TONES[UNDER_SLID]

    return Image.fromarray(np.dstack([tones.clip(0, 255), np.full(level.shape, 255)]).round().astype(np.uint8))


# from the rim of a lamp's round in; no redder than this, or blue stone under its rim goes mauve
AMBER = ramp('#867d6b', '#97825e', '#ab874e', '#c18f43', '#d4993c')


if __name__ == '__main__':
    print(save(overscanned(shade()), 'backdrops/beng-mealea/fx/pass-shade.png', most=200))
