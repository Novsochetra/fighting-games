"""The Floating Market's pieces, cut from their paintings and put through Pixelize on one sheet, so they share one set of colours.

    PYTHONDONTWRITEBYTECODE=1 ~/flux3-env/bin/python ts_market_pieces.py
"""
from ts_art import MISSION, graded
from ts_cut import cut, more_light_in
from ts_one_sheet import pixelized

OUT = MISSION / 'art/market'
# three sheets: on one, the lamp light, the greens and the hot orange of the alien plate go under in the wood
SHEETS = {'wood': ('barge', 48), 'alien': ('plate', 24), 'small': ('pot-lamp', 40)}
# the painted red is louder than the evening
DUSK = {'multiply': (0.94, 0.97, 0.96), 'saturation': 0.92}
# the seam of the alien plate stays hot
HOT = {'multiply': (0.95, 0.96, 0.98), 'saturation': 1.15}
ALIEN = ('plate', 'plate-small')
# the barge's upper deck is open here, and the wall under it was left with a bare edge: it gets the deck's own beam
OPEN, BEAM, IN_SHADE = (968, 544, 1136, 562), (720, 528), 0.62
CUTS = {
    # name: painting, box in it, painted pixels in a game pixel
    'barge': ('barge', (8, 88, 1524, 948), 4.5),
    'raft-long': ('rafts', (72, 148, 1464, 336), 6),
    'raft-high': ('rafts', (860, 432, 1468, 904), 5.6),
    'raft-short': ('rafts', (100, 476, 720, 644), 6),
    'raft-broken': ('rafts', (24, 788, 768, 952), 6),
    'stall': ('stalls', (20, 16, 684, 512), 6),
    'noodle-boat': ('stalls', (712, 112, 1516, 464), 5.6),
    'lantern-pole': ('stalls', (956, 504, 1144, 1004), 6),
    'crates': ('stalls', (196, 648, 688, 972), 6.5),
    'plate': ('plate', (16, 148, 1052, 964), 7.4),
    'plate-small': ('plate', (1068, 668, 1500, 960), 7.4),
    'pot-lamp': ('things', (36, 12, 172, 256), 8.5),
    'oil-lamp': ('things', (236, 12, 348, 264), 8.5),
    'bananas': ('things', (592, 12, 784, 280), 9),
    'lamps': ('things', (852, 52, 1500, 232), 6),
    'cat-sits': ('things', (1032, 276, 1160, 464), 8),
    'dog': ('things', (1256, 292, 1484, 464), 7.5),
    'mangoes': ('things', (24, 296, 300, 464), 9),
    'crabs': ('things', (368, 300, 652, 468), 9),
    'cat': ('things', (720, 364, 948, 460), 7.5),
    'hens': ('things', (16, 496, 332, 716), 8),
    'pots': ('things', (816, 500, 1000, 712), 8),
    'hats': ('things', (368, 512, 768, 712), 9),
    'mat': ('things', (1060, 588, 1516, 712), 9),
    'bucket': ('things', (408, 724, 712, 1012), 9),
    'drum': ('things', (120, 744, 308, 1012), 8),
    'plants': ('things', (804, 808, 1380, 976), 7),
}

HOLD = (128, 538, 1404, 788)


def beamed(whole):
    left, top, right, foot = OPEN
    x, y = BEAM
    beam = whole.crop((x, y, x + right - left, y + foot - top))
    shaded = graded(beam, multiply=(IN_SHADE,) * 3)
    out = whole.copy()
    out.paste(shaded, (left, top))

    return more_light_in(out, HOLD)


def part(name):
    return cut('market', *CUTS[name], HOT if name in ALIEN else DUSK, beamed if name == 'barge' else None)


if __name__ == '__main__':
    names = list(CUTS)
    parts = [part(name) for name in names]
    starts = [names.index(first) for first, _ in SHEETS.values()] + [len(names)]
    made = []
    for (sheet, (_, colours)), start, end in zip(SHEETS.items(), starts, starts[1:]):
        made += pixelized(f'market-{sheet}', parts[start:end], colours)
    OUT.mkdir(parents=True, exist_ok=True)
    for name, picture in zip(CUTS, made):
        picture.save(OUT / f'{name}.png', optimize=True)
        print(name, picture.size)
