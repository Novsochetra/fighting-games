"""What the Sawyer's walk moves above his belt: his shoulders turn against his hips, the near one ahead as the far one
goes back, so the arm hung from it is a drawing of its own over a chest that has no arm; the hat on its string and the
hammer in its loop swing after him."""
import numpy as np

from bm_raider_inks import CLEAR
from bm_raider_layers import moved
from bm_raider_limbs import limb
from bm_raider_sawyer_heads import KEY
from bm_raider_sawyer_parts import STAGE, hat

INKS = KEY | dict(u='rust', x='breech', e='steel', E='steel_shade')
# the chest he stands ready with, its vest whole under the arm: more of the bib shows as that shoulder goes back
CHEST = '''
...ddd..........
...ddddbrnurxu..
...kddddbkrrnru.
.ddddddddbxrnkkd
duuuuddddbuuukku
duuuuudduktkkkku
duuuuuunkmtbbbbk
uuuuuuunkmhbbbnk
uuuuuuunbbbbbbnk
uuuuuuunhbbbbbbk
nuuuuuunhhhbbhnk
nnuuuunnhnhbbbnk
nnuuuunnhnnbbbnk
nnnnuunnnnnnnnn.
nnnnnnnnnnknnnk.
.knnnnnnnnnknnk.
.kknnnnnnnnnkk..
..kkkkkkkkkkkk..
...kkkkkkkkkk...
...kkkkkkkkkk...
'''
# the near arm he stands ready with, from the shoulder to the wrist on the stick
ARM = '''
dmoooo............
.ooooo............
moolloo...........
ddollom...........
ddmlomm...........
.moooooo..........
.mooooom..........
.dooooom..........
.ddmoold..........
..mmoool..........
...modoolo........
...dodmmoo........
...ddoooooo.......
....dddooooo......
.....ddddooooooo..
........mmmoooooo.
...........doooooo
'''
# the rows its shoulder turns in and those that go with its fist
SHOULDER, WRIST = 41, 31
HAMMER = '''
.eEb...
EbeeeE.
Ebbbbes
.ssbbes
..kbhk.
.bh....
.bh....
.bh....
.bh....
.bh....
bh.....
bh.....
hh.....
'''


def chest(along, up):
    return STAGE.painted(CHEST, -9 + along, 47 + up, INKS)


def near_arm(along, turn, draw, up):
    """His near arm, its shoulder `turn` pixels ahead of his chest's own and its fist `draw` ahead."""
    bent = STAGE.leaning(STAGE.painted(ARM, -9, 44, INKS), WRIST, SHOULDER, turn - draw)

    return moved(bent, along + draw, up)


def far_arm(shoulder, fist, bend):
    """His far arm out from behind his chest to the saw: a round shoulder in the shade of his krama, an elbow `bend`
    pixels further forward, and a forearm that narrows to the wrist. The light comes past his chest on its upper side."""
    x, y = shoulder
    elbow, wrist = (x + 2.5 + bend, y - 9.5), (fist[0] - 1.5, fist[1] + 1)
    bones = (x, y), (x + 1.6 + bend / 2, y - 4), elbow, (elbow[0] + 2, elbow[1] - 2.5), wrist
    layer = limb(STAGE, bones, (3.6, 3, 2.5, 2.7, 2), ('skin_mid', 'skin_mid', 'skin_shade'), light=(-0.96, 0.28))
    ink = STAGE.inks.at
    left, low = round(elbow[0]), round(elbow[1])
    crook = STAGE.stroke((left - 1, low + 1), (left + 1, low))
    under_chin = STAGE.spots()[1] > y + 1

    return np.where((layer != CLEAR) & (crook | under_chin), ink['skin_dark'], layer)


def swinging_hat(along, up, swing):
    """The hat on its string: the foot of its brim `swing` pixels ahead of where it hangs still."""
    return STAGE.leaning(hat(along, up), 47 + up, 37 + up, swing)


def hammer(swing):
    """Its head fast in the loop of his belt, the foot of its handle swung `swing` pixels ahead."""
    return STAGE.leaning(STAGE.painted(HAMMER, -12, 31, INKS), 28, 19, swing)
