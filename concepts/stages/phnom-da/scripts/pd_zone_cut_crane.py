"""The Laterite Cut's shear legs: two pairs of long poles lashed at their heads over the second
bench, their wooden wheel, and the block the raiders hung on it, swinging in the storm and turning as it
does, so its right end comes round into sight and goes again."""
import numpy as np
from PIL import Image

from pd_art import graded
from pd_dress_hill_tone import BARK, WOOD
from pd_hill_kit import picture_of, rgba
from pd_hill_stone import quarry_blocks
from pd_zone_cut_spars import bound_head, loose_end, weather
from pd_zone_cut_stone import edged, mossed
from pd_zone_cut_wood import DARK, ROPE, lashing, pole, rope

WIDE, TALL = 128, 106
FOOT = TALL - 1
WHEEL = (64, 27)
BLOCK = (35, 26)
BLOCK_TOP = 49
SWINGS = (-2, -1, 0, 1, 2)
# how much of its right end shows at each of those swings, in columns
TURNED = (2, 3, 5, 7, 8)
# the two near poles: from foot to head, their thickness; and the turns of rope round their heads
NEAR = [((7, TALL + 3), (69, 2), (9, 6.5)), ((121, TALL + 3), (59, 2), (9, 6.5))]
HEAD = [(0, 2, 2), (3, 1, 1), (5, 2, 3), (9, 1, 2)]


def legs():
    pixels = np.zeros((TALL, WIDE, 4))
    for foot, head, seed in ((21, 70, 5), (107, 58, 6)):
        pole(pixels, (foot, TALL + 2), (head, 6), (7, 5), BARK, seed, 1.5)
    for spar, seed, knots, checks in ((NEAR[0], 1, (47, 83), ((30, 58, -0.2),)), (NEAR[1], 2, (33,), ((52, 74, 0.1), (12, 24, -0.3)))):
        pole(pixels, *spar, BARK, seed, 0)
        weather(pixels, spar, seed, knots, checks)

    return bound_head(browned(pixels), 54, 75, 7, HEAD)


def browned(pixels):
    """The line down a pole's outer side in the timber's dark brown: in black its lone pixels were a broken stair."""
    open_right = np.zeros(pixels.shape[:2], bool)
    open_right[:, :-1] = pixels[:, 1:, 3] == 0
    outer = open_right & (pixels[..., :3].sum(-1) < sum(BARK[1])) & (pixels[..., 3] > 0)
    pixels[outer, :3] = BARK[1]

    return pixels


def hauling(pixels):
    """The line from the wheel to the turns it is made fast with, half way down the right leg."""
    rope(pixels, (WHEEL[0] + 5, WHEEL[1]), (99, 70))
    lashing(pixels, 92, 106, 69, 3, -1)
    rope(pixels, (101, 78), (104, 97), sag=1)

    return pixels


def turned_to(stone, swing):
    """The block as it turns: its face a little narrower and its right end, in shade, as much wider."""
    wide, tall = BLOCK
    side = TURNED[SWINGS.index(swing)]
    face = np.asarray(stone.resize((wide - side, tall), Image.NEAREST)).astype(float)
    end = np.asarray(stone.crop((4, 0, 4 + side, tall))).astype(float) * (0.5, 0.42, 0.46, 1)
    end[1:3, :, :3] = end[1:3, :, :3] * 1.5
    end[0, -1:] = end[-1, -1:] = 0
    end[1:tall // 2, 0, :3] = (176, 88, 56)
    end[tall // 2 + 2:tall - 4, 0, :3] = (146, 68, 46)

    return picture_of(np.concatenate([face, end], axis=1))


def wheel(pixels, x, y, reach=6):
    rows, columns = np.mgrid[0:TALL, 0:WIDE]
    away = np.hypot(columns - x, rows - y)
    light = -((columns - x) * 0.6 + (rows - y) * 0.8) / reach
    rim, disc = away <= reach + 0.4, away <= reach - 1.2
    pixels[rim] = (*DARK, 255)
    tones = np.array(WOOD)[np.clip(np.round(2.8 + light * 1.8 - (away < 3) * 0.8), 1, 5).astype(int)]
    pixels[disc, :3] = tones[disc]
    pixels[away <= 1.2] = (*DARK, 255)


def hung_block():
    wide, tall = BLOCK
    blocks, _ = quarry_blocks(330, 78)
    source = max(blocks, key=lambda one: one.width)
    stone = Image.new('RGBA', (wide, tall))
    stone.paste(source.crop((0, 0, wide, tall)).resize((wide, tall), Image.NEAREST)
                if source.width < wide or source.height < tall else source.crop((0, 0, wide, tall)))
    pixels = rgba(graded(stone, (1.12, 1.0, 0.92), 1.1))
    for x, y in ((0, 0), (wide - 1, 0), (0, tall - 1), (wide - 1, tall - 1), (1, 0), (0, 1)):
        pixels[y, x] = 0

    return mossed(edged(picture_of(pixels)), [(0, wide, 0)], 6, 9, 0.7)


def hanging(swing):
    """The rope, the sling and the block, the lower the further to the side."""
    pixels = np.zeros((TALL, WIDE, 4))
    middle = WHEEL[0] + swing
    left, right = middle - BLOCK[0] // 2, middle + BLOCK[0] // 2 - 1
    rope(pixels, (WHEEL[0], WHEEL[1] + 5), (middle, BLOCK_TOP - 9), 2)
    scene = picture_of(pixels)
    scene.alpha_composite(turned_to(hung_block(), swing), (left, BLOCK_TOP))
    pixels = rgba(scene)
    side = TURNED[SWINGS.index(swing)]
    for corner in (left + 6, right - side - 6):
        rope(pixels, (middle, BLOCK_TOP - 9), (corner, BLOCK_TOP))
        rope(pixels, (corner, BLOCK_TOP), (corner, BLOCK_TOP + BLOCK[1] - 1), 2)
    pixels[BLOCK_TOP - 11:BLOCK_TOP - 8, middle - 1:middle + 2] = (*ROPE[2], 255)

    return pixels


def dripping(pixels, frame, swing):
    """Rain gathers under the block and at the lashings and lets go, one drop here and one there."""
    foot = BLOCK_TOP + BLOCK[1]
    for spot, start in ((8, 0), (19, 2), (29, 4)):
        fallen = ((frame + start) % len(SWINGS)) * 6
        x, y = WHEEL[0] - BLOCK[0] // 2 + spot + swing, foot + fallen
        if y < FOOT - 2:
            pixels[y:y + 2, x] = (206, 207, 196, 255)
    for x, row, start in ((57, 22, 1), (97, 81, 3)):
        y = row + ((frame + start) % len(SWINGS)) * 5
        pixels[y:y + 2, x] = (196, 204, 200, 255)


def crane():
    """`cut-crane-0..4`, from the block's left end of its swing to its right."""
    out = {}
    for frame, swing in enumerate(SWINGS):
        scene = picture_of(hauling(legs()))
        pixels = hanging(swing)
        wheel(pixels, *WHEEL)
        dripping(pixels, frame, swing)
        scene.alpha_composite(picture_of(pixels))
        final = rgba(scene)
        bound_head(final, 54, 75, 7, HEAD)
        loose_end(final, 74, 18, 11, 6 + swing)
        out[f'cut-crane-{frame}'] = picture_of(final)

    return out
