"""Lays zone 1, the Stilt Village, in Pixelize Scenes. `python zone-1-village.py [the scene's number to lay it again]`"""
import sys

from ts_lay import Zone, lay

# name of the picture, left edge, row its foot stands on
STANDING = [
    ('lookout', 482, 194), ('house', 180, 197), ('pier-broken', 112, 191), ('pier', 438, 188), ('tree', 908, 187),
    ('post', 880, 199), ('post turned', 1212, 194), ('bridge', 1082, 191), ('smoke-house', 1250, 190),
]
ON_TOP = [
    ('reeds', -8, 161), ('jar-small', 54, 153), ('hen', 78, 137), ('lantern', 100, 137),
    ('dog', 322, 113), ('basket', 456, 152), ('cormorant', 532, 152),
    ('egret', 1052, 169), ('jar', 1562, 145), ('reeds', 1594, 129),
]
FLOATING = [
    ('boat', 192, 202), ('net', 352, 189), ('boat-red', 320, 203), ('egret-drinks', 150, 204), ('reeds-low', 78, 204),
    ('duck', 462, 202), ('duck-brown', 488, 204), ('raft', 572, 205), ('trap-round', 690, 175), ('boat-covered', 742, 204),
    ('reeds-low', 958, 206), ('reeds-low turned', 1082, 205), ('duck', 1172, 200), ('egret-drinks turned', 1200, 205),
    ('boat turned', 1340, 204), ('reeds-low', 1536, 205),
]
IN_FRONT = [('hyacinth', 4, 215), ('lotus', 392, 217), ('hyacinth turned', 700, 216), ('lotus turned', 1120, 217),
            ('hyacinth', 1480, 216)]
HERO = [(40, 160), (110, 136), (146, 153), (230, 112), (262, 184), (364, 185), (500, 152), (630, 174), (840, 156),
        (960, 108), (1016, 160), (1164, 167), (1330, 152), (1440, 78), (1600, 128)]

if __name__ == '__main__':
    lay(Zone(
        name='Zone 1, Stilt Village (design)', art='village', lake='ts_village_lake.py', wide=1632,
        colour_set='Tonle Sap zone 1 near', middle_speed=0.3, middle_row=110,
        standing=STANDING, on_top=ON_TOP, floating=FLOATING, in_front=IN_FRONT, hero=HERO,
    ), sys.argv[1:])
