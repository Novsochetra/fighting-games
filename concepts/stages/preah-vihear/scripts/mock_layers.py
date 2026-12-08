"""Checkpoint C1: each walking zone's layers composed as the game stacks them, at the camera's
start, middle and end in the zone, with the ground of the zone's table drawn as a flat silhouette.

    python3 mock_layers.py <out folder> [<zone> ...]

A layer is laid `parallax` times the camera's travel to the left of where it starts (its
`shiftX` puts its left edge just off the screen at the zone's start), `offsetY` rows lower, and
`sinkY` rows lower again by the end of the zone. A layer that runs out before the zone's end is
reported, so its width or drift can change before it goes in the game.
"""
import sys
from pathlib import Path

from PIL import Image, ImageDraw

import backdrops

ROAD = 184
GROUND = (42, 53, 80, 255)
GROUND_TOP = (90, 108, 140, 255)
PLATFORM = (61, 78, 110, 255)
# per zone: sky, back layers and front layers as (name, parallax, offsetY, sinkY), the cameras,
# the ground as (from, to, rise or None for air) and platforms as (from, to, rise)
ZONES = {
    'foot': {
        'sky': ('back-foot', 0),
        'backs': [('foot-far', 0.12, 0, 0), ('foot-mid', 0.28, 0, 0), ('foot-near', 0.6, 0, 0)],
        'fronts': [('foot-front', 1.3, 12, 0)],
        'cameras': [-150, 230, 560],
        'ground': [(-300, 144, 0), (144, 160, 8), (160, 272, 16), (272, 336, 32), (336, 384, 48), (384, 640, 16),
                   (640, 928, 24), (928, 1400, 216)],
        'platforms': [(352, 416, 80), (448, 496, 48), (544, 608, 64)],
    },
    'stairs': {
        'sky': ('back-ridge', -10),
        'backs': [('stairs-far', 0.10, -34, 100), ('stairs-mid', 0.28, 2, 0)],
        'fronts': [('stairs-pillars', 1.2, 0, 0), ('stairs-front', 1.3, 12, 0)],
        'cameras': [-150, 384, 768],
        'ground': [(-300, 48, 0), (48, 64, 8), (64, 80, 16), (80, 96, 24), (96, 368, 32), (368, 384, 40), (384, 608, 48),
                   (608, 640, 16), (640, 672, 0), (672, 768, None), (768, 816, 48), (816, 832, 56), (832, 912, 64),
                   (912, 928, 56), (928, 1452, 48)],
        'platforms': [(176, 224, 64), (448, 496, 80), (624, 656, 48), (688, 736, 48)],
    },
    'causeway': {
        'sky': ('back-ridge', -22),
        'backs': [('causeway-far', 0.10, -50, 12), ('causeway-mid', 0.28, -56, 10), ('causeway-near', 0.6, -58, 0)],
        'fronts': [('causeway-front', 1.25, 12, 0)],
        'cameras': [-150, 400, 940],
        'ground': [(-300, 336, 48), (336, 360, None), (360, 392, 16), (392, 416, None), (416, 576, 48), (576, 592, 56),
                   (592, 1152, 64), (1152, 1320, 72), (1320, 1800, 216)],
        'platforms': [(328, 360, 48), (392, 424, 48), (240, 304, 80), (880, 944, 96)],
    },
    'edge': {
        'sky': ('back-edge', -5),
        'backs': [('clouds-far', 0.06, 14, 0), ('clouds-near', 0.2, 40, 0)],
        'fronts': [('edge-front', 1.15, 12, 0)],
        'cameras': [-110, 0, 96],
        'ground': [(-300, 240, 48), (240, 900, None)],
        'platforms': [(240, 336, 48)],
    },
}


def laid(layer, spec, camera, cameras):
    name, parallax, offset, sink = spec
    travel = camera - cameras[0]
    progress = travel / max(1, cameras[-1] - cameras[0])
    x = round(-30 - travel * parallax)
    y = round(offset + sink * progress)
    out = Image.new('RGBA', (384, 216))
    span = cameras[-1] - cameras[0] + 384
    copies = max(1, int(span * parallax // layer.width))
    for i in range(copies):
        if -layer.width < x + i * layer.width < 384:
            out.alpha_composite(layer, (x + i * layer.width, y))
    if x + copies * layer.width < 384:
        print(f'  {name} runs out at camera {camera}: its right end on screen x {x + copies * layer.width}')

    return out


def silhouette(screen, zone, camera):
    draw = ImageDraw.Draw(screen)
    for left, right, rise in zone['ground']:
        if rise is None:
            continue
        top = ROAD - rise
        draw.rectangle((left - camera, top, right - camera - 1, 215), fill=GROUND)
        draw.line((left - camera, top, right - camera - 1, top), fill=GROUND_TOP)
    for left, right, rise in zone['platforms']:
        top = ROAD - rise
        draw.rectangle((left - camera, top, right - camera - 1, top + 15), fill=PLATFORM)
        draw.line((left - camera, top, right - camera - 1, top), fill=GROUND_TOP)
    draw.rectangle((180, ROAD - 30, 183, ROAD - 1), outline=(36, 190, 89, 255))


def compose(zone, layers, camera):
    sky_name, sky_offset = zone['sky']
    screen = Image.new('RGBA', (384, 216), (24, 26, 34, 255))
    sky_x = round(camera * 0.03) % 120
    screen.alpha_composite(layers[sky_name].convert('RGBA').crop((sky_x, 0, sky_x + 384, 216)), (0, sky_offset))
    for spec in zone['backs']:
        screen.alpha_composite(laid(layers[spec[0]], spec, camera, zone['cameras']))
    silhouette(screen, zone, camera)
    for spec in zone['fronts']:
        screen.alpha_composite(laid(layers[spec[0]], spec, camera, zone['cameras']))

    return screen


def sheet(shots):
    out = Image.new('RGBA', (384 * 2, (216 * 2 + 8) * len(shots) - 8), (24, 26, 34, 255))
    for i, shot in enumerate(shots):
        out.paste(shot.resize((384 * 2, 216 * 2), Image.Resampling.NEAREST), (0, i * (216 * 2 + 8)))

    return out


if __name__ == '__main__':
    out = Path(sys.argv[1])
    names = sys.argv[2:] or list(ZONES)
    layers = {**backdrops.skies(), **backdrops.layers()}
    out.mkdir(parents=True, exist_ok=True)
    for name in names:
        zone = ZONES[name]
        print(name)
        sheet([compose(zone, layers, camera) for camera in zone['cameras']]).save(out / f'layers-{name}.png')
