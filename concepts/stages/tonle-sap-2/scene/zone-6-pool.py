"""Lays zone 6, The Crash Pool, in Pixelize Scenes. `python zone-6-pool.py [the scene's number to lay it again]`"""
import sys

from ts_lay import Zone, lay

# name of the picture, left edge, row its foot stands on
STANDING = []
ON_TOP = [
    ('lamp', 14, 161), ('lamp-light', 51, 96), ('heap', 60, 161), ('reeds', 130, 177), ('ledge-left', 336, 177),
    ('reeds-low', 380, 177), ('reeds-low', 548, 177), ('way-out', 950, 189), ('way-out-lamp', 997, 88),
]
FLOATING = [
    ('dock', 602, 217), ('dock-lamp-left', 653, 165), ('fin', 196, 206), ('boat', 418, 213),
    ('short-ledge-left', 578, 177), ('short-ledge-right', 856, 177),
]
IN_FRONT = []
HERO = [(100, 159), (160, 175), (250, 182), (350, 175), (430, 126), (500, 191), (640, 175), (1000, 175)]

if __name__ == '__main__':
    lay(Zone(
        name='Zone 6, The Crash Pool (design)', art='pool', lake='ts_pool_lake.py', wide=1088,
        colour_set='Tonle Sap zone 6 near', middle_row=24, middle_speed=0.2, far_repeated=True,
        standing=STANDING, on_top=ON_TOP, floating=FLOATING, in_front=IN_FRONT, hero=HERO,
        water_rows=(184, 198), looks=[0, 192, 384, 576, 704], guides=[('art/king/rest.png', 680, 177)],
    ), sys.argv[1:])
