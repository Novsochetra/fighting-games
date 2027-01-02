"""Lays the first shown screen of zone 1 in Pixelize Scenes: `python screen-1.py <folder with px.py and hero.png> <scene number>`"""
import re
import sys
from pathlib import Path

from PIL import Image

SCRATCH, SCENE = sys.argv[1], int(sys.argv[2])
sys.path.insert(0, SCRATCH)
from px import call  # noqa: E402

ART = Path(__file__).resolve().parents[1] / 'art/trail'
SHOWN = Path(__file__).resolve().parents[1] / 'shown'
COLOURS = 'Phnom Kulen zone 1 ground'
# picture, left edge, row its foot stands on, name, more
BEHIND = [
    ('mist-pale-tree', 72, 196, 'Mist tree', {'speed': 0.3}), ('mist-lychee', 318, 176, 'Mist lychee', {'speed': 0.3}),
    ('lychee', -40, 160, 'Lychee tree', {}), ('rock', 110, 180, 'Hanging rock', {}),
]
ON_TOP = [
    ('fern', -10, 146, 'Fern', {}), ('fern-low', 124, 177, 'Low fern', {}), ('fern-small', 364, 177, 'Small fern', {'mirrored': True}),
    ('mushrooms', 94, 201, 'Mushrooms', {}), ('basket', 20, 146, 'Basket of lychees', {}),
    ('macaque-eats', 202, 42, 'Macaque', {}), ('hornbill-up', 232, 27, 'Hornbill', {}),
]
HERO = 66, 159


def laid(pieces):
    return [{'do': 'add', 'path': str(ART / f'{name}.png'), 'places': [[x, foot - Image.open(ART / f'{name}.png').height]],
             'name': words, **more} for name, x, foot, words, more in pieces]


def change(edits):
    print(call('change_scene', agent='Kulen scene', scene=SCENE, edits=edits)[0][:90])


def look():
    return call('look_at_scene', agent='Kulen scene', scene=SCENE, frame=False)


old = [int(number) for number in re.findall(r'^Layer (\d+),', look()[0], re.M)]
if old:
    change([{'do': 'remove', 'layers': old}])
far = {'do': 'add', 'path': str(ART / 'far.png'), 'cut': [0, 17, 383, 232], 'places': [[0, 0]], 'name': 'Far mountain', 'speed': 0.03}
ground = {'do': 'add', 'path': str(ART / 'screen-ground.png'), 'places': [[0, 0]], 'name': 'Ground', 'unique': True}
change([far, *laid(BEHIND), ground, *laid(ON_TOP)])
number = int(re.search(r'Layer (\d+), Ground:', look()[0]).group(1))
change([{'do': 'recolour', 'layers': [number], 'palette': COLOURS, 'free': 0}])
text, pictures = look()
print(re.findall(r'It uses.*?all|.*MORE THAN.*', text))
hero = Image.open(f'{SCRATCH}/hero.png')
change([{'do': 'add', 'path': f'{SCRATCH}/hero.png', 'name': 'Hero (for size)', 'guide': True,
         'places': [[HERO[0] - hero.width // 2, HERO[1] - hero.height + 1]]}])
print(call('export_scene', agent='Kulen scene', scene=SCENE)[0][:600])
