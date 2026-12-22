"""The big things that stand on the play plane behind the fight (`dress/<name>.png`, `sink: 3`), each
whole, a step paler and cooler than the raiders: towers, walls, gates, trees, the raiders' works.

    python3 sp_dress_sets.py [--look]
"""
from PIL import Image

from sp_dress_kit import ZONES, biggest, clean, cut, folded, grounded, main, reduced, sized, strawed, toned, trimmed
from sp_trees import GOLD, OLIVE, fig_tree, masked, rows_kept, tall_tree

HAZE = (206, 206, 186)
# the hoist's gear was painted steel blue: it is old timber
WOOD = ((128, 92, 58), 0.32)
MIRROR = Image.Transpose.FLIP_LEFT_RIGHT


def behind(image, zone, *, haze=0.1, sat=0.72, light=0.97, colours=28, straw=False, wash=None, **size):
    # a landmark steps back from the fight: thinner colour and a little of the day's air over it
    air = ZONES[zone]
    image = toned(toned(image, sat, light, air['air'], air['share']), air=HAZE, share=haze)
    image = toned(image, air=wash[0], share=wash[1]) if wash else image
    image = strawed(image) if straw else image

    return folded(clean(trimmed(sized(image, **size))), colours)


def whole_of(sheet, box, zone, *, join=1, **look):
    return behind(cut(sheet, box, join=join), zone, **look)


def palace_wall(panels, height):
    # one painted panel laid again and again between its own pilasters: the fourth was in shade
    sheet = cut('sp-wall-palace', (0, 100, 1568, 570), whole=True)
    pixel = 1568 / sheet.width
    panel = sheet.crop((round(385 / pixel), 0, round(769 / pixel), sheet.height))
    post = sheet.crop((round(769 / pixel), 0, round(806 / pixel), sheet.height))
    out = Image.new('RGBA', (panel.width * panels + post.width, sheet.height))
    for i in range(panels):
        out.paste(panel, (i * panel.width, 0))

    out.paste(post, (panels * panel.width, 0))

    return behind(out, 'mo', height=height, haze=0.14, sat=0.68, light=1.02)


def laterite_wall():
    # the enclosure's end painted once, its other end its mirror
    half = cut('sp-moat-near', (0, 430, 308, 621), whole=True)
    out = Image.new('RGBA', (half.width * 2, half.height))
    out.paste(half.transpose(MIRROR), (0, 0))
    out.paste(half, (half.width, 0))

    return behind(out, 'mo', haze=0.08)


def small_tower():
    # the next tree's crown leans into this one's box
    sheet = cut('sp-moat-mid', (0, 228, 366, 672), whole=True)
    pixel = 444 / sheet.height
    alone = masked(sheet, (round(346 / pixel), 0, sheet.width, round(172 / pixel)), (round(356 / pixel), 0, sheet.width, round(330 / pixel)))

    return behind(biggest(alone, 0), 'mo', haze=0.14)


def forest_tree(tones, **shape):
    return behind(tall_tree(tones, **shape), 'fo', haze=0.08, sat=0.85)


def gateway(span=84, tall=73):
    # the painted gate widened: its own two posts under a lintel laid from its left and right halves
    gate = cut('sp-terrace-props', (945, 207, 1318, 707), whole=True, leaves=False)
    lintel = gate.crop((0, 0, gate.width, 14))
    post = 20
    out = Image.new('RGBA', (span, gate.height))
    half = span // 2
    out.paste(lintel.crop((0, 0, half, 14)), (0, 0))
    out.paste(lintel.crop((lintel.width - (span - half), 0, lintel.width, 14)), (half, 0))
    out.paste(gate.crop((0, 14, post, gate.height)), (0, 14))
    out.paste(gate.crop((gate.width - post, 14, gate.width, gate.height)), (span - post, 14))

    return behind(rows_kept(out, tall, 40), 'te', haze=0.04, light=0.94, colours=20)


def scaffold():
    # six rises of 8 px, a tread every 16: laid over a stair of the ground's own steps
    ramp = cut('sp-scaffold-r2b', (105, 16, 1280, 752), whole=True)
    small = trimmed(reduced(ramp, 114, 60, cover=0.42))

    return folded(clean(toned(small, 0.9, 0.96, (196, 152, 90), 0.34)))


