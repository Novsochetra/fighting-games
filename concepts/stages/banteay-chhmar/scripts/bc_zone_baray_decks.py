"""The Dry Baray's own decks, out of the pictures ordered from ChatGPT: the racing boat laid keel up over the old
channel, the ox carts sunk in the ford and the trestle bridge of the dike road.
"""
import numpy as np
from PIL import Image

from bc_dress_morning_tools import finished, hexed, kept, ordered_sheet, stack, trim
from bc_fit import fitted, folded, shrunk
from bc_zone_baray_stone import courses, picture


def shrink(name, box, width=None, height=None):
    """A thing of an ordered picture at our size, each of our pixels the colour most of its share holds."""
    part = folded(trim(kept(ordered_sheet(name).crop(box))), 32)

    return trim(shrunk(part, width=width, height=height))


def weathered(piece, share=0.3, dust='#b99c76'):
    """New paint and new wood after many dry seasons: part of the way to the dust of the road."""
    values = np.asarray(piece).astype(float)
    grey = values[..., :3] @ np.array([0.3, 0.59, 0.11])
    dusty = np.array(hexed(dust)[:3]) * (0.35 + grey[..., None] / 200)
    values[..., :3] = values[..., :3] * (1 - share) + np.clip(dusty, 0, 255) * share
    values[values[..., 3] == 0] = 0

    return finished(Image.fromarray(values.round().astype(np.uint8), 'RGBA'))


def pier(width, height, seed):
    """What is left of an older bridge: a laterite pier, in the shade of the hull."""
    pixels = courses((width, height), seed, tones=(1, 2), wide=(width, width + 1), tall=(8, 11))
    pixels[:6, :, :3] = pixels[:6, :, :3] * 0.6

    return picture(pixels, 12)


# what is walked of the keel, and the first row under the bridge's beam
KEEL = 96
BEAM = 26


def racing_hull():
    """96 of its keel are walked. It lies over the old channel on two piers, its curled prow over the lake bed."""
    whole = shrink('racing-hull', (76, 240, 2097, 392), height=23)
    level = next(x for x in range(whole.width) if x > 20 and top_of(whole, x) <= 7)
    hull = weathered(torn(fitted(whole, level + KEEL + whole.width // 6, whole.height), level + KEEL + 4), 0.24)
    channel = 62

    return finished(stack(KEEL + 2 * level, channel, [
        (pier(18, 40, 5), level + 4, channel - 40), (pier(17, 40, 7), level + KEEL - 31, channel - 40), (hull, 0, 0)]))


def top_of(piece, x):
    return next((y for y in range(piece.height) if piece.getpixel((x, y))[3]), piece.height)


def torn(hull, end):
    """The stern went long ago: its planks end where each one broke."""
    values = np.asarray(hull).copy()
    for y in range(hull.height):
        reach = end - (0, 1, 4, 6, 3, 2, 7, 5, 9, 6, 8, 11, 9, 12, 10)[y % 15]
        values[y, max(0, reach):] = 0
        if values[y, reach - 1, 3]:
            values[y, reach - 2:reach] = hexed('#4a3428'), hexed('#c49a6c')

    return Image.fromarray(values, 'RGBA')


def cart():
    """An ox cart sunk to its axle in the ford: 64 of its bed are walked, its rail stands behind who walks there."""
    sunk = weathered(shrink('bogged-cart', (40, 222, 1054, 680), width=92), 0.34)
    mud = sunk.crop((0, sunk.height - 9, sunk.width, sunk.height))
    bed = 60

    # the bed's middle is the picture's middle; the mud goes on down to the ford's floor
    return stack(2 * bed, sunk.height + 6, [(mud, 3, sunk.height - 3), (mud, -2, sunk.height - 6), (sunk, 0, 0)])


def trestle():
    """The dike road's bridge, 96 across, a rope to hold by on its far side. It has no post in the stream: the old arch
    behind it stays open."""
    whole = weathered(shrink('raider-stages', (1358, 325, 2136, 703), width=98), 0.3)
    values = np.asarray(whole).copy()
    values[BEAM:, 36:62] = 0
    # the two braces that leaned on the middle post go with it
    for y in range(BEAM, whole.height):
        values[y, 26:36] = values[y, 62:72] = 0

    return longer_post(Image.fromarray(values, 'RGBA'), 25)


def longer_post(bridge, more):
    """Its near end stands in the stream, that much lower than the tread its far end stands on."""
    post = bridge.crop((0, bridge.height - 9, 16, bridge.height))
    lengths = [(post, 0, bridge.height - 9 + drop) for drop in range(more, 0, -5)]

    return stack(bridge.width, bridge.height + more, [*lengths, (bridge, 0, 0)])


def pieces():
    return {'bcRacingHull96': [racing_hull()], 'bcSunkCart64': [cart()], 'bcTrestle96': [trestle()]}
