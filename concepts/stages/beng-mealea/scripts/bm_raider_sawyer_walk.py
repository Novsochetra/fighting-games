"""The Sawyer's plod: four painted steps, the same with his legs' shades changed over, under a chest whose shoulders turn
against them. What he carries is heavy: it hangs low before him from both hands, he sinks on each foot, and the saw, his
hat and his hammer come a frame after him, so no two of the eight are alike above the belt."""
from bm_raider_layers import moved, stacked, swapped
from bm_raider_saw import saw
from bm_raider_sawyer_apron import girded
from bm_raider_sawyer_bodies import standing
from bm_raider_sawyer_haul import chest, far_arm, hammer, near_arm, swinging_hat
from bm_raider_sawyer_joints import far_fist, on_saw
from bm_raider_sawyer_parts import STAGE, head, pose, scarf

FAR = dict(breech_light='breech', skin='skin_mid', skin_mid='skin_shade', light='skin', straw='skin_mid', hide='hide_shade')
NEAR = dict(breech='breech_light', skin_mid='skin', skin_shade='skin_mid', hide_shade='hide')

# a step's legs: the corners of its hind and front leg, which is the far one, how far its belt stands from the first
# step's, and how far each foot, hind and front, is set from the painted place: the one he stands on goes back with the
# floor, nine pixels a frame
STEPS = dict(
    wide=dict(hind=[(-20, -1), (-20, 12), (-13, 16), (-6, 14), (-6, 9), (-9, -1)], front=[(0, 12), (8, 17), (12, 14), (20, 4), (20, -1), (7, -1)], far='hind', along=0, set=(-4, 4)),
    trail=dict(hind=[(-17, -1), (-17, 10), (-9, 17), (-2, 12), (-9, -1)], front=[(4, 12), (10, 16), (13, 14), (19, 3), (19, -1), (5, -1)], far='hind', along=-4, set=(-2, 1)),
    knee=dict(hind=[(-10, -1), (-10, 27), (-1, 27), (1, 13), (3, 2), (3, -1)], front=[(6, 5), (6, 14), (10, 23), (14, 25), (18, 24), (18, 5)], far='front', along=-2, set=(5, 0)),
    heel=dict(hind=[(-11, -1), (-11, 18), (-1, 19), (0, 12), (1, -1)], front=[(4, 12), (10, 17), (13, 14), (20, 11), (20, 1), (8, 1)], far='front', along=-3, set=(-1, 1)),
)
# the far foot of two steps is painted as light as a near one
BARE = dict(light='skin_mid', skin='skin_mid', skin_mid='skin_shade', hide='hide_shade')
# his front foot as it comes down heel first: dark cloth to the ankle, the sandal's toes up, its sole one brown edge
STRIKING = '''
..ssssb......
...sssb......
...ssbb..oo..
...hhao.ooooo
..ooaooohooma
..oohooohmaa.
..mooohmaa...
...aaaaa.....
'''
SHOE = dict(s='breech_light', b='breech', o='skin', m='skin_mid', h='hide', a='hide_shade')


def set_off(layer, corners, by, still=17, foot=5):
    """A leg bent from the hem of the apron down, so its foot stands `by` pixels over."""
    where = STAGE.area(*corners) & (STAGE.spots()[1] < still)
    leg = STAGE.leaning(STAGE.cut(layer, where), still, foot, by)

    return stacked(STAGE.without(layer, where), (leg, False))


def striking(layer, near):
    """The painted foot, a wedge on its point, for a drawn one."""
    foot = STAGE.painted(STRIKING, 7, 9, SHOE)
    layer = STAGE.without(layer, STAGE.box(6, -1, 22, 10))

    return stacked(foot if near else swapped(foot, STAGE.inks, BARE), (layer, False))


def legs(step, near, drift):
    """A step's legs and apron under the belt, `near` naming the leg on our side: 'hind' or 'front'. The apron's fold
    lies `drift` ahead."""
    table = STEPS[step]
    layer = STAGE.cut(pose(step), STAGE.box(-24, -2, 24, 28))
    for name in ('hind', 'front'):
        was_far, is_far = name == table['far'], name != near
        if was_far != is_far:
            layer = swapped(layer, STAGE.inks, FAR if is_far else NEAR, STAGE.area(*table[name]))

    for name, by in zip(('hind', 'front'), table['set']):
        layer = set_off(layer, table[name], by)

    if table['far'] == 'front' and near == 'hind':
        layer = swapped(layer, STAGE.inks, BARE, STAGE.box(3, -1, 20, 14))

    if step == 'heel':
        layer = striking(layer, near == 'front')

    return girded(moved(layer, table['along'], 0), step, near == 'hind', drift)


def near_fist(along, up):
    """His near fist where it holds the saw on guard, without the wrist that holds it up there."""
    _, _, fist, _ = standing()

    return moved(STAGE.without(fist, STAGE.box(8, 31, 14, 34)), along, up)


def step(name, near, up, lean, turn, draw, degrees, bend, straw, swing, kind, nod):
    """A step: chest, head and saw ride `up` on the legs and `lean` with them. His near shoulder is `turn` ahead and the
    far one as much behind; the saw is drawn `draw` ahead and hangs at `degrees`; the far elbow gives by `bend`. The hat
    is `straw` off its place, along, up and at its foot, the hammer's handle `swing`, and his head `nod`."""
    hold = (8 + lean + draw, 28 + up)
    far = on_saw(hold, degrees, 8)

    return stacked(
        swinging_hat(3 + lean + straw[0], 1 + up + straw[1], straw[2]), far_arm((6.5 + lean - turn, 40 + up), far, bend),
        legs(name, near, draw), chest(lean, up), hammer(swing), near_arm(lean, turn, draw, up), scarf(1 + lean, 1 + up),
        saw(STAGE, hold, degrees, 13, 6), near_fist(lean + draw, up), (far_fist(far), False),
        head(1 + lean + nod[0], 1 + up + nod[1], kind=kind),
    )


# a frame a line, as `step` takes them. Over the near leg's step that shoulder is back and the saw's end rides high, over
# the far leg's it is ahead and the end hangs low, his head down after it; within each it dips a frame after he has sunk
STRIDE = (
    ('wide', 'front', 0, 0, -1, 0, -22, 0, (0, 1, 0), 0, 'rest', (0, 0)),
    ('trail', 'front', -2, 1, -1, -1, -20, 0, (-1, 1, -1), 1, 'up', (0, 0)),
    ('knee', 'hind', 0, 0, 0, -1, -24, 0, (1, -2, -1), 1, 'rest', (0, 0)),
    ('heel', 'hind', 1, 0, 1, 0, -25, 0, (0, -1, 0), 0, 'down', (0, 0)),
    ('wide', 'hind', 0, 0, 1, 1, -25, 1, (0, 1, 1), -1, 'rest', (0, 0)),
    ('trail', 'hind', -2, 0, 1, 1, -25, 1, (0, 1, 1), -2, 'up', (1, 0)),
    ('knee', 'front', 0, 0, 0, 1, -29, 0, (0, -2, 1), -2, 'up', (1, -1)),
    ('heel', 'front', 1, 0, -1, 0, -27, 0, (0, -1, 0), -1, 'down', (0, 0)),
)


def stride():
    return [step(*frame) for frame in STRIDE]
