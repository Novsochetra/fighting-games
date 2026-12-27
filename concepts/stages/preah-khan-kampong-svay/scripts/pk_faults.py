"""Likely faults of the strips `strips.mjs` drew, one list a zone: pk_faults.py <strips> [--out <folder>] [zone ...]"""
import argparse
from collections import Counter
from functools import partial
from pathlib import Path

from pk_faults_crowds import same_pieces
from pk_faults_cuts import cuts, one_thing
from pk_faults_fields import barest, empty, restless, sky_of
from pk_faults_fronts import layer_faults
from pk_faults_holes import floats, overhangs, slits, square_holes
from pk_faults_lib import overlap
from pk_faults_picture import Picture
from pk_faults_repeats import repeats
from pk_faults_report import write
from pk_faults_soft import picture_faults, placed_faults, write_pictures
from pk_faults_zone import Fall, Zone

ZONES = ('road', 'baray', 'wall', 'fall', 'gallery', 'moat', 'court')
MOST = 40
LEAST_SEEN = 0.15
LEAST = 14


def _shown(seen, fault):
    """how often a player sees it: for a line, the side of it he sees less"""
    x0, y0, x1, y1 = fault['box']
    if fault['kind'] not in ('cut', 'slit') or 'no outline' in fault['what']:
        part = seen[y0:y1, x0:x1]
        return float(part[part > 0].mean()) if (part > 0).any() else 0
    upright = y1 - y0 > x1 - x0
    wide = seen[y0:y1, max(0, x0 - 3) : x1 + 3] if upright else seen[max(0, y0 - 3) : y1 + 3, x0:x1].T
    return float(min(wide[:, :3].max(axis=1).mean(), wide[:, -3:].max(axis=1).mean()))


def _on_ground(zone):
    picture = Picture(zone.rgb, zone.solid, zone.light)
    same_thing = partial(one_thing, zone)
    found = [*cuts(zone, picture), *square_holes(zone.solid), *slits(zone), *restless(picture, zone.seen)]
    found += [*floats(zone.solid, zone.named_at), *overhangs(zone)]
    found += [*repeats(zone.light, zone.solid, same_thing), *same_pieces(zone)]
    for fault in found:
        across = (zone.left, zone.top)
        fault.update(where='the ground', rgb=zone.rgb, seen=_shown(zone.seen, fault), names=zone.named_at(fault['box']))
        yield _placed(fault, lambda box, by=across: (box[0] + by[0], box[1] + by[1], box[2] + by[0], box[3] + by[1]))


def _placed(fault, world_of):
    places = [world_of(box) for box in fault.get('places', [fault['box']])]
    return {**fault, 'world': tuple(map(int, places[0])), 'others': [tuple(map(int, at[:2])) for at in places[1:]]}


def _on_layers(zone):
    for layer in zone.layers:
        def world_of(box, by=layer):
            x = int(by.world[min(len(by.world) - 1, (box[0] + box[2]) // 2)]) - (box[2] - box[0]) // 2
            return x, box[1], x + box[2] - box[0], box[3]

        for fault in layer_faults(layer, zone):
            where = f'{layer.name} at its own x {fault["box"][0]}'
            fault.update(where=where, rgb=layer.rgb, seen=_shown(layer.seen, fault), names=[])
            yield _placed(fault, world_of)


def _on_screens(zone):
    plates = [layer for layer in zone.layers if layer.plane == 'plate']
    for screen in zone.screens:
        for fault in empty(screen, sky_of(screen, plates)):
            where = f'the screen from {screen["camera"]}'
            fault.update(where=where, rgb=screen['played'], seen=1, names=[], screen=True)
            yield _placed(fault, lambda box, by=screen['camera']: (box[0] + by, box[1], box[2] + by, box[3]))


def _of_pictures(zone):
    said = set()
    for piece in zone.pieces:
        for kind, score, what in (*picture_faults(piece['file']), *placed_faults(piece)):
            if (piece['file'], what) in said:
                continue
            said.add((piece['file'], what))
            x0, y0 = piece['left'] - zone.left, piece['top']
            box = (max(0, x0), max(0, y0), x0 + int(piece['width']), y0 + int(piece['height']))
            fault = {'kind': kind, 'box': box, 'score': score, 'what': what}
            fault.update(rgb=zone.rgb, seen=_shown(zone.seen, fault), names=[])
            fault['where'] = piece['file'].split('preah-khan/')[-1]
            yield _placed(fault, lambda each: (each[0] + zone.left, each[1], each[2] + zone.left, each[3]))


def _ranked(zone, found):
    """the plainest first, one name for one spot, and only what a player sees"""
    reach, kept = zone.data['reach'], []
    for fault in found:
        fault['score'] *= 0.35 + 0.65 * fault['seen']
    for fault in sorted(found, key=lambda each: -each['score']):
        x0, _, x1, _ = fault['world']
        plain = fault['seen'] >= LEAST_SEEN and fault['score'] >= LEAST
        within = reach['from'] <= (x0 + x1) // 2 < reach['to']
        if plain and within and not any(_same(fault, other) for other in kept):
            kept.append(fault)
    return kept[:MOST]


def _same(fault, other):
    mine, theirs = ([each['world'], *each['others']] for each in (fault, other))
    near = overlap(fault['world'], other['world']) > 0.3
    if fault['kind'] == other['kind'] == 'repeat':
        close = [any(max(abs(at[0] - to[0]), abs(at[1] - to[1])) < 24 for to in theirs) for at in mine]
        near = near or sum(close) > 1
    return near and fault['kind'] == other['kind']


def main():
    asked = argparse.ArgumentParser(description=__doc__)
    asked.add_argument('strips', type=Path)
    asked.add_argument('zones', nargs='*', default=ZONES)
    asked.add_argument('--out', type=Path)
    args = asked.parse_args()
    out = args.out or args.strips
    (out / 'crops').mkdir(parents=True, exist_ok=True)
    for name in args.zones or ZONES:
        zone = Fall(args.strips) if name == 'fall' else Zone(args.strips, name)
        faults = _ranked(zone, [*_on_ground(zone), *_on_layers(zone), *_on_screens(zone), *_of_pictures(zone)])
        write(zone, faults, barest(zone), out)
        print(name, len(faults), dict(Counter(each['kind'] for each in faults)))
    print('pictures', write_pictures(out))


if __name__ == '__main__':
    main()
