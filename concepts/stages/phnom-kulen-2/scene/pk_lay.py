"""Lays one zone of Phnom Kulen: quickly as pictures of its screens, and then in Pixelize Scenes.

A zone is given in columns and rows of the screen, as the game's own design files are (`designOf`).
"""
import re
import subprocess
import sys
from dataclasses import dataclass, field
from pathlib import Path

import numpy as np
from PIL import Image

HERE = Path(__file__).resolve().parents[1]
REPO = HERE.parents[2]
PIXELIZE = Path.home() / 'Documents/workspace/personal/pixel-ai-engine/pixelize'
SCREEN = 384, 216
BLOCK, HALF = 16, 8
FOLDER = 'Phnom Kulen 2'


@dataclass
class Zone:
    name: str
    art: str
    wide: int
    tile_set: int
    colour_set: str
    # [column, row]: the floor from there on
    floors: list
    # [from, to, top row, foot row]: stone that hangs over the way
    blocks: list = field(default_factory=list)
    # [from, to, top row, foot row]: a passage's back wall
    backs: list = field(default_factory=list)
    # layers from far to near: [speed, [name, left edge, row its foot stands on] ...]; a name may end in " turned"
    behind: list = field(default_factory=list)
    on_top: list = field(default_factory=list)
    in_front: list = field(default_factory=list)
    hero: list = field(default_factory=list)
    far: str = 'far'
    far_speed: float = 0.028
    far_from: int = 0
    # a finished picture of water or light between what is behind and the ground: [name, row, speed]
    sheets: list = field(default_factory=list)
    # [from, to, row of its line]: clear water over the bed, here only as the game's own water will lie
    waters: list = field(default_factory=list)
    # pieces that hang, fly, swim or sit on another piece
    hangs: tuple = ()

    def path(self, name):
        return HERE / f'art/{self.art}/{name}.png'


def plan_of(zone):
    across, down = zone.wide // BLOCK, SCREEN[1] // HALF
    grid = [['.'] * across for _ in range(down)]
    ends = [*(x for x, _ in zone.floors[1:]), zone.wide]
    for (start, row), end in zip(zone.floors, ends):
        fill(grid, start, end, row, SCREEN[1])
    for start, end, top, foot in zone.blocks:
        fill(grid, start, end, top, foot)
    for start, end, top, foot in zone.backs:
        fill(grid, start, end, top, foot, 'o')

    return '\n'.join(''.join(row) for row in grid)


