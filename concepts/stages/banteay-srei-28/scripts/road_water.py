"""The clear water of the Sugar-Palm Road: Banteay Chhmar's way of it (its bc_water*.py), in the
colours of our dawn. Water and its light are code; what lies and swims in it is painted, and until
those paintings are in, the floor and the fish are empty pictures.

    PYTHONDONTWRITEBYTECODE=1 ~/flux3-env/bin/python road_water.py
"""
import sys
from pathlib import Path

from PIL import Image

from sd_art import save

sys.path.append(str(Path(__file__).resolve().parents[2] / 'banteay-chhmar/scripts'))
import bc_water_tools as tools  # noqa: E402

# still field water under a peach sky: warm on its face, slate teal in the deep
ROAD = {
    'face': [(250, 226, 200), (196, 188, 176), (132, 166, 168)],
    'body': [(98, 142, 150), (76, 120, 132), (58, 98, 112), (44, 78, 94), (34, 62, 78)],
    'tint': [(188, 196, 184), (92, 138, 146), (48, 92, 108), (30, 64, 82)],
    'share': (0.22, 0.70),
    'rays': 0.08,
    'spark': (255, 238, 208),
}
# the moat's still green mirror, sand light on it: the tones of its painting (`chatgpt/moat/water.png`)
MOAT = {
    'face': [(224, 214, 172), (148, 171, 149), (111, 141, 122)],
    'body': [(108, 138, 121), (88, 119, 104), (74, 104, 93), (62, 92, 84), (48, 74, 68)],
    'tint': [(176, 190, 160), (98, 128, 112), (62, 92, 84), (40, 62, 57)],
    'share': (0.24, 0.72),
    'rays': 0.05,
    'spark': (238, 226, 184),
}
# the drowned hall's: deep teal, the day from its hole on it (`chatgpt/hall/water.png`)
HALL = {
    'face': [(211, 205, 182), (122, 156, 148), (91, 120, 108)],
    'body': [(79, 112, 102), (74, 104, 95), (57, 85, 78), (48, 79, 74), (42, 68, 64)],
    'tint': [(150, 176, 164), (79, 112, 102), (52, 82, 76), (36, 58, 55)],
    'share': (0.3, 0.76),
    'rays': 0.03,
    'spark': (216, 226, 200),
}
EMPTY = {'lake-floor-0': (512, 36), **{f'lake-floor-light-{i}': (512, 36) for i in range(8)},
         **{f'shoal-fish-{i}': (9, 4) for i in range(12)}}

tools.LOOKS.clear()
tools.LOOKS['road'] = ROAD
tools.LOOKS['moat'] = MOAT
tools.LOOKS['hall'] = HALL
tools.HAZE['road'] = (0.3, (226, 206, 190))
tools.HAZE['moat'] = (0.3, (214, 212, 178))
tools.HAZE['hall'] = (0.3, (160, 186, 180))
tools.PLAIN = 'road'

import bc_water  # noqa: E402
import bc_water_light  # noqa: E402
import bc_water_marks  # noqa: E402

if __name__ == '__main__':
    water = {**bc_water.looks(), **bc_water_light.build()}
    # its marks read their tint by this name
    tools.LOOKS['causeway'] = ROAD
    water.update(bc_water_marks.build())
    for name in [name for name in water if name.startswith(('flood-surge', 'rush', 'reeds'))]:
        del water[name]

    water.update({name: Image.new('RGBA', size) for name, size in EMPTY.items()})
    for name, picture in water.items():
        save(picture, f'fx/{name}.png')

    print(len(water), 'water pictures written')
