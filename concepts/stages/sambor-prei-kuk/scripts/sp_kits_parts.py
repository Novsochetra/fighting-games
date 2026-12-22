"""The parts of one zone's ground out of its paintings: its wall, its tops with their ends, its sides, its foot
and what hangs under it.
"""
from functools import cache

import numpy as np

import sp_art
from sp_kits_colour import SHADE, graded, light
from sp_kits_edges import CELL, foot_rim, left_rim, right_rim, way_down
from sp_kits_fringe import before, broken_wall, hung, rooted
from sp_kits_roots import hangers
from sp_kits_runs import LIP, chained, coped, grown_from, top_run, unblushed
from sp_kits_sheet import SIDE_CELLS, ledge_parts
from sp_kits_tops import crumbed
from sp_kits_walls import built_face, quiet_edged, wall

# room over a painting whose blades stand right under its edge
ROOM = 24


@cache
def ledge_picture(name, leaves=False):
    # `leaves` turns a painting's hard green to olive
    values = np.asarray(sp_art.keyed(name, leaves=leaves)).astype(float)

    return np.pad(values, ((ROOM, ROOM), (0, 0), (0, 0)))


def side_wall(spec, seed, hand):
    """128 rows that run round, standing where the wall's own joints make the best edge."""
    grown = wall(spec, (SIDE_CELLS * CELL, 112), seed)
    paid = []
    for left in range(0, grown.shape[1] - CELL):
        part = grown[:, left:left + CELL]
        part = part if hand == 'l' else part[:, ::-1]
        way = way_down(part, 2, 5)
        paid.append(light(part)[np.arange(len(part)), way].mean())

    left = int(np.argmin(paid))
    side = grown[:, left:left + CELL]
    # its first cell stands at every corner, so it is the one with nothing loud in it
    loud = [np.percentile(light(side[y:y + CELL]), 96) for y in range(0, len(side), CELL)]

    return np.roll(side, -int(np.argmin(loud)) * CELL, axis=0)


def end_of(ledge, place, hand, foot):
    """The ledge's own last cell: (walk row, the column its outer edge is on)."""
    walk, edge = place[0] + ROOM, place[1]
    low, high = (edge, edge + CELL) if hand == 'l' else (edge - CELL, edge)

    return coped(grown_from(ledge[walk - LIP:walk + CELL, low:high]), foot)


def tops_of(top):
    """The long top of the zone's ledge picture, and its two ends."""
    picture = ledge_picture(top['picture'], top.get('leaves', False)).copy()
    runs = [(walk + ROOM, low, high) for walk, low, high in top['runs']]
    for walk in {walk for walk, _, _ in runs} | {walk + ROOM for walk, _ in top['ends'].values()}:
        picture[walk - LIP - 2:walk + CELL] = unblushed(picture[walk - LIP - 2:walk + CELL], LIP + 2)

    ledge = graded(picture, **top.get('grade', {}))
    run = coped(quiet_edged(top_run(ledge, runs, top.get('reach', 40))), top['foot'], ragged=top.get('ragged', 0))
    ends = {hand: end_of(ledge, top['ends'][hand], hand, top['foot']) for hand in 'lr'}
    # a trodden floor keeps no blades but the lowest
    for band in (run, *ends.values()):
        band[:LIP - top.get('blades', LIP)] = 0

    run = crumbed(run, top['crumbs'], run.shape[1]) if 'crumbs' in top else run

    return run, ends


def parts_of(zone):
    seed, walls = zone['seed'], zone['wall']
    run, ends = tops_of(zone['top'])
    foot = foot_rim(wall(walls, (48, run.shape[1]), seed + 11)[:CELL])
    sides = {
        'l': left_rim(side_wall(walls, seed + 5, 'l'), reach=(2, 5)),
        'r': right_rim(side_wall(walls, seed + 7, 'r'), reach=(2, 5), lit=0, turned=0.55),
    }
    fill = built_face(zone['face'], seed) if 'face' in zone else wall(walls, zone.get('size', (224, 480)), seed, worn=True)

    return {'run': run, 'ends': ends, 'fill': fill, 'foot': foot, 'sides': sides, **ledge_parts(run, foot)}


def painted_teeth(spec):
    """The painter's own broken underside: (first row, from, to) of each run of it, `height` rows deep."""
    picture = graded(ledge_picture(spec['picture']), **spec.get('grade', {}))
    runs = [picture[row + ROOM:row + ROOM + spec['height'], low:high] for row, low, high in spec['runs']]

    return chained(runs, spec.get('reach', 80), overlap=4)


def broken_teeth(zone, seed):
    """The zone's wall broken off, and behind it more of the same or the painter's own teeth (`behind`)."""
    spec = zone['fringe']
    tall = spec.get('height', 40)
    painted = painted_teeth({'height': tall, **spec['behind']}) if 'behind' in spec else None
    length = spec.get('length', 400) if painted is None else painted.shape[1]
    grown = wall({**zone['wall'], **spec.get('wall', {})}, (80, length), seed + 21)
    near = broken_wall(grown, spec, seed + 23, tall)
    if painted is not None:
        painted[..., :3] = SHADE + (painted[..., :3] - SHADE) * 0.55

        return near, painted

    far = broken_wall(np.roll(grown, length // 2, axis=1), spec, seed + 25, tall - 4, far=True)

    return near, np.concatenate([far, np.zeros((4, length, 4))])


def fringe_of(zone):
    spec, seed = zone['fringe'], zone['seed']
    near, far = (painted_teeth(spec), None) if 'runs' in spec else broken_teeth(zone, seed)
    strip = hung(near, hangers(spec, seed + 27), spec, seed + 29)

    return rooted(strip if far is None else before(strip, far))
