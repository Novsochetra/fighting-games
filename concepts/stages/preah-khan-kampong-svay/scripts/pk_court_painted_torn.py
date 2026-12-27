"""The great wall of the Garuda Court from its second Garuda to its torn end: the scene `court-scene` in one piece, with the two
teeth of stone in the crown of the hole and the whole stones that stand like steps under the cornice. Only between the legs, where
the scene has a block that is taken for a small man, the stones are those of the sheet's wall."""
import numpy as np

from pk_court_painted_cut import SCENE, of_the_scene, screen
from pk_court_painted_soft import boxed
from pk_wall_painted_cut import LUMA, lay_on, painting
from pk_wall_painted_stones import parts

# its box on the painting, and how far it is moved: Krut as stone, who is to close the hole, covers it best there
PART, MOVED = (129, 62, 258, 148), (-5, 0)
# lighter than this is sky, and a column and a row of it in the hole and beside the wall
AT_THE_SKY, SEEN = 118, ((186, 78), (255, 115))
# the stones from joint to joint in the painting, and the kind of each: no two in wine-red
STONES = (
    (129, 62, 258, 148, 'umber'),
    # under the cornice, and the teeth of the crown
    (146, 62, 161, 70, 'umber'), (163, 62, 190, 70, 'rust'), (190, 62, 220, 71, 'brown'), (220, 62, 234, 70, 'umber'),
    (234, 62, 244, 70, 'brown'), (168, 71, 178, 78, 'brown'), (178, 71, 189, 85, 'umber'), (191, 71, 202, 85, 'rust'),
    (202, 71, 214, 78, 'umber'),
    # at the wings
    (149, 71, 159, 83, 'rust'), (222, 70, 250, 84, 'rust'), (145, 83, 162, 97, 'brown'), (221, 84, 242, 97, 'umber'),
    (138, 98, 162, 109, 'umber'), (162, 98, 180, 109, 'brown'), (212, 98, 223, 109, 'rust'), (223, 98, 249, 109, 'brown'),
    # at the body
    (129, 109, 142, 120, 'umber'), (142, 110, 156, 120, 'rust'), (156, 110, 169, 120, 'brown'), (169, 110, 180, 120, 'umber'),
    (198, 110, 213, 120, 'brown'), (213, 110, 233, 120, 'umber'), (234, 109, 249, 119, 'brown'),
    # at the legs
    (129, 121, 142, 135, 'umber'), (142, 121, 163, 135, 'brown'), (163, 120, 179, 135, 'sand'), (199, 121, 228, 135, 'umber'),
    (228, 119, 254, 135, 'rust'), (129, 136, 155, 148, 'umber'), (155, 136, 180, 148, 'rust'), (198, 135, 220, 148, 'brown'),
    (220, 135, 241, 148, 'sand'), (241, 135, 258, 148, 'umber'),
)
# the scene's own two stumps stand before the wall, where the game's do not fill their place whole: from this column and row on the
# left one, and beside the right one a stone goes on behind it
LEFT_ONE, BESIDE, FURTHER = (142, 142), (198, 135, 220, 148), 6


def air():
    """The hole and the evening beside the wall, on the painting."""
    found = parts(painting(SCENE) @ LUMA > AT_THE_SKY)

    return np.isin(found, [found[row, column] for column, row in SEEN])


def torn(lighter, others):
    """`others`: what else stands before this wall, on the whole painting."""
    left, top = PART[:2]
    art = of_the_scene((0, 0, PART[2], PART[3]))
    art[(air() | others)[:PART[3], :PART[2]]] = 0
    column, row = LEFT_ONE
    art[row:, :column] = 0
    x0, y0, x1, y1 = BESIDE
    on = lay_on(np.zeros(art.shape), art[y0:y1, x0:x1], x0 + FURTHER, y0)
    lay_on(on, art, 0, 0)

    return lay_on(screen(), boxed(on[top:, left:], STONES, (left, top), lighter), left + MOVED[0], top + MOVED[1])


def crown():
    """The painted hole on the screen."""
    return np.roll(air(), (MOVED[1], MOVED[0]), (0, 1))
