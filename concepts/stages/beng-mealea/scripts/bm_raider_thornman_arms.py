"""The Thorn Bearer's near arm, for the poses where the painter's is a loaf without an elbow: a padded sleeve bent
round its bones, seams run round it, gathered at the wrist. And the seams again on the painter's own sleeves, which
are thinner than a pixel once he is shrunk."""
import numpy as np

from bm_raider_inks import CLEAR
from bm_raider_limbs import nearest_bone
from bm_raider_thornman_cloth import STAGE, count_beside
from bm_raider_thornman_gear import HANDS
from bm_raider_thornman_heads import KEY

# how far apart the sleeve's seams are, and how far the middle of each bows out to the hand
SEAMS, BOW = 4, 1.6
# half the sleeve's width at the shoulder, at the elbow and at the wrist
WIDTHS = 5, 4.2, 2.7
# they mostly hang down from the armhole: more of the light lies along the top of them than of a leg
ABOVE = (-0.35, 0.94)
# a seam is a step darker than the padding it runs over
STITCH = dict(cream='cream_shade', skin_light='cream_shade', cream_shade='breech_light')
# the seams of the painter's sleeves, each from edge to edge, where they are in his picture before it is turned
PAINTED = dict(
    stance=(((3, 50), (0, 45), (0, 38)), ((7, 48), (5, 43), (5, 37)), ((10, 46), (10, 41), (9, 36)), ((13, 46), (14, 41), (13, 36))),
    drawn=(((-7, 42), (-1, 40), (4, 43)), ((-6, 37), (0, 35), (5, 40)), ((0, 31), (4, 35), (6, 40)), ((7, 31), (8, 35), (8, 40))),
    shove=(((9, 46), (9, 41), (7, 34)), ((14, 45), (15, 40), (13, 33)), ((19, 44), (20, 39), (19, 33)), ((24, 44), (25, 39), (24, 33))),
    thrown=(
        ((-15, 35), (-17, 29), (-14, 23)), ((-19, 36), (-21, 30), (-19, 23)), ((-23, 36), (-25, 31), (-24, 25)),
        ((-5, 42), (-1, 39), (1, 34)), ((-1, 45), (3, 42), (5, 37)),
    ),
    lying=(((-22, 14), (-20, 8), (-23, 0)), ((-17, 12), (-15, 6), (-18, -1)), ((-13, 10), (-11, 5), (-14, 0))),
    overhead=(
        ((-13, 36), (-10, 38), (-6, 38)), ((-15, 41), (-11, 43), (-7, 42)), ((-15, 46), (-11, 47), (-7, 46)),
        ((11, 38), (13, 40), (16, 39)), ((11, 43), (13, 44), (17, 43)), ((11, 47), (14, 48), (17, 47)),
    ),
)


def stitched(layer, *seams):
    """Seams drawn over a sleeve, each through the places it is told by, only where there is sleeve. The specks the
    painter's own have shrunk to go first."""
    ink = STAGE.inks.at
    speck = np.isin(layer, [ink[name] for name in ('cream_shade', 'skin_light', 'brown')]) & (count_beside(layer == ink['cream']) >= 6)
    layer = np.where(speck, ink['cream'], layer)
    out = layer.copy()
    for seam in seams:
        line = STAGE.stroke(*(tuple(int(np.floor(place)) for place in spot) for spot in seam))
        for old, new in STITCH.items():
            out[line & (layer == ink[old])] = ink[new]

    return out


def seams_round(start, end, widths, first):
    """The seams of one length of the sleeve, the `first` so far along it."""
    long = np.hypot(*np.subtract(end, start))
    way = np.subtract(end, start) / long
    side = np.array([-way[1], way[0]])
    for along in np.arange(first, long - 1, SEAMS):
        middle, wide = np.add(start, way * along), widths[0] + (widths[1] - widths[0]) * along / long
        yield middle + side * wide, middle + side * wide / 2 + way * BOW, middle - side * wide / 2 + way * BOW, middle - side * wide


def sleeve(shoulder, elbow, wrist, widths=WIDTHS):
    """One padded arm from the armhole to the wrist, unbroken where it bends: lit along its upper edge, a fold run in from
    the crook of its elbow, its cuff gathered in a dark line."""
    out, side, _ = nearest_bone(STAGE.spots(), (shoulder, elbow, wrist), widths)
    lit = np.clip(out, 0, 1) * (side[0] * ABOVE[0] + side[1] * ABOVE[1])
    tone = np.where(lit > 0.12, 0, np.where(lit > -0.4, 1, 2))
    inks = np.array([STAGE.inks.at[name] for name in ('cream', 'skin_light', 'cream_shade')])
    layer = np.where(out <= 1, inks[tone], CLEAR)

    upper, fore = widths[:2], widths[1:]
    layer = stitched(layer, *seams_round(shoulder, elbow, upper, 0), *seams_round(elbow, wrist, fore, 5))

    return gathered(crooked(layer, shoulder, elbow, wrist, widths[1]), elbow, wrist)


def crooked(layer, shoulder, elbow, wrist, wide):
    """The fold in the crook of an elbow, from its inside half way through the padding."""
    ways = [np.subtract(end, elbow) / np.hypot(*np.subtract(end, elbow)) for end in (shoulder, wrist)]
    inward = np.add(*ways) / max(np.hypot(*np.add(*ways)), 0.01)
    fold = STAGE.stroke(*(tuple(np.floor(np.add(elbow, inward * wide * part)).astype(int)) for part in (0.1, 1.5)))

    return np.where(fold & (layer != CLEAR), STAGE.inks.at['brown'], layer)


def gathered(layer, elbow, wrist):
    """The forearm cut square at the wrist, a dark line of cuff round its end."""
    x, y = STAGE.spots()
    way = np.subtract(wrist, elbow) / np.hypot(*np.subtract(wrist, elbow))
    beyond = (x - wrist[0]) * way[0] + (y - wrist[1]) * way[1]
    near = np.hypot(x - wrist[0], y - wrist[1]) < 5

    return np.where(near & (beyond > 0), CLEAR, np.where(near & (layer != CLEAR) & (beyond > -1.3), STAGE.inks.at['brown'], layer))


def open_hand(wrist, way):
    """An empty hand spread open at the end of an arm, `way` it points in degrees: no bigger than his fists."""
    eighth = round(way / 45) - 2
    small = np.rot90(STAGE.drawing(HANDS['aslant' if eighth % 2 else 'up'], KEY), (eighth + eighth % 2) // 2 if not eighth % 2 else (eighth - 1) // 2)
    turn = np.radians(45 * (eighth + 2))
    middle = np.add(wrist, 3.2 * np.array([np.cos(turn), np.sin(turn)]))

    return STAGE.placed(small, round(middle[0] - small.shape[1] / 2), round(middle[1] + small.shape[0] / 2) - 1)
