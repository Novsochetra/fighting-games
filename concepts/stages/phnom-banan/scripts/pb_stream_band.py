"""The stream itself, a sheet for each plane: six beats of the wing under one another, each row the
stream's head, its body (which meets itself end to end) and its tail, left to right. Each bat keeps
its place in the sheet and its own phase, so the game lays the whole river of them in a few blits.

    ~/flux3-env/bin/python pb_stream_band.py [trial folder]
"""
import sys

import numpy as np
from PIL import Image

from pb_art import save
from pb_stream_bats import beat, hazed, plain, speck_beat

BEATS = 6
CUTS = 4
SLATE_AIR = (44, 60, 70)
PALE_AIR = (70, 90, 98)

# head, body, tail: widths; rows: the sheet's height a beat; apart: the least way between two bats
PLANES = {
    'far': {
        **{'widths': (192, 512, 160), 'rows': 112, 'flocks': 16, 'apart': 7},
        **{'long': (70, 150), 'high': (10, 22), 'swing': 0.17, 'stray': 0.11, 'seed': 5},
    },
    'back': {
        **{'widths': (224, 576, 224), 'rows': 136, 'flocks': 12, 'apart': 11},
        **{'long': (90, 180), 'high': (13, 27), 'swing': 0.2, 'stray': 0.1, 'seed': 11},
    },
    'mid': {
        **{'widths': (256, 640, 256), 'rows': 144, 'flocks': 9, 'apart': 19},
        **{'long': (110, 210), 'high': (15, 33), 'swing': 0.2, 'stray': 0.09, 'seed': 24},
    },
}


def looks_of(plane):
    """Each plane's own bats, near ones first: the ones behind them sink into the dark air."""
    if plane == 'far':
        return [speck_beat(), hazed(speck_beat(), PALE_AIR, 0.45)]

    if plane == 'back':
        return [plain(beat('back')), hazed(plain(beat('back')), SLATE_AIR, 0.3), hazed(plain(beat('back')), SLATE_AIR, 0.55)]

    return [beat('mid'), hazed(plain(beat('mid')), SLATE_AIR, 0.08), hazed(plain(beat('mid')), SLATE_AIR, 0.42)]


def middle_at(x, plan):
    """The bed of the river of bats: it winds up and down, once and twice over its own length."""
    rows = plan['rows']
    turn = x / plan['widths'][1] * 2 * np.pi
    swing = rows * plan['swing']

    return rows * 0.5 + swing * np.sin(turn + 0.6) + swing * 0.45 * np.sin(2 * turn + 2.1)


def flock(rng, centre, size, apart):
    """A lens of bats, thick at its head and drawn out behind, none on top of another."""
    long, high = size
    placed = []
    for _ in range(900):
        along = rng.beta(1.5, 2.2)
        half = high * np.sin(np.pi * min(1, along * 1.35 + 0.12)) ** 0.8 * (1 - 0.55 * along)
        spot = (centre[0] + (along - 0.5) * long, centre[1] + rng.uniform(-1, 1) * half)
        if all((spot[0] - x) ** 2 + ((spot[1] - y) * 1.5) ** 2 > apart ** 2 for x, y in placed):
            placed.append(spot)

    return placed


def one_bat(rng, spot, looks, rows):
    return {
        'x': spot[0],
        'y': float(np.clip(spot[1], 16, rows - 12)),
        'phase': int(rng.integers(BEATS)),
        'look': int(rng.choice(len(looks), p=[0.42, 0.58] if len(looks) == 2 else [0.36, 0.34, 0.3])),
        'bob': rng.uniform(0, 2 * np.pi),
    }


def body_bats(rng, plan, looks):
    body = plan['widths'][1]
    bats = []
    for i in range(plan['flocks']):
        x = (i + rng.uniform(0.15, 0.85)) * body / plan['flocks']
        y = middle_at(x, plan) + rng.normal(0, plan['rows'] * plan['stray'])
        size = (rng.uniform(*plan['long']), rng.uniform(*plan['high']))
        bats += [one_bat(rng, (at % body, row), looks, plan['rows']) for at, row in flock(rng, (x, y), size, plan['apart'])]

    return bats


