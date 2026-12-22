"""The upper ways that are built, not roofs: the headman's loading stage between his porch and the
crane, the crane itself, and the snapped walkway's tall post as the storms have left it."""
import numpy as np
from PIL import Image

from pd_art import home
from pd_zone_village_matter import CANE, INK, blank, box, cane, lashing, lay, letters
from pd_zone_village_ties import ROPE
from pd_zone_village_water import TIMBER, WEED

GRAIN = (3, 5, 6, 5, 4, 3, 2, 1)
STAGE = 40
# how far the beam under the stage reaches past it, to the porch's corner post and to the crane's
REACH = 14
HOOK = ['...kwk..', '..kwdk..', '..kwk...', 'k.kwk.k.', 'wkkwdkwk', 'kwwwddk.', '.kwddk..', '..kkk...']
HOOK_INKS = {'k': INK, 'w': TIMBER[5], 'd': TIMBER[3]}


def beam(canvas, left, top, right, levels=(5, 4, 2)):
    box(canvas, left, top - 1, right, top, INK)
    for row, level in enumerate(levels):
        box(canvas, left, top + row, right, top + row + 1, TIMBER[level])
    box(canvas, left, top + len(levels), right, top + len(levels) + 1, INK)
    box(canvas, left - 1, top, left, top + len(levels), INK)
    box(canvas, right, top, right + 1, top + len(levels), INK)


def hoist_stage():
    """A floor of split bamboo on one long beam, the beam tied to the porch's post at one end and the
    crane's at the other; the ends of the floor's joists show under it, a hank of rope hangs off it."""
    width = STAGE + REACH * 2
    canvas = blank(width, 28)
    left, right = REACH, REACH + STAGE
    beam(canvas, 2, 6, width - 5)
    for x in (left + 4, left + 17, left + 27, right - 5):
        box(canvas, x - 1, 3, x + 4, 7, INK)
        box(canvas, x, 4, x + 3, 6, TIMBER[5])
        box(canvas, x + 2, 4, x + 3, 6, TIMBER[2])
    cane(canvas, left - 1, 0, right + 1, 3, 3, 13, 3)
    box(canvas, left - 1, 3, right + 1, 4, INK)
    for x in (left + 9, left + 31):
        lashing(canvas, x, 0, 3, 4)
    for x, wide in ((1, 6), (width - 11, 6)):
        lashing(canvas, x, 4, wide, 6)
    for y in range(9, 24):
        x = left + 21 + round(1.5 * np.sin(y / 4))
        canvas[y, x] = (*ROPE[3 if y % 3 else 1], 255)
        canvas[y, x + 1] = (*ROPE[0], 255)
    lay(canvas, letters(HOOK, HOOK_INKS), left + 17, 19)

    return canvas


def crane(width=46, height=100, peg=36):
    """The landing's crane: a post with its grain and a long check in it, an arm out over the water with
    its brace, and the peg a load hangs from."""
    canvas = blank(width, height)
    weathered(canvas, 5, 1, height)
    box(canvas, 5, 0, 13, 1, INK)
    beam(canvas, 1, 5, peg + 5, (5, 4, 2))
    for i in range(18):
        for down, level in enumerate((None, 4, 3, 1, None)):
            y = 26 - i + down
            if y > 8:
                canvas[y, 14 + i] = (*(INK if level is None else TIMBER[level]), 255)
    lashing(canvas, 5, 4, 8, 6)
    lashing(canvas, 5, 27, 8, 3)
    box(canvas, peg - 2, 3, peg + 3, 10, INK)
    box(canvas, peg - 1, 4, peg + 2, 9, CANE[2])

    return canvas


def weathered(canvas, left, start, end):
    """An old round post eight wide: long uneven grain down it, a check that opens and closes."""
    rng = np.random.default_rng(left + end)
    drift = np.repeat(rng.uniform(-0.8, 0.8, (end // 7 + 2, len(GRAIN))), 7, 0)
    for y in range(start, end):
        for i, level in enumerate(GRAIN):
            tone = level + drift[y - start, i] + rng.uniform(-0.3, 0.3)
            canvas[y, left + i] = (*TIMBER[int(np.clip(round(tone), 1, 6))], 255)
        if (start + 24 < y < start + 47) or (y > start + 66 and y < start + 80):
            canvas[y, left + 3 + (y // 9) % 2] = (*TIMBER[1], 255)
    box(canvas, left - 1, start, left, end, INK)
    box(canvas, left + 8, start, left + 9, end, INK)


# the tallest post of the village in the walkway's picture: its first column and the row it starts on
MAST = (9, 11)


def walkway_end():
    """The snapped walkway on its one tall post: the post with its grain and a notch where a beam once
    lay, a boat's line tied round it, silt and weed where the floods have stood."""
    canvas = np.asarray(Image.open(home('decks/pdStubRight.png')).convert('RGBA')).copy()
    left, start = MAST
    foot = canvas.shape[0]
    post = blank(canvas.shape[1], foot)
    weathered(post, left, start, foot)
    box(post, left + 5, start + 19, left + 8, start + 27, INK)
    box(post, left + 5, start + 25, left + 8, start + 26, TIMBER[5])
    for turn in range(3):
        y = start + 57 + turn * 2
        box(post, left - 1, y, left + 9, y + 1, ROPE[2])
        box(post, left, y, left + 3, y + 1, ROPE[3])
        box(post, left - 1, y + 1, left + 9, y + 2, ROPE[0])
    for step in range(17):
        x, y = left + 9 + step // 2, start + 62 + round(step * 1.25)
        post[y, x] = (*ROPE[2 if step % 3 else 1], 255)
    rng = np.random.default_rng(96)
    tide = foot - 30
    for i in range(-1, 9):
        top = tide - (3, 1, 4, 7, 5, 2, 0, 3, 5, 1)[i + 1]
        for y in range(top, foot):
            level = 3 - max(0, i) // 3 - (rng.random() < 0.3)
            if y > top + 5 or rng.random() < 0.75:
                post[y, left + i] = (*WEED[max(0, level)], 255)
        post[top - 4 - i % 2, left + min(7, max(0, i))] = (176, 168, 146, 255)
    solid = post[..., 3] > 0
    canvas[solid] = post[solid]

    return canvas


STAGES = {'pdHoistStage': hoist_stage, 'pdWalkwayEnd': walkway_end}
