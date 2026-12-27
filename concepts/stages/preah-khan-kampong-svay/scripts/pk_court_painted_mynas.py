"""One of the three mynas on the cornice of the Garuda Court looks the other way (`court/myna-turned-stands`, `-looks`, `-picks`): the
mission's own three pictures of a myna at rest, turned over whole.

    ~/flux3-env/bin/python pk_court_painted_mynas.py
"""
from PIL import Image, ImageOps

from pk_moat_painted_keep import MOAT

MISSION = MOAT.parent
RESTS = {'stands': 'road/myna-0', 'looks': 'wall/myna-looks', 'picks': 'wall/myna-picks'}

if __name__ == '__main__':
    for name, own in RESTS.items():
        ImageOps.mirror(Image.open(MISSION / f'{own}.png').convert('RGBA')).save(MISSION / f'court/myna-turned-{name}.png')
