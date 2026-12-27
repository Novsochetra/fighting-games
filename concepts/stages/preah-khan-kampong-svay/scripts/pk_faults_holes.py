"""What the air shows: slits left open between pieces, holes cut square, and what hangs from nothing."""
import numpy as np

from pk_faults_lib import SCREEN, islands, runs_of
from pk_faults_zone import art_of

FLIERS = ('butterfly', 'bird', 'dove', 'fly', 'myna', 'swallow', 'bat', 'kite', 'smoke', 'leaf', 'leaves', 'dust')
HANGING = ('root', 'vine', 'rope', 'crane', 'bell', 'cloth', 'light', 'halo', 'ember', 'fern', 'tuft', 'bridge')
AFLOAT = ('float', 'boat', 'pad', 'lotus', 'lily', 'drowned', 'wet', 'pool', 'glint', 'buffalo', 'fish', 'water', 'bud')
CRUMB = 12


def _depth(solid, y, x):
    return next((down for down in (1, 2) if y + down < solid.shape[0] and solid[y + down, x]), 0)


def _slits_of(solid):
    for y in range(3, solid.shape[0] - 4):
        for left, right in runs_of(~solid[y] & solid[y - 1]):
            if right - left < 8:
                continue
            depth = np.array([_depth(solid, y, x) for x in range(left, right)])
            if (depth > 0).mean() > 0.8:
                yield int(left), y, int(right), y + int(np.median(depth[depth > 0]))


def slits(zone):
    """the slits of a zone, the ones that go on along one line brought together"""
    lines = []
    for slit in sorted(_slits_between(zone), key=lambda each: each['box']):
        known = (each for each in lines if any(_in_line(slit['box'], at) for at in each['places']))
        line = next(known, None)
        if line:
            line['places'].append(slit['box'])
            line['score'] = min(80, line['score'] + 0.6 * slit['score'])
        else:
            lines.append({**slit, 'places': [slit['box']]})
    return lines


def _in_line(box, other):
    level = [each[2] - each[0] > each[3] - each[1] for each in (box, other)]
    near = abs(box[0] - other[0]) + abs(box[1] - other[1]) < 110
    return near and level[0] == level[1] and abs(box[level[0]] - other[level[0]]) <= 1


def _slits_between(zone):
    """air one or two px thin and eight px long between two pieces that ought to touch"""
    turned = [(y0, x0, y1, x1) for x0, y0, x1, y1 in _slits_of(zone.solid.T)]
    for box in [*_slits_of(zone.solid), *turned]:
        x0, y0, x1, y1 = box
        wide, long = sorted((x1 - x0, y1 - y0))
        level = x1 - x0 > y1 - y0
        before = (x0, y0 - 2, x1, y0) if level else (x0 - 2, y0, x0, y1)
        after = (x0, y1, x1, y1 + 2) if level else (x1, y0, x1 + 2, y1)
        if zone.one_piece(before, after) is None and not _is(zone.named_at(box)[:2], AFLOAT + FLIERS):
            what = f'slit of air {wide} px wide, {long} px long'
            yield {'kind': 'slit', 'box': box, 'score': 12 + 1.2 * min(50, long), 'what': what}


def _is(names, words):
    return any(word in name for name in names for word in words)


def square_holes(solid):
    """a hole in the stone with four straight sides"""
    found = []
    for hole in islands(~solid):
        x0, y0, x1, y1 = hole['box']
        wide, tall = x1 - x0, y1 - y0
        inside = x0 > 0 and y0 > 0 and x1 < solid.shape[1] and y1 < solid.shape[0]
        if inside and wide >= 8 and tall >= 6 and hole['area'] >= 0.92 * wide * tall:
            found.append({'kind': 'cut', 'box': hole['box'], 'score': 40, 'what': 'hole with four ruled sides'})
    return found


def _gap_under(solid, box):
    x0, _, x1, y1 = box
    return next((down for down in range(solid.shape[0] - y1) if solid[y1 + down, x0:x1].any()), None)


def _alone(solid, box):
    """whether nothing else is within two px of it, as the next blade of a tuft would be"""
    x0, y0, x1, y1 = box
    round_it = solid[max(0, y0 - 2) : y1 + 2, max(0, x0 - 2) : x1 + 2].sum()
    return round_it == solid[y0:y1, x0:x1].sum()


def floats(solid, named):
    """islands with nothing under them and nothing over them, but for what flies or swims"""
    height, width = solid.shape
    for island in islands(solid):
        x0, y0, x1, y1 = island['box']
        at_edge = y1 >= height or y0 == 0 or x0 == 0 or x1 == width
        if at_edge or island['area'] < CRUMB or not _alone(solid, island['box']):
            continue
        if _is(named(island['box'])[:1], FLIERS + AFLOAT):
            continue
        gap = _gap_under(solid, island['box'])
        what = 'hangs in the air' + ('' if gap is None else f', {gap} px over what is under it')
        yield {'kind': 'float', 'box': island['box'], 'score': 20 + 3 * island['area'] ** 0.5, 'what': what}


def _on_a_deck(zone, box):
    """whether a raft that comes only as it is played lies under it, where the plain screen shows but water"""
    screen = min(zone.screens, key=lambda each: abs(each['camera'] + SCREEN[0] // 2 - zone.left - box[0]))
    x = box[0] + zone.left - screen['camera']
    under = (slice(box[3] - 2, box[3] + 4), slice(max(0, x), max(0, x + box[2] - box[0])))
    apart = np.abs(screen['played'][under] - screen['plain'][under])
    return bool(apart.size) and np.median(apart.max(axis=2)) > 45


def overhangs(zone):
    """a thing of the dressing whose foot stands more on air than on what is under it"""
    solid = zone.solid
    for piece in zone.pieces:
        art = art_of(piece)[:, :, 3] > 0
        rows = np.flatnonzero(art.any(axis=1))
        if _is([piece['name']], FLIERS + HANGING + AFLOAT) or not rows.size or art.shape[0] != piece['height']:
            continue
        foot = np.flatnonzero(art[rows[-1] - 1 : rows[-1] + 1].any(axis=0))
        ground, columns = piece['top'] + int(rows[-1]) + 1, foot + piece['left'] - zone.left
        if ground + 2 > solid.shape[0] or foot.size < 6 or columns.min() < 0 or columns.max() >= solid.shape[1]:
            continue
        held = solid[ground : ground + 2, columns].any(axis=0).mean()
        box = (int(columns.min()), ground - 6, int(columns.max()) + 1, ground + 2)
        if held < 0.55 and not _on_a_deck(zone, box):
            what = f"{piece['name']} stands on air: {100 * held:.0f}% of its foot is on something"
            yield {'kind': 'float', 'box': box, 'score': 30 + 40 * (1 - held), 'what': what}
