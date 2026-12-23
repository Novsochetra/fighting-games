"""Where the shaft comes out in the court: the underside of the court's own ground. The ride draws that ground
three courses deep and flat; its next stones hang here as they broke, in the same bond, with the roots, the
rope and the raiders' masts gone up behind them.

`ride/hoist-rim` lies over both, on the shaft's rows from RIM_TOP down."""
import numpy as np
from PIL import Image

from bm_art import save
from bm_inks import BAMBOO, NEW_TIMBER, ROOT, ROPE, STONE, in_light
from bm_kit_matter import noise
from bm_pieces import onto, palette_of
from bm_props_matter import blank, lay
from bm_scene_hoist_beams import CUT, EDGE, RIM_TALL, RIM_TOP, bracket, woodwork
from bm_scene_hoist_blocks import blocks_of, cut_out, middles
from bm_scene_hoist_ground import SHADE, ground, toward_court
from bm_scene_hoist_held import HOLDING, JAMMED, mossed, quarried
from bm_scene_hoist_light import grid, unplummed
from bm_scene_hoist_parts import WIDE
from bm_scene_hoist_root import parted
from bm_scene_pass_parts import grown as swollen
from bm_scene_pass_roots import curtain
from bm_scene_pass_stone import WEIGHTS, painted as inked

# the mouth the deck goes up through, and what stands on both its sides (heap-hoist-mouth)
MOUTH = (238, 346)
HEAP = dict(slate=STONE['heap'], root=in_light(ROOT, 'heap'), moss=STONE['heap'], damp=STONE['heap'])


def hanging(stone):
    """Which of its blocks are left: every one that starts over a ragged line, whole."""
    light = stone @ WEIGHTS / 255
    even = light / np.median(light) * 0.42
    labels, count = blocks_of(np.clip(even, 0, 1))
    down, across = middles(labels, count)
    line = CUT - RIM_TOP + 20 + 15 * noise((WIDE, 16), (62, 16), 23)[0] + 9 * noise((WIDE, 16), (23, 16), 24)[0]
    near = np.minimum(np.abs(np.arange(WIDE) - MOUTH[0]), np.abs(np.arange(WIDE) - MOUTH[1]))
    # beside the mouth the courses go on down to the baulk each side of it lies on
    line = np.maximum(line, CUT - RIM_TOP + 8)
    # and lower where a great root comes out from behind them, or a beam goes in
    for middle, lower, wide in LOW:
        line += lower * np.clip(2.0 - np.abs(np.arange(WIDE) - middle) / wide, 0, 1)

    at = np.clip(across.round().astype(int), 0, WIDE - 1)
    stays = down < line[at]
    stays[0] = False
    kept = stays[labels]
    x, y = np.arange(WIDE)[None], np.arange(RIM_TALL)[:, None]
    kept |= y < line[None] - 7
    # its sides are as broken as whatever else was cut through here: a stone stands out, the next one has gone
    worn = [4.5 + 6 * noise((RIM_TALL, 16), (11, 16), seed)[0][:, None] + 1.5 * noise((RIM_TALL, 16), (3, 16), seed + 1)[0][:, None] for seed in (12, 15, 18)]
    kept = np.where(near[None] < CARRIED - worn[2] * 1.4, (labels > 0) & (y < EDGE - RIM_TOP - 1), kept)
    kept &= (x < MOUTH[0] - worn[0]) | (x > MOUTH[1] + worn[1])

    return swollen(kept) | kept, kept


# from which row of the shaft to which how much of the court's shade is left on them, how much darker each step down is, and
# the pale edge of a stone along what of it looks up and left
EVENING, DARKER, PALE = ((36, 56), (0.4, 0.12)), 0.07, np.array([132, 184, 172])


def rimmed(rgb, y):
    """A broken pale line along every stone's upper left edge: what tells one from the next where all are of one dark."""
    light = rgb @ WEIGHTS / 255
    stone = light > 0.2
    open_there = stone & ~(np.roll(stone, 1, 0) & np.roll(stone, 1, 1))
    share = 0.42 * np.clip((y - 34) / 12, 0, 1) * (noise((WIDE, RIM_TALL), (7, 5), 37) > -0.1) * open_there

    return rgb + (PALE - rgb) * share[..., None]


