"""Lays zone 5, The Wreck, in Pixelize Scenes. `python zone-5-wreck.py [the scene's number to lay it again]`"""
import sys

from ts_lay import Zone, lay

# name of the picture, left edge, row its foot stands on
STANDING = []
ON_TOP = [
    ('ring', 4, 161), ('mushrooms', -14, 161), ('rib-steps turned', 88, 177), ('root', 156, 66), ('pod', 214, 105),
    ('cables-long', 300, 72), ('bat-1', 238, 48), ('bat-2', 249, 47), ('machine', 252, 185), ('crab', 334, 185),
    ('rib-stump', 880, 161), ('cables-short', 890, 68),
]
FLOATING = [('heart', 390, 220), ('heart-ember', 549, 98), ('block-vent', 636, 177), ('hanging-plate', 742, 176)]
IN_FRONT = []
HERO = [(40, 159), (120, 143), (200, 103), (300, 183), (470, 175), (470, 59), (690, 103), (600, 175), (780, 149), (900, 159)]

if __name__ == '__main__':
    lay(Zone(
        name='Zone 5, The Wreck (design)', art='wreck', lake='ts_wreck_lake.py', wide=960,
        colour_set='Tonle Sap zone 5 near', middle_row=None, far_repeated=True,
        standing=STANDING, on_top=ON_TOP, floating=FLOATING, in_front=IN_FRONT, hero=HERO,
        water_rows=(184, 198), looks=[0, 192, 380, 576],
    ), sys.argv[1:])
