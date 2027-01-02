"""Lays one zone in Pixelize Scenes: far side, what stands in the water, the water, the ground, what floats, what is in front."""
import re
import subprocess
import sys
import tempfile
from dataclasses import dataclass, field
from pathlib import Path

from PIL import Image

from pixelize_call import call

HERO = Path(__file__).with_name('hero.png')
HERE = Path(__file__).resolve().parents[1]
FOLDER = 'Tonle Sap'
SCREEN = 384, 216
MADE = tempfile.mkdtemp()


@dataclass
class Zone:
    name: str
    art: str
    lake: str
    wide: int
    colour_set: str
    standing: list
    on_top: list
    floating: list
    in_front: list
    hero: list
    has_ground: bool = True
    # a far side that is one screen wide comes again beside itself
    far_repeated: bool = False
    middle_speed: float = 0.3
    middle_row: int | None = None
    water_rows: tuple = (183, 198)
    looks: list = field(default_factory=list)
    # shown for its size only, like the hero: path of a picture, left edge, row its foot stands on
    guides: list = field(default_factory=list)

    def path(self, name):
        return str(HERE / f'art/{self.art}/{name}.png')


def laid(zone, pieces):
    edits = []
    for name, x, foot in pieces:
        name, _, turned = name.partition(' ')
        picture = Image.open(zone.path(name))
        edits.append({'do': 'add', 'path': zone.path(name), 'places': [[x, foot - picture.height]],
                      'name': name.replace('-', ' ').capitalize(), 'mirrored': bool(turned)})

    return edits


def whole(zone, name, y, words, **more):
    return {'do': 'add', 'path': zone.path(name), 'places': [[0, y]], 'name': words, **more}


def together(zone, edits, name):
    things = Image.new('RGBA', (zone.wide, SCREEN[1]))
    for edit in edits:
        (x, y), picture = edit['places'][0], Image.open(edit['path']).convert('RGBA')
        picture = picture.transpose(Image.Transpose.FLIP_LEFT_RIGHT) if edit.get('mirrored') else picture
        part = picture.crop((max(0, -x), max(0, -y), picture.width, picture.height))
        things.alpha_composite(part, (max(0, x), max(0, y)))
    things.save(f'{MADE}/{name}.png')

    return f'{MADE}/{name}.png'


def layers_of(zone):
    ground = [whole(zone, 'ground', 0, 'Ground')] if zone.has_ground else []
    standing, on_top, floating = (laid(zone, part) for part in (zone.standing, zone.on_top, zone.floating))
    paths = [together(zone, [*standing, *ground, *on_top], 'standing'), together(zone, [*ground, *floating], 'floating')]
    subprocess.run([sys.executable, zone.lake, 'water', *paths], check=True, cwd=HERE / 'scripts')
    back, front = zone.water_rows
    half_way = [] if zone.middle_row is None else [whole(
        zone, 'middle', zone.middle_row, 'Houses half way', speed=zone.middle_speed, repeated=True)]

    return [
        whole(zone, 'far', 0, 'Far lake', speed=0.03, **({'repeated': True} if zone.far_repeated else {})), *half_way, *standing,
        whole(zone, 'water-back', back, 'Near water (moves)'), *ground, *on_top, *floating,
        whole(zone, 'water-front', front, 'Water over the feet (moves)'), *laid(zone, zone.in_front),
    ]


def recolour_ground(zone, number):
    """the game shades deep ground in many steps; on the zone's colour set it stays clean pixel art"""
    layer = re.search(r'Layer (\d+), Ground:', call('look_at_scene', scene=number, frame=False)[0])
    call('change_scene', scene=number, edits=[{
        'do': 'recolour', 'layers': [int(layer.group(1))], 'palette': zone.colour_set, 'free': 0}])


def lay(zone, arguments):
    edits = layers_of(zone)
    if arguments:
        call('remove_scene', scene=int(arguments[0]))
    text, _ = call('new_scene', name=zone.name, folder=FOLDER, width=zone.wide, height=SCREEN[1],
                   frame_width=SCREEN[0], frame_height=SCREEN[1])
    number = int(re.search(r'scene (\d+)', text, re.I).group(1))
    print(number, call('change_scene', scene=number, edits=edits)[0][:60])
    if zone.has_ground:
        recolour_ground(zone, number)
    print(re.findall(r'It uses.*?all', call('look_at_scene', scene=number, frame=False)[0]))

    hero = Image.open(HERO)
    places = [[x - hero.width // 2, foot - hero.height + 1] for x, foot in zone.hero]
    call('change_scene', scene=number, edits=[
        {'do': 'add', 'path': str(HERO), 'name': 'Hero (for size)', 'guide': True, 'places': places}])
    for path, x, foot in zone.guides:
        picture = HERE / path
        call('change_scene', scene=number, edits=[{
            'do': 'add', 'path': str(picture), 'name': picture.stem.capitalize() + ' (for size)', 'guide': True,
            'places': [[x, foot - Image.open(picture).height]]}])
    for at in zone.looks or range(0, zone.wide - SCREEN[0] + 1, 192):
        _, pictures = call('look_at_scene', scene=number, scroll=at, frame=False)
        Image.open(pictures[0]).save(f'{MADE}/{zone.art}-{at}.png')
