"""Where each of the Prow Bearer's poses lies in ChatGPT's paintings (../chatgpt/rework/p-*.png): its
box, how many of the painting's pixels make one of the sheet's, the spot he stands on, and his eyes.

The spot is a little behind his hips, the same from pose to pose by the foot that stays planted.
"""
from np_prow_cut import Pose

# the painting's pixels to one of the sheet's: his head and his board have one size in every picture
IDLE, WALK, SWING, STRIKE, RUSH, CHARGE, FALL, GUARD = 7.0, 6.47, 4.56, 6.72, 4.32, 6.0, 4.26, 5.4
# he grew a little on the painter's way through the leap
LEAPS, LANDS = 6.6, 7.2
BARE, BLOWS, STEPS, SITS, UP, THINGS, HALVES = 5.13, 4.73, 5.75, 7.0, 5.1, 5.25, 7.4
# what brings the second painting of his charge back to the colours of the first, `p-rush-b`
DIMMER = (0.93, 0.95, 0.9)
# and that of his leap to those of his walk: there his paddle was painted a cold grey
WARMER = (1, 0.95, 0.85)
# from the heel of his planted hind foot to the spot, in the sheet's pixels
HEEL = 12.6


def spread(picture, step, poses, floor=None):
    """Poses side by side in one picture: the box's left and right, the spot, the eyes."""
    return [Pose(picture, (left, 0, right, 1024), step, (spot, floor), tuple(eyes)) for left, right, spot, *eyes in poses]


def walked(eyes):
    """Two rows of four in quarters of 384 by 512, his hips and his board at one place in each."""
    return [Pose('p-walk-c', (384 * column, 512 * row, 384 * (column + 1), 512 * (row + 1)), WALK,
                 (384 * column + 130, 512 * row + 493), ((384 * column + x, 512 * row + y),))
            for row in range(2) for column, (x, y) in enumerate(eyes)]


def charged(places):
    """Two rows of three in squares of 512, the hand on his board at one place in each: which square, his eye."""
    return [Pose('p-rush-b-2' if raised else 'p-rush-b',
                 (512 * column, 512 * row, 512 * (column + 1), 512 * (row + 1)), CHARGE,
                 (512 * column + 224, 512 * row + 464), (eye,), light=DIMMER if raised else (1, 1, 1))
            for column, row, eye, raised in places]


def by_heel(picture, step, poses, floor=None):
    return spread(picture, step, [(left, right, heel + HEEL * step, *eyes) for left, right, heel, *eyes in poses], floor)


def named(names, poses):
    return dict(zip(names.split(), poses, strict=True))


