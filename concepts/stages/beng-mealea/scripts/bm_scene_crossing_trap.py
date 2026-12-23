"""The fishers' other stage, off the far landing: a small floor of split bamboo on canes set wide apart, the
weir of woven stakes that leads the fish to it, and on the weir the long basket they are taken in, up out
of the water to dry. The row a fighter stands on is `WALK`."""
import numpy as np

from bm_kit_matter import noise
from bm_props_bits import beam, cord
from bm_props_matter import blank, outlined, painted, put
from bm_props_parts import girt, knot, shaded
from bm_props_wood import bamboo
from bm_scene_crossing_drowned import drowned
from bm_scene_crossing_old_road import UNDER, WATER

WALK, RISE, WIDE = 16, 32, 32
# the weir goes out this far to the left of the floor; the picture is as wide on its other side
ROOM = 66
# the column of the weir's tallest cane, and the row its trap is hung up on
HOOK, HUNG = 24, 14
# the water, a little nearer than where the old road stands in it
LINE = WALK + RISE + WATER + 4


def weir(out, left, right):
    """Split stakes side by side, lower the further out they go, two withies woven through them, a stout
    cane driven in among them wherever they would give."""
    random = np.random.default_rng(12)
    lift = noise((64, 12), (17, 12), 5)[0]
    for x in range(left, right, 2):
        out_there = 1 - (x - left) / (right - left)
        top = LINE - 15 + round(out_there * 7 + lift[x % 64] * 2) + int(random.integers(0, 4))
        out.light[top:LINE + 10, x], out.ink[top:LINE + 10, x] = (0.8, 0.56, 0.68)[x // 2 % 3], 'straw'
        out.light[top + 1:LINE + 10, x + 1], out.ink[top + 1:LINE + 10, x + 1] = 0.12, 'straw'
        out.light[top, x] = 0.96

    for row in (LINE - 5, LINE - 9):
        for x in range(left - 1 if row > LINE - 7 else left + 13, right):
            out.light[row, x], out.ink[row, x] = 0.84 if (x // 2 + row) % 2 else 0.3, 'rope'

    for x, over in ((left + 3, 10), (HOOK, LINE - HUNG + 5), (right - 5, 15)):
        for step, light in enumerate((0.84, 0.6, 0.24)):
            out.light[LINE - over:LINE + 12, x + step], out.ink[LINE - over:LINE + 12, x + step] = light, 'bamboo'

        out.light[LINE - over + 5, x:x + 3] = 0.12


def basket(out, middle, top, tall=25):
    """The trap of thin canes, hung up by its mouth on the weir, clear of the stage and of the stones: a flare, a neck, a long belly that runs out to a point,
    hooped where it is widest."""
    at, half_at = (0, 2, 5, 9, 15, 20, tall - 1), (5.2, 4.2, 3.0, 4.4, 4.0, 2.4, 0.6)
    for down in range(tall):
        half = np.interp(down, at, half_at)
        first, last = round(middle - half), round(middle + half)
        for x in range(first, last + 1):
            far = (x - middle) / (half + 0.5)
            hoop = down in (1, 5, 10, 16)
            light = 0.08 if x in (first, last) or down in (0, tall - 1) else (0.8 if hoop else (0.72, 0.3)[(x - round(middle)) % 2]) - far * 0.22
            out.light[top + down, x], out.ink[top + down, x] = np.clip(light, 0.05, 1), 'rope' if hoop else 'straw'


def trap_stage():
    tall = LINE + UNDER
    out = blank(WIDE + ROOM * 2, tall)
    left, right = ROOM, ROOM + WIDE
    weir(out, 8, left - 25)
    # two canes and no more: the way to the stone under it stays open between them
    for start, end in (((left + 5, WALK - 13), (left + 3, tall)), ((right - 5, WALK + 3), (right + 3, tall))):
        beam(out, start, end, 3.4, 'bamboo', 6, base=0.6)

    put(out, bamboo(WIDE + 8, 4, 91, base=0.5), 'bamboo', left - 4, WALK + 4)
    put(out, bamboo(WIDE + 2, 3, 92, base=0.78), 'straw', left - 1, WALK)
    put(out, bamboo(WIDE + 6, 3, 93, base=0.62), 'bamboo', left - 3, WALK + 2)
    shaded(out, (left, WALK + 8, right, WALK + 11), 0.2)
    for x in (left + 1, right - 6):
        girt(out, WALK + 5, x, x + 6, thick=2)
        knot(out, x, WALK + 6)

    beam(out, (HOOK - 3, HUNG + 1), (HOOK + 17, HUNG - 1), 3.4, 'bamboo', 9, base=0.6)
    knot(out, HOOK - 1, HUNG - 1)
    for x in (HOOK + 6, HOOK + 14):
        cord(out, (x, HUNG), (x, HUNG + 6))

    basket(out, HOOK + 10, HUNG + 6)

    return drowned(painted(outlined(out, but=('rope', 'straw')), 'moat'), LINE, 29)
