"""The set pieces that stand on the terrain behind the fighters (build spec 1.2, 3.2, 4.2, 6.2),
written as tile dressing (`dress/<name>.png`, world pixels, standing on their last row).

Each is cut from its sheet by piece index or by a box in the painting's own pixels, scaled to the
height the spec gives it (world pixels), hazed where the spec says, folded toward the ramps, and
given a 1 px rim of the zone's light on its right edges. Pieces that read as a flag or a sign are
never cut (the hide on a frame, the bamboo pole, the red kite).
"""
from PIL import Image

from pv_cut import despeckled, fold, hazed, keyed, resized, rim_lit, rusted, sheet_pieces, standing_pieces, trimmed
from ramps import toward_ramps

RIM = {'foot': (244, 184, 96), 'stairs': (242, 160, 60), 'causeway': (242, 132, 60), 'edge': (255, 176, 80)}
AIR = (244, 184, 120)
# name: (sheet, how to find it, height in world pixels, zone, haze, mirrored)
PIECES = {
    'trailhead': ('pv-foot-mid', ('standing', 1, 40), 50, 'foot', 0.1, False),
    'termite': ('pv-foot-near', ('standing', 1, 20), 50, 'foot', 0.0, False),
    'boulders-pair': ('pv-foot-boulders-fix', ('piece', 2), 60, 'foot', 0.0, False),
    'slab': ('pv-foot-boulders-fix', ('piece', 0), 38, 'foot', 0.0, False),
    'supply': ('pv-foot-near', ('standing', 3, 20), 46, 'foot', 0.0, False),
    'cart': ('pv-foot-near', ('standing', 4, 20), 36, 'foot', 0.0, False),
    'cold-fire': ('pv-tile-story-raiders', ('piece', 5), 19, 'foot', 0.0, False),
    'cache': ('pv-tile-story-raiders', ('piece', 2), 27, 'foot', 0.0, False),
    'dock': ('pv-basket-dock', ('piece', 0), 63, 'foot', 0.0, False),
    'signal-post': ('pv-lift-signal', ('piece', 0), 40, 'foot', 0.0, False),
    'signal-post-lit': ('pv-lift-signal', ('piece', 1), 40, 'foot', 0.0, False),
    'gong': ('pv-lift-signal', ('piece', 2), 36, 'foot', 0.0, False),
    'gong-struck': ('pv-lift-signal', ('piece', 3), 36, 'foot', 0.0, False),
    'winch': ('pv-winch', ('piece', 0), 88, 'stairs', 0.0, False),
    'winch-broken': ('pv-winch', ('piece', 1), 86, 'stairs', 0.0, False),
    'rim-eggs': ('pv-cliff-rim-b', ('box', (140, 215, 400, 378)), 34, 'stairs', 0.0, False),
    'rim-frangipani': ('pv-cliff-rim-b', ('box', (860, 50, 1150, 378)), 70, 'stairs', 0.0, False),
    'lotus-post': ('pv-stairs-near', ('standing', 6, 10), 42, 'stairs', 0.0, False),
    'gate-open': ('pv-gate-open', ('piece', 0), 95, 'stairs', 0.12, False),
    'gate-great': ('pv-gate-great', ('piece', 0), 110, 'stairs', 0.1, False),
    'lion': ('pv-stairs-near', ('standing', 2, 10), 34, 'stairs', 0.0, False),
    'dead-tree': ('pv-stairs-near', ('standing', 4, 10), 60, 'stairs', 0.0, False),
    'gable': ('pv-stairs-near', ('standing', 5, 10), 24, 'stairs', 0.0, False),
    'frangipani': ('pv-stairs-near', ('standing', 0, 10), 80, 'stairs', 0.0, False),
    'naga-end-small': ('pv-stairs-near', ('standing', 1, 10), 34, 'stairs', 0.0, False),
    'gallows': ('pv-hoist-load', ('piece', 1), 75, 'stairs', 0.0, True),
    'altar': ('pv-tile-story-offerings', ('piece', 0), 34, 'stairs', 0.0, False),
    'tray': ('pv-tile-story-offerings', ('piece', 1), 22, 'stairs', 0.0, False),
    'naga-left': ('pv-naga-heads', ('piece', 0), 44, 'causeway', 0.0, False),
    'naga-right': ('pv-naga-heads', ('piece', 1), 44, 'causeway', 0.0, False),
    'brazier-bowl': ('pv-tile-braziers', ('piece', 4), 24, 'causeway', 0.0, False),
    'wreck-cart': ('pv-wrecks', ('piece', 0), 30, 'causeway', 0.0, False),
    'wreck-crane': ('pv-wrecks', ('piece', 3), 36, 'causeway', 0.0, False),
    'shrine': ('pv-causeway-near', ('standing', 8, 12), 26, 'causeway', 0.0, False),
    'causeway-frangipani': ('pv-causeway-near', ('standing', 9, 12), 76, 'causeway', 0.0, False),
    'tent': ('pv-raider-camp', ('piece', 0), 34, 'causeway', 0.0, False),
    'kite-rack': ('pv-raider-camp', ('piece', 1), 40, 'causeway', 0.0, False),
    'kite-winch': ('pv-raider-camp', ('piece', 2), 36, 'causeway', 0.0, False),
    'fire-ring': ('pv-raider-camp', ('piece', 3), 22, 'causeway', 0.0, False),
    'scaffold-foot': ('pv-scaffold-base', ('box', (860, 40, 1300, 662)), 62, 'causeway', 0.0, False),
    'sanctuary': ('pv-edge-sanctuary', ('solid', 0), 110, 'edge', 0.1, False),
    'edge-boulder': ('pv-edge-props', ('piece', 0), 30, 'edge', 0.0, False),
    'edge-gable': ('pv-edge-props', ('piece', 1), 26, 'edge', 0.0, False),
    'edge-tree': ('pv-edge-props', ('piece', 2), 44, 'edge', 0.0, False),
    'edge-winch': ('pv-edge-props', ('piece', 3), 40, 'edge', 0.0, False),
    'weapon-rack': ('pv-edge-props', ('piece', 4), 38, 'edge', 0.0, False),
    'spirit-house': ('pv-edge-props', ('piece', 5), 34, 'edge', 0.0, False),
    'lantern-post': ('pv-edge-props', ('piece', 6), 40, 'edge', 0.0, False),
    'kite-wreck': ('pv-edge-props', ('piece', 7), 22, 'edge', 0.0, False),
}


def found(sheet, how):
    kind, *where = how
    if kind == 'piece':
        return sheet_pieces(sheet)[where[0]][1]
    if kind == 'standing':
        return standing_pieces(sheet, ground_rows=where[1], join=1)[where[0]]
    if kind == 'box':
        return trimmed(keyed(sheet, where[0]))

    return trimmed(despeckled(keyed(sheet), 200))


def piece(spec):
    sheet, how, height, zone, haze, mirror = spec
    source = trimmed(found(sheet, how))
    small = despeckled(trimmed(resized(source, height / source.height)), 3)
    small = small.transpose(Image.Transpose.FLIP_LEFT_RIGHT) if mirror else small
    small = hazed(small, haze, AIR) if haze else small

    return toward_ramps(fold(rim_lit(rusted(small), RIM[zone], ring=0), 40), 0.2)


def pieces():
    return {name: piece(spec) for name, spec in PIECES.items()}