POSES = {
    **named('idle1 idle2 idle3', by_heel('p-idle-c', IDLE, [
        (0, 500, 104, (280, 390)), (500, 990, 592, (767, 372)), (990, 1536, 1080, (1254.7, 358.3))])),
    **named('walk1 walk2 walk3 walk4 walk5 walk6 walk7 walk8', walked([(215.7, 133.5), (215.7, 133.5), (213.2, 111), (213.7, 124)])),
    **named('aside windup highest blow after back', by_heel('p-swing', SWING, [
        (0, 244, 22, (133.5, 402.5)), (244, 484, 278), (484, 703, 500), (703, 1072, 704, (888.5, 423)),
        (984, 1284, 995, (1163.5, 425)), (1284, 1536, 1300, (1409, 402.5))])),
    **named('upright over low', by_heel('p-swing-b', STRIKE, [
        (0, 440, 85, (263.5, 398)), (440, 920, 482, (736, 415.5)), (920, 1536, 935, (1267, 452))], floor=783)),
    **named('crouch lean run1 run2 run3 skid', spread('p-rush', RUSH, [
        (0, 219, 78, (135, 446)), (219, 469, 274, (393, 429)), (469, 756, 579, (658, 437)),
        (756, 1021, 844, (923, 427)), (1021, 1279, 1102, (1182, 415)), (1279, 1536, 1374, (1357, 430))])),
    # man and board lean into the run. Where he lifts the board the first painting made it shorter: those are of
    # the second
    **named('digs strides drives bounds passes', charged([
        (0, 0, (339.6, 171.7), False), (1, 0, (843.5, 171), True), (2, 0, (1355, 170), False),
        (0, 1, (331, 683), True), (2, 1, (1356.5, 678), True)])),
    # his paddle lies nearer to us than his knee
    **named('kneel heave', spread('p-up', UP, [(377, 690, 505, (549, 509)), (668, 950, 765, (855, 483))], floor=689)),
    **named('rise planted', spread('p-up', UP, [(950, 1236, 1050, (1132, 430)), (1236, 1536, 1344, (1393, 398))])),
    **named('braced front leap land', spread('p-guard', GUARD, [
        (290, 540, 362, (460, 416)), (540, 760, 640, (648, 389), (663, 389)),
        (984, 1236, 1085, (1124, 357)), (1236, 1536, 1330, (1402, 422))])),
    # in the air he has the row his feet would stand on: his hips go on their way as he tucks them up
    'pushes': Pose('p-hop', (0, 300, 520, 860), LEAPS, (186, None), ((316, 452),), light=WARMER),
    'flies': Pose('p-hop', (515, 180, 1034, 720), LEAPS, (656, 690), ((790, 326),), light=WARMER),
    'lands': Pose('p-hop', (1005, 300, 1536, 860), LANDS, (1186, None), ((1314, 477),), light=WARMER),
    **named('burst empty', by_heel('p-bare-a', FALL, [(0, 214, 41, (102, 379)), (214, 430, 250, (337, 391))])),
    **named('thrown flying shoulders lying', spread('p-bare-a', FALL, [
        (436, 658, 548, (507, 369)), (655, 918, 790, (716, 428)), (916, 1190, 1036, (964, 531)), (1195, 1536, 1356, (1250, 532))])),
    **named('knee stride1 stride2 strike', spread('p-bare-b', BARE, [
        (0, 310, 120, (178, 441)), (574, 850, 690, (731, 386)),
        (840, 1134, 980, (1020, 386)), (1100, 1536, 1220, (1310, 410))])),
    **named('pass1 pass2 knee2', spread('p-bare-walk', STEPS, [
        (100, 380, 200, (240, 367)), (840, 1110, 932, (972, 370)), (1170, 1490, 1296, (1338, 387))])),
    **named('bareAside bareHigh bareOver bareLow bareStruck', by_heel('p-bare-c', BLOWS, [
        (0, 250, 20, (174, 424)), (250, 450, 282, (387, 402)), (450, 716, 460, (632, 424)),
        (672, 1000, 681, (908, 467)), (1000, 1250, 1055)])),
    **named('bareLeap', spread('p-bare-c', BLOWS, [(1250, 1536, 1360, (1390, 374))])),
    **named('breath1 breath2 breath3', by_heel('p-bare-d', STEPS, [
        (60, 400, 96, (241, 393)), (430, 770, 466, (613, 377)), (800, 1130, 832, (976, 358))])),
    **named('bareLand', spread('p-bare-d', STEPS, [(1180, 1480, 1320, (1327, 358))])),
    **named('sit1 sit2 sit3', spread('p-sit', SITS, [
        (40, 500, 280, (169, 450)), (560, 960, 770, (742, 384)), (1050, 1450, 1235, (1362, 414))], floor=645)),
}


def alone(picture, step, boxes):
    """The board and the paddle by themselves: each stands on its middle."""
    return {name: Pose(picture, box, step, ((box[0] + box[2]) / 2, None)) for name, box in boxes.items()}


# the board he carries: the third of his walk, where nothing of him is before it
POSES['stands'] = Pose('p-walk-c', (768 + 243, 0, 1152, 512), WALK, (768 + 301, None))
POSES |= alone('p-board', THINGS, {
    'cracked': (524, 0, 634, 380), 'split': (896, 0, 1016, 380), 'bareback': (150, 396, 260, 750),
    'oar': (176, 768, 238, 1014), 'oarLies': (438, 850, 716, 914), 'oarSlants': (838, 784, 1052, 998)})
# the board on its own, one by one in rows: whole, then as worn as it may be; its length is the same in each
for stage, top, foot in (('', 0, 345), ('cracked', 345, 686), ('split', 686, 1024)):
    for view, left, right, step in (('whole', 140, 270, 4.72), ('slants', 420, 710, 5.3), ('leans', 776, 1130, 4.9),
                                    ('lies', 1168, 1530, 4.85)):
        POSES |= alone('p-board-c', step, {f'{stage}{view.title() if stage else view}': (left, top, right, foot)})

POSES |= alone('p-board-b', HALVES, {
    'upper1': (78, 386, 322, 646), 'upper2': (420, 466, 738, 580), 'upper3': (838, 422, 1108, 642), 'upper4': (1174, 474, 1500, 576),
    'lower1': (72, 720, 308, 990), 'lower3': (830, 702, 1060, 992), 'lower4': (1180, 798, 1500, 902)})

# poses the painter gave the same feet: their cells begin at the same place under him
BEATS = dict.fromkeys(('idle1', 'idle2', 'idle3'), ('idle1', 'idle2', 'idle3'))
