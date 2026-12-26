"""Banteay Srei's end door turned round, brought into the hazy morning of Baray's Edge for this road's way in:
its red walls and orange carvings worn to the dyke's old laterite, its plum shade turned to brown, a little of the
lake's air over it all. Reads assets/sprites/props/doors/banteay-srei-out.png and writes
banteay-srei-out-mist.png beside it; Banteay Srei's own door stays as it is.

    PYTHONDONTWRITEBYTECODE=1 ~/flux3-env/bin/python np_entry_door.py
"""
import numpy as np
from PIL import Image

from np_art import GAME
from np_settle import settled

DOORS = GAME / 'sprites/props/doors'
LIGHT = np.array([0.3, 0.59, 0.11])
# how much of its colour the stone keeps, and what light turns red to the dyke's red-brown
KEPT, WORN = 0.66, np.array([0.96, 0.96, 0.86])
# what is darker than this is in shade, which is brown here and never plum
SHADE_UNDER, SHADE = 74, np.array([62, 49, 40])
# a lit rim keeps so much of what it stands over the stone
GLARE, OVER = 150, 0.5
AIR, HAZE = np.array([190, 182, 146]), 0.06
FEW = 0.022
# the candle in the doorway keeps its flame: its rows and columns, and how red it is
CANDLE, FLAME = (slice(187, 190), slice(213, 218)), 190


def worn(rgb):
    grey = (rgb @ LIGHT)[..., None]
    rgb = (grey + (rgb - grey) * KEPT) * WORN
    light = np.maximum((rgb @ LIGHT)[..., None], 1)
    rgb = rgb * np.where(light > GLARE, (GLARE + (light - GLARE) * OVER) / light, 1)
    share = np.clip((SHADE_UNDER - light) / SHADE_UNDER, 0, 1) * 0.55
    shaded = SHADE * light / (SHADE @ LIGHT)
    rgb = rgb * (1 - share) + shaded * share

    return rgb + (AIR - rgb) * HAZE


def main():
    door = np.asarray(Image.open(DOORS / 'banteay-srei-out.png').convert('RGBA')).copy()
    solid = door[..., 3] > 0
    kept = np.zeros_like(solid)
    kept[CANDLE] = door[CANDLE][..., 0] > FLAME
    door[..., :3] = np.where((solid & ~kept)[..., None], np.clip(worn(door[..., :3].astype(float)), 0, 255).round(), door[..., :3])
    out = settled(Image.fromarray(door), FEW)
    out.save(DOORS / 'banteay-srei-out-mist.png', optimize=True)
    print(out.size, len(out.getcolors(1 << 24)), 'colours')


if __name__ == '__main__':
    main()
