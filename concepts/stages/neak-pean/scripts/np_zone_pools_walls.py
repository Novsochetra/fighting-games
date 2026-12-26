"""The far walls of the pools, behind the road's stones and under water: worn coping, the pale line the
water left, and under it the dark wet courses, from `o-full`; and the worn steps the round sanctuary stands
on, from `o-shaft-a`. The emptied pool's is `np_zone_pools_dry`.
"""
from PIL import Image

from np_art import graded, painting
from np_fit import folded
from np_pools_paint import REWORK, far_off, stonework, things
from np_zone_pools_dry import MIST, emptied_wall

# the steps in their painting at `STEPS_WIDE`, whole stones from joint to joint: one with its worn left end,
# one with its worn right end, one from between, and the lowest course, half sunk in the silt
STEPS_WIDE, STEP_TALL, DOOR = 483, 16, 120
LEFT_END, RIGHT_END, BETWEEN, LOWEST = (33, 64, 79), (211, 47, 289), (93, 30, 147), (36, 64, 252, 77)
# how light and how green the water left each step
DAMP = ((0.9, 0.88, 0.72), (0.7, 0.74, 0.6), (0.56, 0.62, 0.5))


def behind(piece, share=0.12):
    return far_off(stonework(piece), share, 28, MIST)


def banded(wide, bands):
    """Courses of the paintings over one another, `(source, first column, first row, last row)`: each
    changes to the next along a joint."""
    out = Image.new('RGBA', (wide, sum(last - first for _, _, first, last in bands)))
    top = 0
    for source, column, first, last in bands:
        out.alpha_composite(source.crop((column, first, column + wide, last)), (0, top))
        top += last - first

    return out


def full_wall(wide, starts):
    """Coping, then the tide line where the pool's water stands, then its wet courses down to the bed."""
    long = things('o-full')[0]
    first, second, third, fourth, fifth = starts

    return behind(banded(wide, [(long, first, 0, 15), (long, second, 47, 62), (long, third, 62, 75), (long, fourth, 62, 75),
                                (long, fifth, 62, 75)]))


def laid(stair, stones):
    """Stones of the stair side by side, each `(first column, first row, last column)`."""
    out = Image.new('RGBA', (sum(last - first for first, _, last in stones), STEP_TALL))
    left = 0
    for first, row, last in stones:
        out.alpha_composite(stair.crop((first, row, last, row + STEP_TALL)), (left, 0))
        left += last - first

    return out


def central_wall(wide=216):
    """The sanctuary's side of the central pool, all of it under water: wet courses, and the three worn steps
    it stands on."""
    long, stair = things('o-full')[0], painting(str(REWORK / 'o-shaft-a.png'), width=STEPS_WIDE, colours=40, keyed=False)
    out = behind(banded(wide, [(long, 98, 47, 62), (long, 20, 62, 75), (long, 147, 62, 75), (long, 60, 62, 75)]), 0.3)
    steps = [laid(stair, (LEFT_END, RIGHT_END)), laid(stair, (LEFT_END, BETWEEN, RIGHT_END)), stair.crop(LOWEST)]
    top = out.height - sum(step.height for step in steps)
    for step, damp in zip(steps, DAMP):
        wet = far_off(graded(step, multiply=damp, saturation=0.66), 0.14, 20, MIST)
        out.alpha_composite(wet, (max(0, DOOR - step.width // 2), top))
        top += step.height

    return folded(out, 40)


def layers():
    return {'dress/pool-wall-full': full_wall(188, (0, 98, 150, 20, 175)), 'dress/pool-wall-deep': central_wall(),
            'dress/pool-wall-dry': emptied_wall()}
