"""The old grey span of the second breach (`sprites/lake/bm-planks-moat.png`), in the engine's four frames: whole,
shaking and falling as every other, and then only what stays: a splintered stub on each bank, a rope's end, and
two baulks half sunk in the moat."""
import numpy as np
from PIL import Image

from bm_props_bits import beam, splintered
from bm_props_matter import blank, outlined, painted
from bm_save import GAME, home_of
from bm_scene_causeway_block import OUTLINE

SHEET = GAME / 'sprites/lake'
WIDE, TALL, FRAMES = 66, 87, 4
# its last frame hangs from the head of the bare column, a tread under the walk line; the moat is so far down it
WATER = 27


def left_over():
    out = blank(WIDE, TALL)
    beam(out, (0, 4), (9, 7), 6, 'old_timber', 3, base=0.6, streak=0.2)
    beam(out, (WIDE - 1, 4), (WIDE - 9, 8), 6, 'old_timber', 4, base=0.52, streak=0.2)
    splintered(out, (10, 7), (1, 0.4), 1, 3)
    splintered(out, (WIDE - 10, 8), (-1, 0.4), 2, 3)
    beam(out, (4, WATER + 3), (27, WATER), 6, 'old_timber', 5, base=0.62, streak=0.2)
    beam(out, (44, WATER), (64, WATER + 3), 6, 'old_timber', 6, base=0.56, streak=0.2)
    for step in range(9):
        out.light[9 + step, 4 + step // 4], out.ink[9 + step, 4 + step // 4] = 0.75 - 0.3 * (step % 2), 'rope'

    return painted(outlined(out, but=('rope',)), 'moat')


def spans():
    whole = Image.open(home_of(SHEET / 'bm-planks.png')).convert('RGBA')
    out = Image.new('RGBA', (WIDE * FRAMES, TALL))
    out.alpha_composite(whole.crop((0, 0, WIDE * 3, TALL)))
    out.alpha_composite(left_over(), (WIDE * 3, 0))

    return out


if __name__ == '__main__':
    picture = spans()
    picture.save(SHEET / 'bm-planks-moat.png')
    print('bm-planks-moat', picture.size, OUTLINE['moat'], np.asarray(picture)[..., 3].max())