def arch(width, height):
    # the drain's stepped arch between as much of its wall as is asked, courses taken out of its foot
    wall = cut('sp-tile-moat-piers', (137, 207, 1238, 562), whole=True)
    middle = 99
    part = wall.crop((middle - width // 2, 0, middle + width // 2, wall.height))

    return behind(rows_kept(part, height, 33), 'mo', haze=0.04, colours=16)


SHOW = {
    'tower-octagon': (('sp-tower-octagon-b', None, 'mo'), dict(height=158, haze=0.12)),
    'tower-fig': (('sp-tower-fig', (150, 38, 869, 985), 'fi'), dict(height=140, haze=0.08, sat=0.8)),
    'tower-old': (('sp-fig-mid-r2b', (24, 44, 378, 672), 'fi'), dict(height=132, haze=0.1)),
    'tower-lone': (('sp-forest-mid', (976, 278, 1185, 672), 'fo'), dict(haze=0.1)),
    'tower-stump': (('sp-ravine-near', (30, 172, 281, 622), 'ra'), dict(haze=0.08)),
    'north-gate': (('sp-moat-near', (328, 242, 600, 621), 'mo'), dict(haze=0.08)),
    'shell-scaffold': (('sp-moat-near', (1189, 176, 1568, 621), 'mo'), dict(join=0, haze=0.08)),
    'kapok': (('sp-moat-near', (800, 80, 1285, 621), 'mo'), dict(join=0, haze=0.06, sat=0.85)),
    'tree-round': (('sp-terrace-mid', (629, 126, 1100, 458), 'te'), dict(haze=0.08, sat=0.8, light=1.04)),
    'tree-nests': (('sp-ravine-near', (525, 158, 808, 622), 'ra'), dict(haze=0.06)),
    'tree-snag': (('sp-ride-passing-r2', (896, 188, 1082, 579), 'mo'), dict(haze=0.06)),
    'bamboo-clump': (('sp-ravine-near', (951, 112, 1262, 622), 'ra'), dict(haze=0.05, sat=0.85, straw=True)),
    'bamboo-tall': (('sp-forest-mid', (617, 1, 974, 672), 'fo'), dict(haze=0.08, sat=0.8, straw=True)),
    'termite-tower': (('sp-forest-mid', (306, 123, 652, 672), 'fo'), dict(haze=0.06, height=104)),
    'palms': (('sp-moat-mid', (996, 221, 1270, 672), 'mo'), dict(haze=0.1, sat=0.8)),
    'tripod': (('sp-fig-near', (1076, 69, 1327, 592), 'fi'), dict(height=72, haze=0.02, colours=16)),
    'wheel-spoked': (('sp-hoist-gear', (47, 440, 328, 724), 'di'), dict(height=34, haze=0, colours=16, wash=WOOD)),
    'capstan': (('sp-hoist-gear', (48, 50, 469, 387), 'di'), dict(height=40, haze=0, colours=16, wash=WOOD)),
    'rope-drum': (('sp-hoist-gear', (489, 43, 861, 387), 'di'), dict(height=38, haze=0, colours=16, wash=WOOD)),
    'root-arch-a': (('sp-tile-fig-roots', (38, 54, 363, 336), 'fi'), dict(haze=0.06, sat=0.6, colours=16)),
    'root-arch-b': (('sp-tile-fig-roots', (391, 27, 673, 336), 'fi'), dict(haze=0.06, sat=0.6, colours=16)),
    'root-arch-c': (('sp-tile-fig-roots', (49, 432, 327, 714), 'fi'), dict(haze=0.06, sat=0.6, colours=16)),
    'root-column': (('sp-tile-fig-roots', (673, 385, 839, 714), 'fi'), dict(haze=0.06, sat=0.6, colours=16)),
    'root-column-dark': (('sp-tile-fig-roots', (673, 385, 839, 714), 'di'), dict(haze=0, sat=0.5, light=0.62, colours=16, wash=WOOD)),
    'brick-pyramid': (('sp-hide-fig-r2b', (28, 170, 390, 610), 'fi'), dict(height=48, haze=0.05, colours=16)),
    'sledge-load': (('sp-ravine-near', (1200, 459, 1532, 622), 'ra'), dict(haze=0.02, colours=16)),
    'stone-frame': (('sp-fig-mid-r2b', (404, 318, 688, 672), 'fi'), dict(height=84, haze=0.05, colours=20)),
}

BUILT = {
    'tower-small': small_tower,
    'palace-wall': lambda: palace_wall(6, 48),
    'palace-wall-tall': lambda: palace_wall(5, 64),
    'laterite-wall': laterite_wall,
    'laterite-arch': lambda: arch(160, 64),
    'laterite-arch-64': lambda: arch(64, 48),
    'laterite-arch-64-low': lambda: arch(64, 40),
    'tree-fig': lambda: behind(fig_tree(), 'fi', height=176, haze=0.06, sat=0.82),
    'tree-tall-a': lambda: forest_tree(GOLD),
    'tree-tall-b': lambda: forest_tree(OLIVE, flip=True, height=132, width=136, flap=(69, 19)),
    'tree-tall-c': lambda: forest_tree(GOLD, flip=True, height=140, width=112),
    'gateway': gateway,
    'scaffold-ramp': scaffold,
}
ZONE = {'tower': 'mo', 'palace': 'mo', 'laterite': 'mo', 'tree-fig': 'fi', 'tree-tall': 'fo', 'gateway': 'te', 'scaffold': 'fi'}

# these stand in the moat, where no shadow lies and no grass grows
IN_WATER = {'laterite-arch', 'laterite-arch-64', 'laterite-arch-64-low'}


def build():
    out = {name: (whole_of(*where, **look), where[2]) for name, (where, look) in SHOW.items()}
    for name, make in BUILT.items():
        out[name] = (make(), next(zone for start, zone in ZONE.items() if name.startswith(start)))

    return {name: image if name in IN_WATER else grounded(image, zone, name, thick=1.4) for name, (image, zone) in out.items()}


if __name__ == '__main__':
    main(build, 'sets', scale=2)