def rocks():
    stone = ground(RIM_TOP, RIM_TALL)
    whole, kept = hanging(stone)
    y = np.arange(RIM_TALL)[:, None] + RIM_TOP
    # deeper is darker, in three steps that meet in a dither, and every open edge is drawn
    depth = np.clip((y - CUT + 4) / 34, 0, 1) * 3
    step = np.floor(depth + grid(RIM_TALL, WIDE) * 0.6)
    # but the evening that comes up the shaft takes the court's own shade off them, more of it the nearer they hang to it
    out = toward_court(rimmed(ground(RIM_TOP, RIM_TALL, np.interp(y[:, 0], *EVENING)), y), RIM_TOP)
    out = out * (1 - DARKER * step[..., None]) + SHADE * 0.6 * DARKER * step[..., None]

    edge = whole & ~kept
    below = kept & ~np.roll(kept, -1, 0)
    out[edge | below] = STONE['heap'][0]

    pixels = np.dstack([out.round(), np.where(whole, 255, 0)]).astype(np.uint8)
    # nothing over the last course of the ground itself: it is there already
    pixels[: CUT - RIM_TOP - 10] = 0
    # the last rows know the first ones as their neighbours
    pixels[-8:] = 0

    return Image.fromarray(pixels), whole


# (from, width, its strands, seed): roots out of the joints, longest beside the mouth
HUNG = (
    (26, 60, ((10, 34, 3), (30, 52, 4), (48, 26, 2)), 3), (148, 74, ((12, 58, 5), (36, 30, 2), (58, 74, 6)), 8),
    (350, 52, ((10, 60, 4), (26, 34, 3), (42, 22, 2)), 12), (436, 70, ((12, 40, 3), (34, 78, 6), (58, 46, 3)), 19), (536, 70, ((14, 66, 5), (40, 34, 3), (58, 54, 4)), 27),
)
# as many as it may have
COLOURS = 150
# how far from the mouth the court's stones lie on its baulks
CARRIED = 29
# where the court's stones hang lower: (their middle, by how much, half as wide)
LOW = ((391, 22, 10), (434, 20, 14), (196, 14, 14), (176, 14, 12), (112, 12, 11), (40, 10, 14), (556, 12, 14))
# blocks of the court's own wall, by their corners on it, the light on each from the upper left as it lay there
BLOCKS = dict(
    split=((330, 26), (359, 11), (365, 21), (337, 39)),
    tipped=((213, 70), (232, 60), (245, 72), (238, 87), (219, 86)), wedged=((219, 62), (238, 61), (248, 75), (236, 90), (216, 80)),
    flat=((371, 63), (391, 65), (390, 78), (372, 77)), low=((231, 39), (255, 40), (250, 56), (230, 53)),
)
# those the great roots come out from behind, as (which, left, row, how much of its light is left)
LAID = (
    ('split', 96, 46, 0.86), ('flat', 118, 60, 0.7), ('low', 162, 50, 0.8), ('flat', 180, 60, 0.68), ('low', 414, 50, 0.8), ('tipped', 410, 72, 0.86), ('wedged', 446, 70, 0.78),
)


def rim():
    rock, whole = rocks()
    out = blank(WIDE, RIM_TALL)
    for x, wide, strands, seed in HUNG:
        lay(out, curtain(wide, RIM_TALL - 18, strands, seed, hairs=5), x, 16)

    image = Image.fromarray(unplummed(np.asarray(inked(out, HEAP)).astype(float)).astype(np.uint8))

    wood = dict(new_timber=in_light(NEW_TIMBER, 'heap'), bamboo=in_light(BAMBOO, 'heap'), rope=in_light(ROPE, 'heap'))
    image.alpha_composite(inked(woodwork(), wood))
    image.alpha_composite(mossed(rock))
    wall = ground(RIM_TOP, RIM_TALL)
    blocks = Image.new('RGBA', image.size)
    for which, left, row, light in LAID:
        blocks.alpha_composite(cut_out(wall, BLOCKS[which], STONE['heap'][0], light), (left, row - RIM_TOP))

    pixels = np.asarray(blocks).copy()
    pixels[..., :3] = toward_court(pixels[..., :3].astype(float), RIM_TOP).round()
    image.alpha_composite(Image.fromarray(pixels))
    image.alpha_composite(quarried(JAMMED))

    image.alpha_composite(inked(bracket(), {**HEAP, **wood}))
    image.alpha_composite(quarried(HOLDING))
    image.alpha_composite(Image.fromarray(parted()))

    return onto(image, palette_of([image], COLOURS))


if __name__ == '__main__':
    print(save(rim(), 'backdrops/beng-mealea/ride/hoist-rim.png', most=160))
