"""The Deep's painted dressing: the diggers' tools, sacks, tubs, lamps, the windlass at the hoist's
foot. Wood turns a warm umber and rock a slate blue, so one torch colour lights it all.
"""

from pb_dress_cave_flame import lit
from pb_dress_cave_tools import canvas, cut, hsv_rgb, mapped, moving, still


def umbered(rgb, hue_share, sat, value):
    hue = hue_share * 360
    if value < 0.11 or sat < 0.08:
        return rgb
    if 30 <= hue < 70:
        return hsv_rgb(32 if value > 0.45 else 24, min(1, sat * 1.05), value)
    if 70 <= hue < 175:
        return hsv_rgb(208, sat * 0.7, value)

    return rgb


def tool(index):
    return mapped(cut('tile-deep-dress', index, 180), umbered)


def near(index):
    return mapped(cut('deep-near', index, 260), umbered)


def tools():
    names = ('dp-rope-coil', 'dp-spoil-spade', 'dp-barrow', 'dp-sack', 'dp-pick-shovel', 'dp-tub',
             'dp-fungus', 'dp-dark-knob', 'dp-planks')
    out = {name: still(tool(index), sink=1) for index, name in enumerate(names)}
    out['dp-pale-stalag'] = still(tool(11), sink=1)

    return out


def lamps():
    torch, spots = lit(tool(9), [(7, 2)], 'torch')
    lamp, lamp_spots = lit(tool(10), [(3, 4)], 'candle')

    return {
        'dp-torch-rock': moving(torch, 6, lit=spots, sink=1),
        'dp-oil-lamp': moving(lamp, 7, lit=lamp_spots, sink=1),
    }


def stations():
    return {
        'dp-tub-table': still(near(0), sink=1),
        'dp-sack-heap': still(near(1), sink=1),
        'dp-rail-stage': still(near(3), sink=2),
        'dp-poles-rock': still(near(4), sink=2),
        'dp-mooring-rock': still(near(5), sink=2),
        'dp-windlass': still(mapped(cut('hoist-stations', 0, 170), umbered), behind=True, sink=1),
        'dp-bucket-spilt': still(mapped(cut('bucket-drop', 2, 160), umbered), sink=2),
        'dp-hoist-sledge': still(mapped(cut('hide-deep', 2, 195), umbered), behind=True, sink=1),
    }


def lanterns():
    """The three lantern pictures of one swing, hung from one point."""
    swings = [cut('lamps-r2', index, 150) for index in (1, 3, 1, 5)]
    width = max(piece.width for piece in swings)
    frames = []
    for piece in swings:
        frame = canvas(width, piece.height)
        frame.alpha_composite(piece, ((width - piece.width) // 2, 0))
        frames.append(mapped(frame, umbered))

    return {'dp-lantern': moving(frames, 24, lit=[[width // 2, 24]])}


def buckets():
    full = mapped(cut('bucket-drop', 0, 160), umbered)

    return {'dp-hung-tub': still(full)}


def deep_pieces():
    out = {}
    for maker in (tools, lamps, stations, lanterns, buckets):
        out |= maker()

    return out
