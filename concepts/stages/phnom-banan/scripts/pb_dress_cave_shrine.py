"""The Shrine Cave's painted dressing: the niche, cream stalagmites, candles, offerings, the diggers'
camp. Shade is deep teal; the offerings keep their own warm colours.
"""

from pb_dress_cave_draw import dot
from pb_dress_cave_flame import flickered, lit, rekindled
from pb_dress_cave_tools import cut, hsv_rgb, mapped, moving, rehued, still

WARM_GREENS = ((60, 100, 58, 0.9, 1.0),)


def formations():
    near = lambda index: cut('shrine-near', index)
    dress = lambda index: cut('tile-shrine-dress', index)
    other = lambda index: cut('tile-shrine-dress-r2b', index)
    out = {
        'sh-stalag-tall': still(near(0), sink=2),
        'sh-stalag-tools': still(near(3), sink=2),
        'sh-stalag-garland': still(near(5), sink=2),
        'sh-font': still(near(4), sink=1),
        'sh-stalag-a': still(dress(0), sink=1),
        'sh-stalag-b': still(dress(2), sink=1),
        'sh-stalag-c': still(other(0), sink=1),
        'sh-stalag-d': still(other(2), sink=1),
        'sh-knob': still(other(6), sink=1),
        'sh-flow-low': still(dress(10), sink=2),
        'sh-pebbles': still(dress(6), sink=2),
        'sh-mushrooms': still(other(7), sink=1),
        'sh-fern': still(rehued(other(11), WARM_GREENS), sink=1),
    }

    return out


def vessels():
    dress = lambda index: cut('tile-shrine-dress', index)
    other = lambda index: cut('tile-shrine-dress-r2b', index)

    return {
        'sh-jar': still(other(4), sink=1),
        'sh-jar-small': still(other(3), sink=1),
        'sh-joss-jar': still(dress(1), sink=1),
        'sh-bamboo-roll': still(other(5), sink=1),
        'sh-stall': still(cut('shrine-near', 1), sink=1),
        'sh-roof-fern': still(rehued(dress(11), WARM_GREENS), sink=1),
    }


def candles():
    ledge = cut('shrine-near', 2)
    frames, spots = lit(ledge, [(7, 2), (14, 2), (21, 2), (26, 1), (34, 1), (38, 2)], 'candle')
    cluster = cut('tile-shrine-dress-r2b', 10)
    wax, wax_spots = lit(cluster, [(8, 2), (17, 7), (24, 7), (30, 9)], 'candle')
    single = cut('tile-shrine-dress-r2b', 8)
    one, one_spot = lit(single, [(7, 4)], 'candle')
    bowl, bowl_spot = rekindled(cut('tile-shrine-dress', 8), 'candle', top=6, spots=[(9, 3)])

    return {
        'sh-candle-ledge': moving(frames, 7, lit=spots, sink=1),
        'sh-wax-flow': moving(wax, 6, lit=wax_spots, sink=1),
        'sh-candle-tall': moving(one, 8, lit=one_spot, sink=1),
        'sh-candle-bowl': moving(bowl, 7, lit=bowl_spot, sink=1),
    }


def offering(index):
    return cut('dress-offerings-r2b', index, 140)


def offerings():
    mound, mound_spots = rekindled(offering(2), 'candle', top=12, spots=[(8, 8), (13, 3), (17, 6), (21, 9)])
    cups, cup_spots = rekindled(offering(7), 'candle', top=6, spots=[(4, 4), (15, 4), (26, 4), (37, 4)])

    return {
        'sh-spirit-house': still(offering(0), sink=1),
        'sh-joss-can': still(offering(1), sink=1),
        'sh-wax-mound': moving(mound, 6, lit=mound_spots, sink=1),
        'sh-lotus-vase': still(offering(3), sink=1),
        'sh-lotus-leaf': still(offering(4), sink=1),
        'sh-fruit-stand': still(offering(5), sink=1),
        'sh-krama-stump': still(offering(6), sink=1),
        'sh-oil-cups': moving(cups, 6, lit=cup_spots, sink=1),
        'sh-marigolds': still(offering(8), sink=1),
        'sh-garland': still(cut('loot', 3, 70), sink=2),
    }


def greened(rgb, hue_share, sat, value):
    """The dry olive bushes beside the basin become ferns; flames and marigolds keep their orange."""
    if 30 <= hue_share * 360 < 75 and 0.11 < value < 0.42 and sat > 0.2:
        return hsv_rgb(108, sat * 0.8, value * 1.15)

    return rgb


def niche():
    """A drop leaves the great stalactite, falls into the basin and rings it, while the candles move."""
    base = mapped(cut('shrine-niche', 0, 152), greened)
    wicks = [(48, 57), (53, 53), (75, 50), (80, 57)]
    frames = flickered(base, wicks, beats=8)
    for beat, frame in enumerate(frames):
        drop(frame, beat)

    return {'sh-niche': moving(frames, 8, lit=[[x, y + 2] for x, y in wicks], behind=True, sink=3)}


def drop(frame, beat):
    bright, soft = (248, 240, 200), (160, 200, 184)
    fall = {0: 41, 1: 43, 2: 47, 3: 50}.get(beat)
    if fall:
        dot(frame, 64, fall, bright)
        dot(frame, 64, fall - 1, soft)

    ring = {4: 2, 5: 4, 6: 7}.get(beat)
    if ring:
        for side in (-1, 1):
            dot(frame, 64 + side * ring, 52, bright)
            dot(frame, 64 + side * (ring - 1), 52, soft)


# the tent is oiled cotton, warm against the cool cave
def camp():
    raiders = lambda index: cut('dress-raiders', index, 190, whole=True)
    pair = raiders(3)
    pot = pair.crop((0, 0, 34, pair.height))
    rack = pair.crop((34, 0, pair.width, pair.height))
    coil_gourd = raiders(4)

    return {
        'sh-tent': still(rehued(raiders(0), [(130, 260, 33, 2.1, 1.3)]), behind=True, sink=1),
        'sh-gong-stand': still(raiders(1), sink=1),
        'sh-kettles': still(raiders(2).crop((0, 0, 27, 18)), sink=1),
        'sh-cook-pot': still(pot.crop(pot.getchannel('A').getbbox()), sink=1),
        'sh-tool-rack': still(rack.crop(rack.getchannel('A').getbbox()), sink=1),
        'sh-rope-coil': still(coil_gourd.crop((0, 0, 26, 19)), sink=1),
        'sh-gourd': still(coil_gourd.crop((27, 0, 40, 19)), sink=1),
        'sh-sack-stack': still(raiders(6), sink=1),
    }


def shrine_pieces():
    out = {}
    for maker in (formations, vessels, candles, offerings, niche, camp):
        out |= maker()

    return out
