"""Fields that shout and fields that say nothing: windows of crowded stones, of one tone, and near black."""
import numpy as np

from pk_faults_lib import SCREEN, box_sum, islands, luma

RESTLESS = (64, 48)
EMPTY = (48, 32)
NIGHT = 24


def _stones(picture):
    """each stone's middle, whether an outline goes round it, and whether it has a mark of its own inside"""
    stones, dark, light = picture.solid & ~picture.dark, picture.dark, picture.light
    ringed = np.zeros(dark.shape, dtype=bool)
    for axis in (0, 1):
        for step in (1, -1):
            ringed |= np.roll(dark, step, axis)
    for stone in islands(stones):
        if not 40 <= stone['area'] <= 1600:
            continue
        x0, y0, x1, y1 = stone['box']
        tones = np.concatenate([light[y, left:right] for y, left, right in stone['runs']])
        ends = [ringed[y, end] for y, left, right in stone['runs'] for end in (left, right - 1)]
        inside = [light[y, left + 2 : right - 2] for y, left, right in stone['runs'][2:-2] if right - left > 5]
        marks = np.abs(np.concatenate(inside) / tones.mean() - 1) > 0.22 if inside else np.zeros(1, bool)
        marked = marks.mean() > 0.05 or _pits(stone, dark) > 2
        yield (x0 + x1) // 2, (y0 + y1) // 2, np.mean(ends) > 0.8, marked


def _pits(stone, dark):
    """the dark within a stone, from its first pixel of a row to its last"""
    rows = {}
    for y, left, right in stone['runs']:
        first, last = rows.get(y, (left, right))
        rows[y] = (min(first, left), max(last, right))
    return sum(dark[y, first:last].sum() for y, (first, last) in rows.items())


def restless(picture, seen):
    """the windows of the ground crowded with outlined, marked stones; the number is how busy each is, of 100"""
    height, width = picture.solid.shape
    every, loud = np.zeros((height, width)), np.zeros((height, width))
    for x, y, outlined, marked in _stones(picture):
        every[y, x] += 1
        loud[y, x] += outlined and marked
    wide, tall = RESTLESS
    count, shouts = box_sum(every, wide, tall), box_sum(loud, wide, tall)
    outline = box_sum(picture.dark, wide, tall) / (wide * tall)
    full = box_sum(picture.solid, wide, tall) / (wide * tall) > 0.9
    share = shouts / np.maximum(count, 1)
    busy = 100 * share * np.minimum(1, count / 10) * np.minimum(1, outline / 0.26) * full
    busy *= box_sum(seen, wide, tall) / (wide * tall) > 0.4
    found = []
    while busy.max(initial=0) >= 72 and len(found) < 6:
        y, x = map(int, np.unravel_index(busy.argmax(), busy.shape))
        said = f'busy {busy[y, x]:.0f} of 100: {shouts[y, x]:.0f} of {count[y, x]:.0f} stones outlined and marked'
        box = (x, y, x + wide, y + tall)
        found.append({'kind': 'restless', 'box': box, 'score': (busy[y, x] - 60) * 1.5, 'what': said})
        busy[max(0, y - tall) : y + tall, max(0, x - wide) : x + wide] = 0
    return found


def _plain(rgb):
    """pixels with nothing round them: within two steps of tone of all their neighbours"""
    light = luma(rgb)
    apart = np.zeros(light.shape)
    for axis in (0, 1):
        for step in (1, -1):
            apart = np.maximum(apart, np.abs(light - np.roll(light, step, axis)))
    return apart <= 5


def _covered(hits, wide, tall):
    """every pixel of the windows that hit, by their corners"""
    full = np.zeros((hits.shape[0] + tall - 1, hits.shape[1] + wide - 1), dtype=np.int32)
    ys, xs = np.nonzero(hits)
    for y, x in zip(ys, xs):
        full[y : y + tall, x : x + wide] = 1
    return full > 0


def empty(screen, sky):
    """fields of a screen with nothing in them, and near-black ones; `sky` is where its plate shows"""
    wide, tall = EMPTY
    area = wide * tall
    tests = (
        ('empty', _plain(screen['played']) & ~sky, 0.97, 'field of one or two tones'),
        ('near black', luma(screen['played']) < NIGHT, 0.93, 'near-black field'),
    )
    for kind, mask, least, what in tests:
        for field in islands(_covered(box_sum(mask, wide, tall) >= least * area, wide, tall)):
            x0, y0, x1, y1 = field['box']
            said = f'{what}, {field["area"]} px'
            yield {'kind': kind, 'box': field['box'], 'score': 8 * (field['area'] / area) ** 0.5 * 3, 'what': said}


def sky_of(screen, plates):
    """where a screen shows its sky: a clear sky may be of one tone"""
    sky = np.zeros((SCREEN[1], SCREEN[0]), dtype=bool)
    for plate in plates:
        plate.mark(screen, sky)
    return sky


def barest(zone):
    """what the emptiest, the darkest and the busiest window of the zone come to, faults or not"""
    wide, tall = EMPTY
    plates = [layer for layer in zone.layers if layer.plane == 'plate']
    best = {'bare': (0, 0, 0), 'near black': (0, 0, 0)}
    for screen in zone.screens:
        bare = _plain(screen['played']) & ~sky_of(screen, plates)
        for name, mask in (('bare', bare), ('near black', luma(screen['played']) < NIGHT)):
            share = box_sum(mask, wide, tall) / (wide * tall)
            y, x = map(int, np.unravel_index(share.argmax(), share.shape))
            best[name] = max(best[name], (float(share[y, x]), screen['camera'] + x, y))
    said = 'the most {} window of 48 x 32: {:.0f}% at x {} y {}'
    return [said.format(name, 100 * share, x, y) for name, (share, x, y) in best.items() if zone.screens]