def end_bats(rng, plan, looks, head):
    """The head comes to a point and is thin in front; the tail thins out behind."""
    width = plan['widths'][0 if head else 2]
    wide = looks[0][2][0].width
    bats = []
    for _ in range(round(plan['flocks'] * 1.7)):
        along = rng.beta(2.6, 1.0) if head else rng.beta(1.0, 2.6)
        x = along * (width - wide * 2) + (wide * 0.3 if head else wide)
        near = along if head else 1 - along
        y = middle_at(x - width if head else x, plan) + rng.normal(0, plan['rows'] * (0.05 + plan['stray'] * near))
        size = (plan['long'][0] * (0.35 + 0.5 * near), plan['high'][0] * (0.3 + 0.7 * near))
        for at, row in flock(rng, (x, y), size, plan['apart'] * (1.7 - 0.6 * near)):
            if wide * 0.3 <= at < width - wide - 1:
                bats.append(one_bat(rng, (at, row), looks, plan['rows']))

    return bats


def thinned(bats, apart):
    kept = []
    for bat in bats:
        if all((bat['x'] - other['x']) ** 2 + ((bat['y'] - other['y']) * 1.5) ** 2 > (apart * 0.72) ** 2 for other in kept):
            kept.append(bat)

    return kept


def off_the_cuts(bats, looks, body):
    """Every quarter of the body is a column no bat crosses, so the tail can be laid on there, and the
    body can meet itself, without one being sliced."""
    before = max(nose_x for _, (nose_x, _) in looks[0])
    after = max(picture.width - nose_x for picture, (nose_x, _) in looks[0])
    apart = body // CUTS
    for bat in bats:
        cut = round((bat['x'] + (after - before) / 2) / apart) * apart
        if cut - after < bat['x'] < cut + before:
            bat['x'] = cut - after if bat['x'] < cut - (after - before) / 2 else cut + before
        bat['x'] = min(max(bat['x'], before), body - after)

    return bats


def laid_bats(rng, plan, looks):
    head, body, tail = plan['widths']
    middle = off_the_cuts(thinned(body_bats(rng, plan, looks), plan['apart']), looks, body)
    front = thinned(end_bats(rng, plan, looks, True), plan['apart'])
    back = [{**bat, 'x': head + body + bat['x']} for bat in thinned(end_bats(rng, plan, looks, False), plan['apart'])]
    around = [{**bat, 'x': head + bat['x']} for bat in middle]

    return sorted(front + around + back, key=lambda bat: -bat['look'])


def row_of(plan, bats, looks, at_beat):
    out = Image.new('RGBA', (sum(plan['widths']) + 80, plan['rows']))
    for bat in bats:
        picture, (nose_x, nose_y) = looks[bat['look']][(bat['phase'] + at_beat) % BEATS]
        sway = np.sin(at_beat / BEATS * 2 * np.pi + bat['bob'])
        x, y = round(bat['x']) - nose_x, round(bat['y'] + sway * 0.8) - nose_y
        out.alpha_composite(picture, (max(0, x), max(0, y)), (max(0, -x), max(0, -y)))

    return out.crop((0, 0, sum(plan['widths']), plan['rows']))


def sheet_of(plane):
    plan = PLANES[plane]
    rng = np.random.default_rng(plan['seed'])
    looks = looks_of(plane)
    bats = laid_bats(rng, plan, looks)
    sheet = Image.new('RGBA', (sum(plan['widths']), plan['rows'] * BEATS))
    for at_beat in range(BEATS):
        sheet.alpha_composite(row_of(plan, bats, looks, at_beat), (0, at_beat * plan['rows']))

    return sheet, len(bats)


def indexed(picture):
    """The same pixels as a file of one palette, a third of the size."""
    colours, inverse = np.unique(np.asarray(picture).reshape(-1, 4), axis=0, return_inverse=True)
    out = Image.fromarray(inverse.reshape(picture.height, picture.width).astype(np.uint8), 'P')
    out.putpalette(colours[:, :3].astype(np.uint8).tobytes())
    out.info['transparency'] = bytes(colours[:, 3].astype(np.uint8))

    return out


if __name__ == '__main__':
    for name in PLANES:
        drawn, count = sheet_of(name)
        colours = len(np.unique(np.asarray(drawn).reshape(-1, 4), axis=0))
        out = save(indexed(drawn), f'{sys.argv[1]}/stream-{name}.png' if len(sys.argv) > 1 else f'fx/stream-{name}.png')
        print(name, drawn.size, count, 'bats', colours, 'colours', out.stat().st_size // 1024, 'KB')
