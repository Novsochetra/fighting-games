"""What stands on and under the Sangker bridge, out of the painted village bridge of pb_bridge_parts.py: the trestles under its
spans, the fishermen's stage, the rope walk's posts, the raft, the bridge's gate, the posts under its treads and the span
that gives way. Few posts and one thin brace to a bay, so that the river shows through."""
import numpy as np
from PIL import Image

from pb_art import BACKDROPS
from pb_bamboo_sheet import SCALE, on_pixels
from pb_bridge_parts import blank, brace, broken_post, crossed_rope, deck_run, deck_tones, held_tones, post_run, raft, weathered
from pb_bridge_tones import changed, over
from pb_zone_bridge_house import cap

ROAD, FOOT, MARGIN = 184, 32, 8
SPANS = ((32, 40), (48, 40), (64, 48), (80, 48), (96, 24), (96, 56), (112, 56))
# how far over the river a brace is tied
DRY = 5


def post(sheet, x, top, foot, thick=5, turned=False):
    sheet.paste(post_run(thick, foot - top, turned), (round(x * SCALE), round(top * SCALE)))


def tied(sheet, x, row):
    """the painted crossed rope over a post `x`, its middle on `row`"""
    knot = crossed_rope()
    sheet.alpha_composite(knot, (round((x + 2.5) * SCALE - knot.width / 2), round((row - 2) * SCALE)))


def trestle(span, rise):
    """what stands between the two pairs of posts of a span: at most one more post, and a brace to each bay"""
    wide, tall = span + MARGIN * 2, rise + FOOT
    sheet, low = blank(wide, tall), rise + ROAD_TO_RIVER - DRY
    middle = [] if span < 80 else [wide // 2 - 4]
    stands = [1, *middle, wide - 3]
    if rise > 24:
        for i, (left, right) in enumerate(zip(stands, stands[1:])):
            high, deep = (left + 3, right + 1) if i % 2 else (right + 1, left + 3)
            brace(sheet, (high, 11), (deep, low))
    for x in middle:
        post(sheet, x, 7, tall)
        tied(sheet, x, 7)
    values = standing(sheet, ROAD - rise)
    values[:7] = 0

    return values


ROAD_TO_RIVER = 12
STUMP = 42
PROP = 38


def stage(wide=192, tall=48):
    """the floor of the fishermen's stage and its legs down on the landing"""
    legs, sheet = blank(wide, tall), deck_run(wide, order=(1, 3, 5, 0, 2, 4))
    spots = (3, 48, 94, 139, wide - 8)
    brace(legs, (spots[0] + 4, tall - 8), (spots[1] + 1, 12))
    brace(legs, (spots[-2] + 4, 12), (spots[-1] + 1, tall - 8))
    for i, x in enumerate(spots):
        post(legs, x, 5, tall, turned=i % 2 == 1)
        tied(legs, x, 6)
    floor = deck_tones(on_pixels(sheet))
    held = held_tones(on_pixels(legs))
    # the walked pole lies over the heads of the legs
    held[:5] = 0
    room = np.zeros_like(held)
    room[:len(floor)] = floor

    return over(room, held)


def rope_walk(wide=96):
    """a narrow walk between two posts in the river, roped to both and stayed from below"""
    walk, water = 20, 20 + 56 + ROAD_TO_RIVER
    tall = water + 16
    sheet, posts = blank(wide, tall), (1, wide - 6)

    brace(sheet, (posts[0] + 3, walk + 27), (posts[0] + 23, walk + 7))
    brace(sheet, (posts[1] - 18, walk + 7), (posts[1] + 2, walk + 27))
    for i, x in enumerate(posts):
        post(sheet, x, 8, tall, turned=i == 1)

    held = standing(sheet, ROAD - 56 - walk)
    room = np.zeros_like(held)
    run = deck_tones(on_pixels(deck_run(wide, order=(3, 4, 1))))
    room[walk:walk + len(run)] = run
    room[:, :1] = room[:, -1:] = 0

    knots = blank(wide, tall)
    for x in posts:
        tied(knots, x, walk + 5)

    keep = over(held, room)
    # the posts stand before the deck, which is tied to them
    for x in posts:
        keep[walk - 1:walk + 9, x:x + 5] = held[walk - 1:walk + 9, x:x + 5]

    return over(keep, held_tones(on_pixels(knots)))


def float_raft(wide=64, tall=27):
    """a length of the deck on three clay jars, which stand in the river to their necks"""
    return weathered_raft(on_pixels(raft(wide, tall)))


def weathered_raft(values):
    return changed(values, values[..., 3] > 0, lambda colours: weathered(colours, 0.92))


def standing(sheet, world_row=None):
    return held_tones(on_pixels(sheet), world_row)


def gate(wide=76, tall=78):
    """the head of the bridge: two tall posts and one pole across, roped to both"""
    sheet = blank(wide, tall)
    for x, top, turned in ((8, 6, False), (62, 2, True)):
        post(sheet, x, top, tall, turned=turned)
    lying = post_run(4, wide - 2).transpose(Image.ROTATE_90)
    sheet.paste(lying, (SCALE, 14 * SCALE))
    for x in (8, 62):
        tied(sheet, x, 14)

    return held_tones(on_pixels(sheet))


def treads(rises):
    """one post under each tread, a block wide, from its walk line into the river"""
    high = max(rises)
    sheet = blank(len(rises) * 16, high + FOOT)
    for i, rise in enumerate(rises):
        post(sheet, i * 16 + 4, high - rise + 7, high + FOOT, turned=i % 2 == 1)
        tied(sheet, i * 16 + 4, high - rise + 7)

    return standing(sheet, ROAD - high)


def ridge():
    """the cap of the fishermen's roof, one pole along it"""
    return cap(Image.open(BACKDROPS / 'dress/br-house.png').convert('RGBA'))


def prop(tall=PROP):
    """the post under the place where two weak lengths of deck meet, tied at its head"""
    sheet = blank(9, tall)
    post(sheet, 2, 1, tall)
    tied(sheet, 2, 4)

    return standing(sheet)


def works():
    made = {f'dress/trestle-{span}-{rise}': trestle(span, rise) for span, rise in SPANS}
    made |= {'decks/brStage192': stage(), 'decks/brRopeWalk96': rope_walk(), 'decks/brRaft64': float_raft(), 'decks/brRidge96': ridge()}
    made |= {'dress/br-gate': gate(), 'dress/br-treads-up': treads((24, 32)), 'dress/br-treads-down': treads((32,))}

    made |= {'dress/pier-stump-tall': standing(broken_post(7, STUMP)), 'dress/br-prop': prop()}

    return {name: Image.fromarray(values) for name, values in made.items()}
