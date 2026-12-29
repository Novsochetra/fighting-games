"""The stream of bats as a river: a dense heart that winds, edges that fray into loose wisps, many small bats and
few large, some that glide while the others beat. A sheet for each plane, laid out as pb_stream_band.py lays
its own: six beats under one another, each row head, body and tail.

    python pb_zone_deep_river.py [trial folder]    # writes fx/river-far.png, river-back.png, river-mid.png
"""
import sys

import numpy as np
from PIL import Image

from pb_art import save
from pb_stream_band import BEATS, CUTS, indexed
from pb_stream_bats import hazed, speck_beat
from pb_zone_deep_bats import AWAY, FAR, NEAR, beat_of

PALE_AIR = (70, 96, 104)
# widths of head, body, tail; the sheet's height a beat; the row its bed runs along and how far it winds; how
# many rows its heart takes at its thinnest and thickest; bats to 100 px; how near two may come
PLANES = {
    'far': {'widths': (192, 512, 160), 'rows': 112, 'bed': 50, 'swing': 17, 'heart': (3, 11), 'thick': 180, 'near': 3.2,
            'seed': 3},
    'back': {'widths': (224, 576, 224), 'rows': 136, 'bed': 66, 'swing': 20, 'heart': (4, 15), 'thick': 92, 'near': 4.6,
             'seed': 8},
    'mid': {'widths': (256, 640, 256), 'rows': 144, 'bed': 82, 'swing': 19, 'heart': (4, 16), 'thick': 28, 'near': 8,
            'seed': 15},
}
# (six pictures, how many of the bats wear them), the nearest last so they lie on top
LOOKS = {
    'far': lambda: [(hazed(speck_beat(), PALE_AIR, 0.4), 0.55), (speck_beat(), 0.45)],
    'back': lambda: [(beat_of(12, FAR), 0.4), (beat_of(15, AWAY), 0.45), (beat_of(19, AWAY), 0.15)],
    'mid': lambda: [(beat_of(18, AWAY), 0.5), (beat_of(23, NEAR), 0.43), (beat_of(36, NEAR), 0.07)],
}
# one bat in five only sails, its wings level
GLIDE = (2, 2, 2, 3, 2, 2)
FRAYED = 0.16


def bed_at(x, plan):
    turn = x / plan['widths'][1] * 2 * np.pi

    return plan['bed'] + plan['swing'] * (0.75 * np.sin(turn + 0.6) + 0.45 * np.sin(2 * turn + 2.1))


def heart_at(x, plan):
    turn = x / plan['widths'][1] * 2 * np.pi
    low, high = plan['heart']

    return low + (high - low) * (0.5 + 0.5 * np.sin(3 * turn + 1.3) * np.sin(turn + 0.4))


def poured(rng, plan, span, density):
    """Bats along `span`, as many at each spot as `density` (0 to 1) lets in."""
    first, last = span
    spots = []
    for _ in range(round((last - first) * plan['thick'] / 100 * 3)):
        x = rng.uniform(first, last)
        if rng.random() < density(x) * (0.55 + 0.45 * np.sin(x / 23 + 2 * np.sin(x / 61))) + 0.08:
            loose = 2.6 if rng.random() < FRAYED else 1
            spots.append((x, bed_at(x, plan) + rng.normal(0, heart_at(x, plan) * 0.62 * loose)))

    return spots


def apart(spots, near):
    kept = []
    for x, y in spots:
        if all((x - kept_x) ** 2 + ((y - kept_y) * 1.6) ** 2 > near ** 2 for kept_x, kept_y in kept[-400:]):
            kept.append((x, y))

    return kept


def bat_at(rng, spot, looks, plan):
    share = np.array([share for _, share in looks])

    return {'x': spot[0], 'y': float(np.clip(spot[1], 14, plan['rows'] - 22)), 'phase': int(rng.integers(BEATS)),
            'look': int(rng.choice(len(looks), p=share / share.sum())), 'glides': rng.random() < 0.2,
            'bob': rng.uniform(0, 2 * np.pi)}


def off_the_cuts(bats, looks, plan):
    """No bat lies across a quarter of the body, where the tail may be laid on; each steps aside by itself."""
    head, body, _ = plan['widths']
    step = body // CUTS
    for bat in bats:
        pictures = looks[bat['look']][0]
        before = max(nose for _, (nose, _) in pictures)
        after = max(picture.width - nose for picture, (nose, _) in pictures)
        cut = head + round((bat['x'] - head) / step) * step
        if cut - after < bat['x'] < cut + before:
            bat['x'] = cut - after if bat['x'] + (after - before) / 2 < cut else cut + before
        bat['x'] = min(max(bat['x'], before), sum(plan['widths']) - after - 1)

    return bats


def river(rng, plan, looks):
    head, body, tail = plan['widths']
    end = head + body
    front = poured(rng, {**plan, 'thick': plan['thick'] * 0.8}, (12, head), lambda x: (x / head) ** 1.6)
    middle = poured(rng, plan, (head, end), lambda x: 0.9)
    back = poured(rng, {**plan, 'thick': plan['thick'] * 0.8}, (end, end + tail - 30), lambda x: (1 - (x - end) / tail) ** 1.8)
    # the bed is counted from the body's own start
    spots = [(x, y) for part in (front, middle, back) for x, y in apart(part, plan['near'])]

    return off_the_cuts([bat_at(rng, spot, looks, plan) for spot in spots], looks, plan)


def row_of(plan, bats, looks, beat):
    out = Image.new('RGBA', (sum(plan['widths']), plan['rows']))
    for bat in sorted(bats, key=lambda one: one['look']):
        at = (bat['phase'] + beat) % BEATS
        picture, (nose_x, nose_y) = looks[bat['look']][0][GLIDE[at] if bat['glides'] else at]
        sway = np.sin(beat / BEATS * 2 * np.pi + bat['bob'])
        x, y = round(bat['x']) - nose_x, round(bat['y'] + sway * 1.1) - nose_y
        out.alpha_composite(picture, (max(0, x), max(0, y)), (max(0, -x), max(0, -y)))

    return out


def sheet_of(name):
    plan, looks = PLANES[name], LOOKS[name]()
    bats = river(np.random.default_rng(plan['seed']), plan, looks)
    out = Image.new('RGBA', (sum(plan['widths']), plan['rows'] * BEATS))
    for beat in range(BEATS):
        out.alpha_composite(row_of(plan, bats, looks, beat), (0, beat * plan['rows']))

    return out, len(bats)


if __name__ == '__main__':
    folder = f'{sys.argv[1]}/' if len(sys.argv) > 1 else 'fx/'
    for name in PLANES:
        drawn, count = sheet_of(name)
        out = save(indexed(drawn), f'{folder}river-{name}.png')
        print(name, drawn.size, count, 'bats', out.stat().st_size // 1024, 'KB')
