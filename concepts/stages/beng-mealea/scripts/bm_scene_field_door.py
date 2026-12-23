"""The first thing he sees: one doorframe of the temple left standing by itself on a heap of its own
stones, behind the raiders' boards, two giants in the shade behind it, and through it the gold air with one great
tree far off in it. After field-mid, turned to the light."""
import numpy as np
from PIL import Image

from bm_art import onto, palette_of, pieces, snapped
from bm_glow import threshold
from bm_scene_field_ferns import creeper, fern
from bm_scene_field_giants import planted, tree
from bm_scene_field_grown import grown, moss_side
from bm_scene_field_heaps import heap, mossy, shown
from bm_scene_field_leaves import leafy
from bm_scene_field_light import struck, sunlit
from bm_scene_field_roots import limb
from bm_scene_field_tones import (
    DARK_BARK, DIM_WOOD, FAR_LEAF, FAR_TRUNK, GLOW, HEAP_STONE, NEAR_LEAF, ROOT_BARK, THICKET, in_tones, picture,
)
from bm_sets_cut import in_zone, matter

SIZE = (214, 160)
# the heap's line: it lies under the boards, so the frame's foot is just over them
LINE = [(0, 158), (16, 146), (30, 128), (44, 108), (58, 97), (150, 95), (166, 106), (180, 126), (196, 142), (213, 158)]
DOOR = (68, 14)
AT = (188, 42)


def frame():
    whole = pieces(snapped('field-mid'))[1][1].transpose(Image.Transpose.FLIP_LEFT_RIGHT)

    return in_zone(matter(whole, 'stone moss', lift=0.1), 'field')


def rooted(light):
    """Roots that came down over the heap when the wall round the door fell."""
    limb(light, [(148, 92, 3), (158, 108, 3), (163, 126, 2.6), (174, 142, 2), (178, 160, 1.4)], 5, 0.62)
    limb(light, [(160, 112, 2.2), (150, 128, 2), (146, 146, 1.6), (138, 160, 1)], 6, 0.56)
    limb(light, [(62, 94, 2.4), (52, 110, 2.4), (47, 128, 2), (36, 144, 1.6), (32, 160, 1)], 7, 0.6)

    return light


# the giants behind the heap as (which, its middle, how much of its light the shade leaves it, its bark's seed, the side its
# moss is on, how it grew): their feet are under the stones
GIANTS = [
    ('straight', 36, 0.66, 9, 'right', dict(lean=-8, bow=5, narrow=0.82, burls=[(1, 74, 3.2)], ways=[[(-0.7, -4, 2), (0, 48, 2.2), (0.6, 92, 2), (0.1, 130, 1.6), (0.8, 164, 1)]])),
    ('broad', 182, 0.8, 21, 'left', dict(lean=9, bow=-3, narrow=0.82, burls=[(1, 96, 4)])),
]
# the air inside the frame: (left, top, right, bottom)
OPENING = (93, 28, 117, 86)
# the picture goes up to the screen's top, `OVER` rows over the frame's own, for the giants do
OVER = 42


def shade():
    out = Image.new('RGBA', (SIZE[0], SIZE[1] + OVER))
    for name, middle, share, seed, side, grew in GIANTS:
        light = grown(tree(name, 192, seed), seed, **grew)
        stem = shown(light * share, DARK_BARK)
        stem.alpha_composite(shown(moss_side(light, seed, side), THICKET))
        planted(out, stem, middle)

    return out


def beyond():
    """What the frame frames: one giant in the noon, pale all down its left and round to its shade, its roots spread over
    a strip of ground that the light lies on; the air is at its brightest only in a thin halo round it."""
    left, top, right, foot = OPENING
    width, tall = right - left, foot - top
    y, x = np.mgrid[0:tall, 0:width]
    grain = (threshold(tall, width) - 0.5) * 0.8
    out = GLOW[np.clip(np.floor(3 - np.abs(y - 26) / 22 + grain), 1, 3).astype(int)]
    ground = tall - 9 + np.round(np.sin(x / 4))
    half = 4 + 7.5 * np.clip((y - tall + 27) / 20, 0, 1) ** 2.6
    away = x - 13 - np.sin(y / 11) * 0.8
    out[np.abs(away) < half + 1.8 + 0.7 * np.sin(y / 3)] = GLOW[5]
    # behind it others, so pale that they are only steps of the air
    for middle in (2, 22):
        out[(np.abs(x - middle) < 1.5) & (np.abs(away) > half + 2)] = FAR_TRUNK[4]

    stem = np.abs(away) < half
    tone = np.select([away < -half * 0.5, away < half * 0.05, away < half * 0.5], [5, 2, 0], -1)
    bark = np.vstack([FAR_TRUNK, DIM_WOOD[:1]])
    # the folds its roots begin in
    fold = (y > tall - 24) & (np.abs(np.abs(away) - half * 0.5) < 0.6)
    out[stem] = bark[np.where(fold, 0, tone)][stem]
    out[y >= ground] = FAR_LEAF[2]
    out[y == ground] = np.where((np.abs(away) > half * 0.7)[..., None], GLOW[3], FAR_LEAF[1])[y == ground]
    out[(y > ground + 2) & ((x * 5 + y * 3) % 7 < 3)] = FAR_LEAF[0]
    crown = leafy(width, tall, [(18, 1, 7, 0.36), (8, 0, 6, 0.6), (22, 8, 4, 0.3), (13, 5, 4, 0.6), (3, 5, 3, 0.66)], 6)
    out = np.where(np.isnan(crown)[..., None], out, in_tones(np.nan_to_num(crown), FAR_LEAF))

    return picture(out, np.ones((tall, width), bool))


def heap_and_frame():
    out = Image.new('RGBA', SIZE)
    out.alpha_composite(beyond(), OPENING[:2])
    stones = heap(*SIZE, LINE, 7)
    out.alpha_composite(shown(stones, HEAP_STONE))
    out.alpha_composite(shown(rooted(np.full(stones.shape, np.nan)), ROOT_BARK))
    out.alpha_composite(shown(mossy(stones, 3, 0.62, 5), NEAR_LEAF))
    out.alpha_composite(shadowed_right(frame()), DOOR)
    green = np.full(stones.shape, np.nan)
    for x, foot, size, seed in ((58, 100, 15, 4), (150, 98, 18, 9), (30, 132, 13, 5), (186, 138, 14, 6)):
        fern(green, x, foot, size, seed, 0.66)

    creeper(green, 80, 20, 34, 3, 0.62)
    out.alpha_composite(shown(green, NEAR_LEAF))

    return sunlit(out, struck(SIZE, *AT, 'door'), shade=0.88)


def lone_door():
    out = shade()
    out.alpha_composite(heap_and_frame(), (0, OVER))

    return onto(out, palette_of([out], 44))


def shadowed_right(piece):
    """The right third of each of its posts in clear shade, so the frame stands out round and pale."""
    pixels = np.asarray(piece).astype(float).copy()
    x = np.arange(piece.width)[None]
    dark = ((x > 27) & (x < 34)) | (x > 70)
    dark = np.broadcast_to(dark, pixels.shape[:2]) & (np.arange(piece.height)[:, None] > 16)
    pixels[dark, :3] = pixels[dark, :3] * 0.62 + np.array([18, 46, 38]) * 0.3

    return Image.fromarray(pixels.round().astype(np.uint8))