def fill(grid, start, end, top, foot, letter='#'):
    for y in range(top // HALF, foot // HALF):
        for x in range(max(0, start) // BLOCK, end // BLOCK):
            grid[y][x] = letter


def draw_ground(zone):
    plan, out = HERE / f'scene/{zone.art}-plan.txt', zone.path('ground')
    plan.write_text(plan_of(zone) + '\n')
    subprocess.run([PIXELIZE / '.venv/bin/python', HERE / 'scripts/pk_ground_plan.py', str(zone.tile_set), plan, out],
                   check=True, cwd=PIXELIZE, stdout=subprocess.DEVNULL)


def picture_of(zone, name):
    name, _, turned = name.partition(' ')
    picture = Image.open(zone.path(name)).convert('RGBA')

    return picture.transpose(Image.Transpose.FLIP_LEFT_RIGHT) if turned else picture


def put(screen, picture, x, y):
    if -picture.width < x < screen.width and -picture.height < y < screen.height:
        part = picture.crop((max(0, -x), max(0, -y), picture.width, picture.height))
        screen.alpha_composite(part, (max(0, x), max(0, y)))


def put_all(screen, zone, pieces, shift):
    for name, x, foot in pieces:
        picture = picture_of(zone, name)
        put(screen, picture, x - shift, foot - picture.height)


WATER, LINE, IN_BED = (38, 128, 134, 118), (196, 232, 226, 255), 7


def put_waters(screen, zone, shift):
    stone = np.asarray(picture_of(zone, 'ground'))[..., 3] > 0
    for start, end, row in zone.waters:
        body = Image.new('RGBA', (end - start, SCREEN[1] - row), WATER)
        body.paste(LINE, (0, 0, end - start, 1))
        for i in range(0, end - start, 23):
            body.paste(LINE, (i, 3 + i * 7 % 11, min(i + 5 + i % 7, end - start), 4 + i * 7 % 11))
        # over the bed's own stones, not over the rock under them
        under = np.cumsum(stone[row:, start:end], 0) > IN_BED
        pixels = np.asarray(body).copy()
        pixels[under] = 0
        put(screen, Image.fromarray(pixels), start - shift, row)


# so much of a foot may look over an edge, and so far may it stand over the stone
OVER_EDGE, OVER_STONE = 3, 1


def hanging(zone):
    """every piece whose foot has air under it: [name, its left edge, columns in the air]"""
    stone = np.asarray(picture_of(zone, 'ground'))[..., 3] > 0
    found = []
    for name, x, foot in [*(piece for speed, pieces in zone.behind if speed == 1 for piece in pieces), *zone.on_top]:
        if name.split(' ')[0] in zone.hangs:
            continue
        lowest = np.asarray(picture_of(zone, name))[-2:, :, 3].any(0)
        columns = [x + i for i in np.flatnonzero(lowest) if 0 <= x + i < zone.wide]
        air = [int(at) for at in columns if not stone[foot - 2 : foot + OVER_STONE + 1, at].any()]
        if len(air) > OVER_EDGE:
            found.append([name, x, f'{air[0]} to {air[-1]}', len(air)])

    return found


def view(zone, at, hero=None, wide=SCREEN[0]):
    screen = Image.new('RGBA', (wide, SCREEN[1]))
    put(screen, picture_of(zone, zone.far), -round(at * zone.far_speed), -zone.far_from)
    for speed, pieces in zone.behind:
        put_all(screen, zone, pieces, round(at * speed))
    put(screen, picture_of(zone, 'ground'), -at, 0)
    put_all(screen, zone, zone.on_top, at)
    put_waters(screen, zone, at)
    put_all(screen, zone, zone.in_front, at)
    for x, foot in zone.hero if hero else []:
        put(screen, hero, x - hero.width // 2 - at, foot - hero.height + 1)

    return screen


def laid(zone, pieces, speed=1):
    edits = []
    for name, x, foot in pieces:
        bare, _, turned = name.partition(' ')
        edits.append({'do': 'add', 'path': str(zone.path(bare)), 'places': [[x, foot - picture_of(zone, bare).height]],
                      'name': bare.replace('-', ' ').capitalize(), 'mirrored': bool(turned),
                      **({} if speed == 1 else {'speed': speed})})

    return edits


def far_layer(zone):
    picture = picture_of(zone, zone.far)
    cut = [0, zone.far_from, picture.width - 1, zone.far_from + SCREEN[1] - 1]

    return {'do': 'add', 'path': str(zone.path(zone.far)), 'cut': cut, 'places': [[0, 0]], 'name': 'Far side',
            'speed': zone.far_speed}


def lay(zone, call, hero_path, old=None):
    """a new scene in Pixelize, or the old one laid again"""
    edits = [far_layer(zone), *(edit for speed, pieces in zone.behind for edit in laid(zone, pieces, speed)),
             {'do': 'add', 'path': str(zone.path('ground')), 'places': [[0, 0]], 'name': 'Ground', 'unique': True},
             *laid(zone, [*zone.on_top, *zone.in_front])]
    if old:
        call('remove_scene', scene=int(old))
    text, _ = call('new_scene', name=zone.name, folder=FOLDER, width=zone.wide, height=SCREEN[1],
                   frame_width=SCREEN[0], frame_height=SCREEN[1])
    number = int(re.search(r'scene (\d+)', text, re.I).group(1))
    print(number, call('change_scene', scene=number, edits=edits)[0][:90])

    layer = re.search(r'Layer (\d+), Ground:', call('look_at_scene', scene=number, frame=False)[0])
    call('change_scene', scene=number, edits=[
        {'do': 'recolour', 'layers': [int(layer.group(1))], 'palette': zone.colour_set, 'free': 0}])
    print(re.findall(r'It uses.*?all', call('look_at_scene', scene=number, frame=False)[0]))
    hero = Image.open(hero_path)
    call('change_scene', scene=number, edits=[{
        'do': 'add', 'path': str(hero_path), 'name': 'Hero (for size)', 'guide': True,
        'places': [[x - hero.width // 2, foot - hero.height + 1] for x, foot in zone.hero]}])

    return number


def run(zone, arguments):
    """`python zone-N.py <scratch folder> [scene [number]]`: pictures of its screens, and with `scene` the scene too"""
    scratch = Path(arguments[0])
    draw_ground(zone)
    for found in hanging(zone):
        print('in the air:', *found)
    hero = Image.open(scratch / 'hero.png').convert('RGBA')
    view(zone, 0, hero, zone.wide).save(scratch / f'{zone.art}-whole.png')
    for at in range(0, zone.wide - SCREEN[0] + 1, SCREEN[0] // 2):
        view(zone, at, hero).resize((SCREEN[0] * 3, SCREEN[1] * 3), 0).save(scratch / f'{zone.art}-{at}.png')
    if len(arguments) > 1:
        sys.path.insert(0, str(scratch))
        from px import call

        lay(zone, call, scratch / 'hero.png', arguments[2] if len(arguments) > 2 else None)
