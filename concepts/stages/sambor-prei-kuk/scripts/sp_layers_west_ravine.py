"""The Ravine: a white-hot morning over far woods, pale mesas and a dry river, the far rim with its broken
cliff right behind the bed, and past it the low ground the ravine's own tower stands before.

    ~/ComfyUI-Installs/ComfyUI/ComfyUI/.venv/bin/python3 sp_layers_west_ravine.py [name ...]
"""
import sys

from sp_art import onto, palette_of
from sp_layers_west_canyon import cliff, ledged, rim_tree
from sp_layers_west_kit import (
    HEIGHT, dusted, finished, hazed, image, lead, piece, quilted, repeated, rgba, sheet, strip, toned, turned,
)
from sp_layers_west_mock import shrunk_by_area
from sp_layers_west_plants import crowns, strewn
from sp_layers_west_water import water
from sp_zone_ravine_leaves import grown_shut
from sp_zone_ravine_lip import with_lip
from sp_zone_ravine_stub import stub

HEAT = (246, 236, 208)
DUST = (232, 214, 176)
COOL = (150, 184, 188)
SHADE = (178, 200, 206)
RIVER = {'far': (246, 230, 190), 'near': (216, 196, 158), 'light': (252, 246, 222), 'deep': (150, 200, 198)}
DRY = {'straw': 6, 'thorn': 3, 'rock': 2, 'stump': 1, 'branch': 1, 'grass': 3}


def rock(share, light=0.95, colour=0.6, tint=SHADE):
    # the painted wall is all orange: here it lies in shade, cool, so the raiders stand out before it
    return hazed(toned(cliff(), light, colour, tint), HEAT, share)


def dry_grass(width, foot, *, seed, share, tall, every=9):
    return hazed(toned(strewn(width, foot, DRY, every=every, seed=seed, tall=tall), 0.95, 0.5), DUST, share)


def ravine_far():
    # lines of wood under the heat, and a stepped roof far off among them
    start, foot = lead(0.12), 146
    width = 520 + start
    band = sheet('moat-far').crop((0, 28, 312, 72))
    lines = [(repeated(band, width, 77), 0.72, foot - 20), (repeated(turned(band), width, 20), 0.6, foot - 4)]
    temple = hazed(toned(piece('sanctuary-b', (127, 42, 898, 961), 62), 0.8, 0.5), COOL, 0.42)
    scrub = hazed(toned(crowns(width, 61, 30, wall=False), 1.0, 0.6), HEAT, 0.5)
    ground = water(width, HEIGHT - foot, 40, colours=RIVER, lit=0.6)

    return strip(520, [
        (ground, None, 215), *((hazed(line, HEAT, share), None, row) for line, share, row in lines),
        (temple, 318, foot + 6), (scrub, None, foot + 14),
    ], start=start)


def breached(wall, breaches):
    # `breaches` = (from, to, reach): the cliff stands back from each, wider at the top, on both its sides
    edges = [0, *(edge for left, right, _ in breaches for edge in (left, right)), wall.width]
    parts = []
    for i in range(0, len(edges), 2):
        part = wall.crop((edges[i], 0, edges[i + 1], wall.height))
        part = ledged(part, breaches[i // 2][2], 'right', edges[i + 1]) if i // 2 < len(breaches) else part
        part = ledged(part, breaches[i // 2 - 1][2], 'left', edges[i]) if i else part
        parts.append((part, edges[i]))

    return parts


def rim_things():
    grey = {name: hazed(toned(shrunk_by_area(rim_tree(tree), scale), 0.95, 0.8, SHADE), DUST, 0.16)
            for name, tree, scale in (('leafy', 'leafy', 0.5), ('bare', 'bare', 0.62), ('small', 'leafy', 0.4))}
    boxes = {'table': (276, 440, 574, 622), 'bamboo': (951, 112, 1262, 622)}

    cuts = {name: hazed(toned(piece('ravine-near', box), 0.95, 0.65, SHADE), DUST, 0.2) for name, box in boxes.items()}

    broken = hazed(toned(stub(), 0.95, 0.72, SHADE), DUST, 0.2)

    return grey | cuts | {'stub': broken, 'small': grown_shut(grey['small'])}


def ravine_near():
    # the far rim, close behind the bed: cliff below, trees and a brick yard on it, broken open where the bed
    # lies and again behind the arch; past it the ground falls to the foot of the ravine's own broken tower
    # (the zone lays that itself, nearer)
    start, rim, low = lead(0.5), 140, 178
    width = 960 + start
    whole = rock(0.14).crop((0, 0, 297, HEIGHT - rim))
    wall = quilted([whole.crop((0, 0, 160, whole.height)), whole.crop((120, 0, 297, whole.height))], width, 16, 8)
    cut = [(200 + start, 352 + start, 28), (500 + start, width - 40, 16)]
    cliffs = [(part, x - start, 215) for part, x in breached(wall, cut)][:2]
    things = rim_things()
    on_rim = [('leafy', -190), ('stub', -98), ('bare', 14), ('table', 98), ('small', 136)]
    grass = dry_grass(width, rim + 3, seed=51, share=0.2, tall=(5, 13))
    grass.paste((0, 0, 0, 0), (176 + start, 0, 384 + start, HEIGHT))
    grass.paste((0, 0, 0, 0), (478 + start, 0, width, HEIGHT))

    near = strip(960, [
        (things['bamboo'], 742, low + 4), (things['leafy'], 812, low), (turned(things['bamboo']), 890, low + 4),
        *((things[name], x, rim + 4) for name, x in on_rim), *cliffs,
        (ledged(wall.crop((0, 0, 412, HEIGHT - low)), 14, 'left', 6), 568, 215), (grass, None, 215),
        (dry_grass(380, low + 5, seed=52, share=0.14, tall=(7, 18), every=6), 580, 215),
    ], start=start)

    near = dusted(near, DUST, 0.24, (60, 140))
    tones = palette_of([near], 32)

    return onto(image(with_lip(rgba(onto(near, tones)))), tones)


LAYERS = {'ravine-far': ravine_far, 'ravine-near': ravine_near}

if __name__ == '__main__':
    for name in sys.argv[1:] or LAYERS:
        done = finished(LAYERS[name](), name)
        print(name, done.size)
