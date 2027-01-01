"""The old stone drain under the road: its pillars and shaded wall behind the fighters, and its row of worn slabs, the
same pixels once more, as the deck one walks on.

    dress/road-drain.png, decks/sdDrainWalk172.png

    PYTHONDONTWRITEBYTECODE=1 ~/flux3-env/bin/python road_drain.py
"""
from PIL import Image

from sd_art import MISSION, cleared, graded, save, trimmed
from sd_one_sheet import pixelized

COLOURS = 24
# from the dike's height down to just under the water's floor
TALL = 58
# the road's own rust, in the shade under the dike
TONE = {'multiply': (0.86, 0.87, 0.82), 'saturation': 0.76}
# the row of slabs, and as much of it as lies before the dike
SLABS, WALK = 13, 172

if __name__ == '__main__':
    painted = graded(trimmed(cleared(Image.open(MISSION / 'chatgpt/ground/drain-1.png'))), **TONE)
    size = round(painted.width * TALL / painted.height), TALL
    [drain] = pixelized('road-drain', [(painted, size)], COLOURS)
    save(drain, 'dress/road-drain.png')
    save(drain.crop((0, 0, WALK, SLABS)), f'decks/sdDrainWalk{WALK}.png')
    print(drain.size)
