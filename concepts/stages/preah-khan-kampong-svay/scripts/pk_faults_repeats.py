"""The same patch seen again on one screen, exactly or in another shade, mirrored too."""
import numpy as np

from pk_faults_lib import SCREEN, box_sum, islands

PATCH = 16
GRAIN = 8
VOTES = 50


def _pattern(light, solid):
    """each pixel lighter or darker than what is round it: the same stone in the shade has the same pattern"""
    size, pad = 9, 4
    count = np.maximum(box_sum(np.pad(solid, pad), size, size), 1)
    mean = box_sum(np.pad(np.where(solid, light, 0), pad), size, size) / count
    square = box_sum(np.pad(np.where(solid, light**2, 0), pad), size, size) / count
    return light > mean, solid & (np.sqrt(np.maximum(square - mean**2, 0)) > 5)


def _keys(pattern, busy):
    """a number for the pattern of every small square, where it is all of it drawn on"""
    height, width = pattern.shape
    keys = np.zeros((height - GRAIN + 1, width - GRAIN + 1), dtype=np.uint64)
    for y in range(GRAIN):
        for x in range(GRAIN):
            part = pattern[y : y + keys.shape[0], x : x + keys.shape[1]]
            keys = (keys << np.uint64(1)) | part.astype(np.uint64)
    whole = box_sum(busy, GRAIN, GRAIN) >= 0.9 * GRAIN * GRAIN
    lit = box_sum(pattern, GRAIN, GRAIN)
    return keys, whole & (lit > 14) & (lit < 50)


def _offsets(keys, usable, other, other_usable):
    """how far apart like squares lie, the commonest distances first"""
    ys, xs = np.nonzero(usable)
    other_ys, other_xs = np.nonzero(other_usable)
    order = np.argsort(other[other_ys, other_xs], kind='stable')
    known = other[other_ys, other_xs][order]
    mine = keys[ys, xs]
    first, last = np.searchsorted(known, mine, 'left'), np.searchsorted(known, mine, 'right')
    found = []
    for step in range(24):
        some = (last - first > step) & (last - first <= 24)
        match = order[first[some] + step]
        found.append(np.stack([other_xs[match] - xs[some], other_ys[match] - ys[some]], 1))
    apart, votes = np.unique(np.concatenate(found), axis=0, return_counts=True)
    many = np.argsort(-votes)[:500]
    return [tuple(map(int, apart[i])) for i in many if votes[i] >= VOTES]


def _shared(first, second, apart):
    """the patches of a picture that lie again so far on in the other, by windows of 16 px"""
    (pattern, busy), (other, other_busy) = first, second
    height, width = pattern.shape
    dx, dy = apart
    x0, x1, y0, y1 = max(0, -dx), min(width, width - dx), max(0, -dy), min(height, height - dy)
    if x1 - x0 < PATCH or y1 - y0 < PATCH:
        return []
    here, there = (slice(y0, y1), slice(x0, x1)), (slice(y0 + dy, y1 + dy), slice(x0 + dx, x1 + dx))
    drawn = busy[here] & other_busy[there]
    same = drawn & (pattern[here] == other[there])
    area = PATCH * PATCH
    full = (box_sum(drawn, PATCH, PATCH) >= 0.85 * area) & (box_sum(same, PATCH, PATCH) >= 0.8 * area)
    corners = np.zeros(same.shape, dtype=np.int32)
    ys, xs = np.nonzero(full)
    for y, x in zip(ys, xs):
        corners[y : y + PATCH, x : x + PATCH] = 1
    boxes = (patch['box'] for patch in islands(corners > 0))
    return [(x0 + box[0], y0 + box[1], x0 + box[2], y0 + box[3]) for box in boxes]


def _pairs(light, solid):
    own = _pattern(light, solid)
    keys, usable = _keys(*own)
    for dx, dy in _offsets(keys, usable, keys, usable):
        if (dx > 0 or (dx == 0 and dy > 0)) and max(dx / 28, abs(dy) / 20) >= 1 and dx <= SCREEN[0]:
            for box in _shared(own, own, (dx, dy)):
                yield box, (box[0] + dx, box[1] + dy, box[2] + dx, box[3] + dy), False

    turned = tuple(each[:, ::-1] for each in own)
    other_keys, other_usable = _keys(*turned)
    for dx, dy in _offsets(keys, usable, other_keys, other_usable):
        for box in _shared(own, turned, (dx, dy)):
            again = (light.shape[1] - box[2] - dx, box[1] + dy, light.shape[1] - box[0] - dx, box[3] + dy)
            if again[0] > box[0] and 20 <= again[0] - box[0] <= SCREEN[0]:
                yield box, again, True


def _families(light, solid):
    """like patches brought together: the places of each and whether some are mirrored, the largest first"""
    pairs = sorted(_pairs(light, solid), key=lambda pair: -(pair[0][2] - pair[0][0]) * (pair[0][3] - pair[0][1]))
    families = []
    for first, second, mirrored in pairs:
        known = (each for each in families if any(_within(box, at) for box in (first, second) for at in each['places']))
        family = next(known, None)
        if family is None:
            family = {'places': [first, second], 'mirrored': False}
            families.append(family)
        family['places'] += [box for box in (first, second) if not any(_within(box, at) for at in family['places'])]
        family['mirrored'] |= mirrored
    return families


def _within(box, place):
    across = min(box[2], place[2]) - max(box[0], place[0])
    down = min(box[3], place[3]) - max(box[1], place[1])
    return across > 0 and down > 0 and across * down >= 0.4 * (box[2] - box[0]) * (box[3] - box[1])


def found_again(places, what, weight=1):
    """the nearer the copies lie to each other, the plainer they are seen"""
    places = sorted(places)
    x0, y0, x1, y1 = places[0]
    near = min(max(abs(at[0] - to[0]), abs(at[1] - to[1])) for at, to in zip(places, places[1:]))
    score = 0.7 * weight * ((x1 - x0) * (y1 - y0) * (len(places) - 1)) ** 0.5 * (1.25 - near / SCREEN[0] / 1.6)
    return {'kind': 'repeat', 'box': places[0], 'places': places, 'score': min(90, score), 'what': what}


def repeats(light, solid, own_piece):
    """patches of 16 px and more that come again within a screen, but for the two sides of one drawn thing"""
    for family in _families(light, solid):
        places = [each for i, each in enumerate(family['places']) if i == 0 or not own_piece(family['places'][0], each)]
        if len(places) > 1:
            what = f'the same patch {len(places)} times' + (', some of them mirrored' if family['mirrored'] else '')
            yield found_again(places, what)
