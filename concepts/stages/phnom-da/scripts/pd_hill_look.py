"""Test screens of the hill's scenes as the game lays them (`zone-scenes.js`), read from
`phnom-da-scenes-hill.js`, with a stand-in road, so a layer is judged in its picture.

    python pd_hill_look.py <out.png> cut 0 192 384 576 768 [--bare] [--scale 2]
"""
import json
import os
import subprocess
import sys
from pathlib import Path

import numpy as np
from PIL import Image

from pd_art import BACKDROPS, GAME
from pd_hill_kit import HEIGHT, canvas, picture_of, rgba

VIEW = 384
SCENES = GAME.parent / 'src/data/backdrops/phnom-da-scenes-hill.js'
WASHES = {'slate': (184, 204, 208), 'umber': (200, 180, 148), 'silver': (232, 236, 224),
          'gold': (255, 232, 184), 'paleGold': (248, 224, 160), 'goldRim': (255, 208, 112)}
SPECS = GAME.parent / 'src/data/missions/specs'
ZONES = {'cut': 'LATERITE_CUT', 'cave': 'THE_CAVE', 'terraces': 'BRICK_TERRACES',
         'court': 'TOWERS_COURT'}
KITS = {'cut': 'cut', 'cave': 'cave', 'terraces': 'terrace', 'court': 'terrace'}


def from_node(path, name):
    script = f"import('{path}').then((it) => console.log(JSON.stringify(it.{name})))"
    done = subprocess.run(['node', '--input-type=module', '-e', script], check=True,
                          capture_output=True, text=True)

    return json.loads(done.stdout)


def layer_x(layer, camera, reached):
    drift, shift = layer['parallax'], layer.get('shiftX', 0)
    if layer.get('plate'):
        return round((-150 - camera) * drift) + shift

    if reached or layer.get('anchor') == 'zone':
        return round(-camera * drift + shift)

    return round((-150 - camera) * drift + VIEW / 2 * (1 - drift) + shift)


def lay_layer(screen, layer, camera, reached, folder=BACKDROPS):
    path = folder / f"{layer['name']}.png"
    path = path if path.exists() else Path(os.environ.get('PD_LOOK', '.')) / path.name
    if not path.exists():
        print('no picture', path.name)
        return

    picture = Image.open(path).convert('RGBA')
    sheet = canvas(VIEW + 2 * picture.width, HEIGHT * 3)
    x = max(-picture.width, min(layer_x(layer, camera, reached), VIEW)) + picture.width
    if layer.get('flow'):
        flow = Image.open(folder / f"{layer['flow']['name']}.png").convert('RGBA')
        first = flow.crop((0, 0, flow.width // layer['flow']['frames'], flow.height))
        picture.alpha_composite(first, (layer['flow']['x'], layer['flow']['y']))
    sheet.alpha_composite(picture, (x, HEIGHT + layer.get('offsetY', 0)))
    screen.alpha_composite(sheet.crop((picture.width, HEIGHT, picture.width + VIEW, 2 * HEIGHT)))


def rise_at(ground, offset):
    """The rise at an offset; at a sheer step, the new one."""
    before = [point for point in ground if point[0] <= offset]
    after = [point for point in ground if point[0] > offset]
    if not after or not before:
        return (before or after)[-1 if before else 0][1]

    (left, low), (right, high) = before[-1], after[0]

    return low + (high - low) * (offset - left) / (right - left)


def road(zone, camera):
    """The zone's own ground, hollows, blocks and tile decks in its kit's fill and top."""
    spec = from_node(SPECS / f'21-phnom-da-{zone}.js', ZONES[zone])
    fill, top, hem = (rgba(Image.open(BACKDROPS / f'{part}-pd-{KITS[zone]}.png'))
                      for part in ('fill', 'kit', 'fringe'))
    lip = top[0:32, 16:80]
    pixels = np.zeros((HEIGHT, VIEW, 4))
    for x in range(VIEW):
        offset = x + camera
        ground = 184 - round(rise_at(spec['ground'], offset))
        hollow = next((each for each in spec.get('hollows', []) if each[0] <= offset < each[1]), None)
        spans = [(ground, HEIGHT if hollow is None else 184 - hollow[2])]
        spans += [(184 - each[2], 184 - each[3]) for each in spec.get('blocks', [])
                  if each[0] <= offset < each[1]]
        spans += [(184 - each['top'], 184 - each['top'] + each.get('depth', 16))
                  for each in spec.get('platforms', [])
                  if not each.get('bare') and each['at'] <= offset < each['at'] + each['width']]
        for first, last in spans:
            paint_column(pixels, x, (max(first, 0), min(last, HEIGHT), first), offset, (fill, lip, hem))

    return picture_of(pixels)


def paint_column(pixels, x, span, offset, looks):
    first, last, lip_row = span
    fill, lip, hem = looks
    pixels[first:last, x] = fill[np.arange(first, last) % fill.shape[0], offset % fill.shape[1]]
    for y in range(32):
        row, paint = lip_row - 16 + y, lip[y, offset % 64]
        if 0 <= row < min(HEIGHT, last) and paint[3] > 127:
            pixels[row, x] = paint
    if last < HEIGHT:
        tail = hem[:HEIGHT - last, offset % hem.shape[1]]
        there = tail[:, 3] > 127
        pixels[last:last + len(tail), x][there] = tail[there]


def washed(screen, grade):
    pixels = rgba(screen)
    if 'multiply' in grade:
        name, amount = grade['multiply']
        pixels[..., :3] *= 1 - amount + amount * np.array(WASHES[name]) / 255
    if 'sun' in grade:
        name, amount = grade['sun'][:2]
        reach = np.clip(1 - np.arange(VIEW) / 180, 0, 1)[None, :, None] * amount
        pixels[..., :3] += (np.array(WASHES[name], float)) * reach

    return picture_of(pixels)


def look(zone, camera, bare=False):
    scene = from_node(SCENES, 'PHNOM_DA_HILL_SCENES')[zone]
    reached = zone in ('cave', 'terraces')
    screen = Image.new('RGBA', (VIEW, HEIGHT), (90, 100, 110, 255))
    lay_layer(screen, {**scene['plate'], 'plate': True}, camera, reached)
    for layer in sorted(scene['layers'], key=lambda each: each.get('order', each['parallax'])):
        lay_layer(screen, layer, camera, reached)
    if not bare:
        screen.alpha_composite(road(zone, camera))
    for layer in scene['fronts']:
        lay_layer(screen, layer, camera, reached)

    return washed(screen, scene['grade'])


def main(out, zone, *rest):

    scale = int(rest[rest.index('--scale') + 1]) if '--scale' in rest else 2
    cameras = [int(each) for each in rest[:next(
        (i for i, each in enumerate(rest) if each.startswith('--')), len(rest))]]
    screens = [look(zone, camera, '--bare' in rest) for camera in cameras]
    across = 2
    rows = -(-len(screens) // across)
    sheet = Image.new('RGB', ((VIEW * scale + 8) * across, (HEIGHT * scale + 8) * rows), (20, 20, 20))
    for i, screen in enumerate(screens):
        big = screen.convert('RGB').resize((VIEW * scale, HEIGHT * scale), Image.NEAREST)
        sheet.paste(big, (i % across * (VIEW * scale + 8), i // across * (HEIGHT * scale + 8)))
    sheet.save(out)


if __name__ == '__main__':
    main(*sys.argv[1:])
