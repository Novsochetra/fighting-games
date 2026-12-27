"""The rest house at the end of the Garuda Court, the last door of the mission (`props/doors/preah-khan-painted` and the same turned
round, `-out`), out of the sheet `court-parts`; and the lit room behind its doorway (`court/rest-room`), out of `court-scene`.

    ~/flux3-env/bin/python pk_court_painted_house.py
"""
import numpy as np

from pk_court_painted_cut import of_the_scene, off_the_sheet, screen
from pk_court_painted_save import kept
from pk_court_painted_soft import boxed
from pk_hall_painted_boxes import GOLD, rimmed
from pk_hall_painted_roof_stones import JOINT
from pk_sheet import OUT as GAME
from pk_sheet import onto, palette_of, picture_of
from pk_wall_painted_cut import LUMA, flip, lay_on
from pk_wall_painted_save import written

HOUSE = (220, 8, 332, 122)
# its stones from joint to joint, a later one over an earlier: the wall in the shade first, the window, then the porch
WALL = ((290, 37, 332, 44, 'sand', 8), (290, 44, 332, 51, 'umber'), (290, 50, 332, 54, 'carved-brown'), (298, 53, 332, 60, 'brown'),
        (297, 60, 304, 77, 'umber'), (297, 76, 304, 93, 'brown'), (325, 60, 332, 70, 'umber'), (325, 70, 332, 93, 'brown'),
        (298, 92, 321, 103, 'umber'), (321, 92, 332, 103, 'brown'), (289, 53, 300, 88, 'carved-umber'),
        (290, 88, 304, 103, 'carved-umber'), (303, 59, 327, 93, 'carved-sand', 7))
PORCH = ((226, 8, 293, 42, 'carved-sand'), (225, 42, 297, 50, 'carved-sand'), (227, 50, 250, 59, 'carved-sand'),
         (274, 50, 294, 59, 'carved-sand'), (248, 50, 275, 56, 'umber'), (230, 59, 246, 88, 'sand'), (244, 59, 249, 103, 'umber'),
         (274, 59, 290, 88, 'sand'), (227, 88, 249, 103, 'carved-sand'), (272, 88, 293, 103, 'carved-sand'))
FOOT = ((225, 103, 332, 109, 'carved-sand'), (303, 109, 325, 122, 'honey'), (325, 109, 332, 122, 'brown'))
# the two steps before the doorway, as wide as the porch: the sheet's own, whose left end is the right one too, turned over, and
# between them a slab of the sheet's plinth. Each step: its first row, its own box, how much of that is its end, the slab, and
# past which column it ends, where a joint is; the evening is on the left end alone
STEPS = ((109, (222, 109, 252, 116), 12, (106, 168, 146, 175), 303), (116, (220, 116, 249, 122), 16, (66, 168, 106, 174), 304))
RIM = 2
# the wall goes on for so many columns past the sheet's last, which are its last ones turned over
MORE = 4
# its light is behind it: so many half tones less
DIMMER = -0.5
# this side of its middle the evening is on its edges; a door is drawn two pixels to one of the world's
SUNNY, DOUBLE = 60, 2
DOORS = GAME.parents[1] / 'sprites/props/doors'
# the room: its box in the scene, the screen's place of it, and how much of its light is left: the house is empty, but its
# lamp burns
ROOM, ROOM_AT = (292, 105, 323, 156), (295, 108)
DIM, FLAME = (0.66, 0.84, 1.0), (170, 235)
# the lamp's flame in that box, and what of it is on the move: turned over, and its tip blown a pixel aside
LAMP, TIP = (22, 8, 29, 15), 4


def step(own, end, slab, past):
    """A step from the sheet's own left end to the same turned over."""
    left, right = [boxed(off_the_sheet(box), ((*box, 'carved-honey'),), box[:2], 0.5, dull=1) for box in (own, slab)]
    wide, whole = past - own[0], left.shape[1]
    on = np.zeros((left.shape[0], wide, 4))
    lay_on(on, right, whole, 0)
    lay_on(on, flip(left[:, RIM:end]), wide - end + RIM - 1, 0)
    on[:, wide - 1] = (*JOINT[0], 255)

    return lay_on(on, left, 0, 0)


def house():
    piece = off_the_sheet(HOUSE)
    done = boxed(piece, (*WALL, *PORCH, *FOOT), HOUSE[:2], DIMMER)
    for row, own, end, slab, past in STEPS:
        lay_on(done, step(own, end, slab, past), own[0] - HOUSE[0], row - HOUSE[1])
    unlit = np.zeros(done.shape[:2], bool)
    unlit[:, SUNNY:] = True
    done = rimmed(done, False, GOLD, unless=unlit)

    return np.concatenate([done, flip(done[:, -MORE:])], 1)


def saved(name, piece):
    done = onto(piece, palette_of([piece], 60))
    written(picture_of(np.kron(done, np.ones((DOUBLE, DOUBLE, 1)))), DOORS / f'{name}.png')
    print(name, done.shape[1] * DOUBLE, 'x', done.shape[0] * DOUBLE)


def rooms():
    """The same room with its flame in three states."""
    piece = of_the_scene(ROOM)
    share = np.clip((piece[..., :3] @ LUMA * 1.6 - FLAME[0]) / (FLAME[1] - FLAME[0]), 0, 1)[..., None]
    piece[..., :3] *= np.array(DIM) * (1 - share) + share
    left, top, past, foot = LAMP
    flame = piece[top:foot, left:past].copy()
    blown = flame.copy()
    blown[:TIP] = np.roll(flame[:TIP], 1, 1)
    out = []
    for state in (flame, flip(flame), blown):
        piece[top:foot, left:past] = state
        out.append(lay_on(screen(), piece, *ROOM_AT))

    return out


if __name__ == '__main__':
    saved('preah-khan-painted', house())
    saved('preah-khan-painted-out', flip(house()))
    states = rooms()
    for beat, state in enumerate(states):
        kept(f'rest-room-{beat}', state, 32, states)
