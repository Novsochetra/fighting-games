"""The Naga Causeway's own pieces, and the decks a fighter stands on that are not stone.

The naga balustrade runs behind the fighters as a repeating stretch (`naga-rail`, one post to the
next twice over) and stops at a broken stub (`naga-stub`); its two seven-headed ends stand at the
road's ends. Three plain kites fly over the ridge on their lines, the raiders' signal kite over
their camp (never the red one: a red kite on a line reads as a flag). The decks are drawn from a
picture by the tile drawer (`decks/<name>.png`, their walk line on the row printed): the plank
deck hung on two chains from a beam on two posts (`pvHangDeck`) or from an arm off the gallows (`pvHangDeckStairs`), the two halves of the rope bridge with their
broken planks hanging at the hole (`pvBridgeLeft`, `pvBridgeRight`) and the braced trestle
(`pvTrestle`).
"""
import numpy as np
from PIL import Image

import painted_cells
from pv_cut import array, despeckled, fold, keyed, picture, resized, rim_lit, sheet_pieces, trimmed
from ramps import toward_ramps

RIM = (242, 132, 60)
CHAIN = (42, 42, 52)
CHAIN_LIT = (110, 96, 80)
ROPE = (90, 58, 38)
LINE = (58, 42, 34)
# the balustrade's posts stand this far apart in its painting; a stretch is two of them
RAIL_FROM, RAIL_PERIOD = 166, 249
RAIL_TALL = 24


def finished(image, colours=32, rim=True):
    image = rim_lit(image, RIM, ring=0) if rim else image

    return toward_ramps(fold(despeckled(image, 4), colours), 0.2)


def scaled(piece, width=None, height=None):
    scale = width / piece.width if width else height / piece.height

    return trimmed(resized(piece, scale))


def naga_rail():
    painted = keyed('pv-naga-balustrade')
    stretch = trimmed(painted.crop((RAIL_FROM, 0, RAIL_FROM + 2 * RAIL_PERIOD, painted.height)))
    rail = scaled(stretch, height=RAIL_TALL)
    stub = rail.crop((0, 0, rail.width // 3, rail.height))
    values = np.asarray(stub).copy()
    rows = np.arange(values.shape[0])[:, None]
    columns = np.arange(values.shape[1])[None, :]
    # the broken end: the body snapped off in a ragged slant above the first post
    values[(rows < RAIL_TALL * 0.55) & (columns > values.shape[1] * 0.45 + (rows % 3) * 2)] = 0

    return finished(lit_top(rail), rim=False), finished(lit_top(trimmed(Image.fromarray(values, 'RGBA'))), rim=False)


def lit_top(image, contrast=1.2):
    # one step more contrast, and the sun along the naga's back
    values = array(image)
    mean = values[values[..., 3] > 0, :3].mean(axis=0)
    values[..., :3] = np.clip(mean + (values[..., :3] - mean) * contrast, 0, 255)
    solid = values[..., 3] > 0
    tops = solid & ~np.vstack([np.zeros((1, solid.shape[1]), bool), solid[:-1]])
    values[tops, :3] = values[tops, :3] * 0.4 + np.array(RIM) * 0.6

    return picture(values)


def naga_ends():
    left, right = [piece for _, piece in sheet_pieces('pv-naga-heads')]

    return finished(scaled(left, height=44)), finished(scaled(right, height=44))


def kite(index, height, line, sky):
    # a kite `sky` rows down from the top of the screen (it hangs from there), its line falling
    # away down and to the left, a pixel wide
    body = scaled(sheet_pieces('pv-life-kites')[index][1], height=height)
    out = Image.new('RGBA', (body.width + line, sky + body.height + line))
    out.alpha_composite(body, (line, sky))
    draw = np.asarray(out).copy()
    for step in range(line):
        x, y = line + body.width // 3 - step, sky + body.height - 2 + step
        if 0 <= x < draw.shape[1] and y < draw.shape[0] and draw[y, x, 3] == 0:
            draw[y, x] = (*LINE, 255)

    return finished(Image.fromarray(draw, 'RGBA'), rim=False)


def plank(width, tall=5):
    board = sheet_pieces('pv-tile-bridge-ends')[0][1]
    board = board.crop((0, 0, board.width // 8, board.height)).transpose(Image.Transpose.ROTATE_90)

    return trimmed(resized(board, size=(width, tall)))


TIMBER = ((58, 42, 34), (138, 86, 52), (232, 168, 96))


def beam(values, x0, x1, y):
    # a timber: dark under, its face, a lit top edge
    for row, tone in zip((y, y + 1, y + 2), (TIMBER[2], TIMBER[1], TIMBER[0])):
        values[row, x0:x1] = (*tone, 255)


def post(values, x, y0, y1):
    for column, tone in zip((x, x + 1, x + 2), (TIMBER[0], TIMBER[1], TIMBER[2])):
        values[y0:y1, column] = (*tone, 255)


def framed(deck, rise, below):
    # the camp's deck on two chains from a beam across two posts standing either side of it, the
    # posts' feet `below` rows under the deck's walk line
    width = deck.width + 12
    values = np.zeros((rise + below + 1, width, 4), np.uint8)
    post(values, 0, 0, rise + below)
    post(values, width - 3, 0, rise + below)
    beam(values, 0, width, 0)
    for x in (9, width - 10):
        for y in range(3, rise + 1):
            values[y, x] = (*(CHAIN_LIT if y % 4 == 0 else CHAIN), 255)
    out = Image.fromarray(values, 'RGBA')
    out.alpha_composite(deck, (6, rise))

    return out, rise


def cantilevered(deck, rise, reach):
    # the break's deck on two chains from an arm reaching out over it from the gallows post on the
    # far bank, a diagonal brace under the arm; as wide again on the left so it centres on its span
    width = deck.width + 2 * reach
    values = np.zeros((rise + deck.height + 1, width, 4), np.uint8)
    left = reach
    beam(values, left - 4, width, 0)
    for step in range(min(reach, rise - 4)):
        x, y = width - reach + step, 3 + step
        if x < width - 2:
            values[y, x:x + 2] = (*TIMBER[1], 255)
            values[y, x + 2] = (*TIMBER[0], 255)
    for x in (left + 3, left + deck.width - 4):
        for y in range(3, rise + 1):
            values[y, x] = (*(CHAIN_LIT if y % 4 == 0 else CHAIN), 255)
    out = Image.fromarray(values, 'RGBA')
    out.alpha_composite(deck, (left, rise))

    return out, rise


def bridge_half(width, hole):
    # planks across the half, an end post with its rope at the bank, a broken plank hanging at the hole
    deck = plank(width)
    post = scaled(sheet_pieces('pv-tile-bridge-ends')[1][1], height=24)
    hanging = plank(10, 4).rotate(-70 if hole == 'right' else 70, expand=True)
    # as wide again on the hole's side as the post is, so the planks stand centred on the span
    out = Image.new('RGBA', (width + 2 * post.width, 24 + 14))
    post_x = 0 if hole == 'right' else width + post.width
    deck_x = post.width
    out.alpha_composite(post, (post_x, 0))
    out.alpha_composite(deck, (deck_x, 24 - deck.height + 2))
    hang_x = deck_x + width - hanging.width // 2 - 2 if hole == 'right' else deck_x - 2
    out.alpha_composite(hanging, (max(0, hang_x), 24))
    values = np.asarray(out).copy()
    # the hand rope from the post's head, sagging to the deck's broken end
    post_head = post_x + post.width // 2
    far = deck_x + width - 1 if hole == 'right' else deck_x
    for x in range(min(post_head, far), max(post_head, far) + 1):
        share = abs(x - post_head) / max(1, abs(far - post_head))
        y = int(3 + share * 14 + 4 * np.sin(np.pi * share))
        if values[y, x, 3] == 0:
            values[y, x] = (*ROPE, 255)
    out = Image.fromarray(values, 'RGBA')

    return out, 24 - deck.height + 2


def decks():
    trestle = scaled(sheet_pieces('pv-platforms')[2][1], width=64)
    hang, hang_walk = framed(plank(52, 6), 28, 16)
    stairs_hang, stairs_walk = cantilevered(plank(48, 6), 72, 46)
    left, left_walk = bridge_half(32, 'right')
    right, right_walk = bridge_half(32, 'left')

    return {
        'pvTrestle': (finished(trestle), 1),
        'pvHangDeck': (finished(hang), hang_walk),
        'pvHangDeckStairs': (finished(stairs_hang), stairs_walk),
        'pvBridgeLeft': (finished(left), left_walk),
        'pvBridgeRight': (finished(right), right_walk),
    }


def hawk_frames(sky, prefix):
    # the raptor's four wingbeats at one size, `sky` rows down from the top of the screen
    birds = [trimmed(resized(bird, 26 / bird.width)) for _, bird in sheet_pieces('pv-life-raptor')]
    width, height = max(b.width for b in birds), max(b.height for b in birds)
    out = {}
    for i, bird in enumerate(birds):
        frame = Image.new('RGBA', (width, sky + height))
        frame.alpha_composite(bird, ((width - bird.width) // 2, sky + (height - bird.height) // 2))
        out[f'{prefix}-{i}'] = finished(frame, rim=False)

    return out


def pier(height=200):
    # a pier under the road: the body's own painted laterite blocks stacked one a course, a step
    # lighter, with two columns of slate shadow on its left
    blocks = painted_cells.cause_body()[0]
    out = np.zeros((height, 18, 4))
    for row, y in enumerate(range(0, height, 16)):
        block = array(blocks[(row * 3) % len(blocks)])[: height - y]
        block[..., :3] += (255 - block[..., :3]) * 0.12
        out[y:y + block.shape[0], 2:18] = block
    out[:, :2, :3] = (28, 35, 51)
    out[:, :2, 3] = 150

    return picture(out)


def drain(size=32):
    # a recessed drain arch two cells wide and tall: a dark recess with the back wall's courses just
    # showing, laterite voussoirs, a lighter keystone, the arch's inner right edge lit orange
    out = np.zeros((size, size, 4), np.uint8)
    ys, xs = np.indices((size, size))
    radius = size // 2 - 2
    inside = ((xs - size // 2) ** 2 + (ys - size // 2) ** 2 < radius ** 2) | (ys >= size // 2)
    inside &= (xs > 2) & (xs < size - 3) & (ys > 2)
    ring = ((xs - size // 2) ** 2 + (ys - size // 2) ** 2 < (radius + 3) ** 2) & ~inside & (ys < size // 2 + 2)
    out[ring] = (138, 62, 44, 255)
    out[inside] = (42, 42, 56, 255)
    out[inside & (ys % 6 == 0)] = (58, 52, 64, 255)
    edge = inside & ~np.roll(inside, -1, axis=1)
    out[edge] = (242, 132, 60, 255)
    out[0:4, size // 2 - 2:size // 2 + 2] = (207, 122, 74, 255)

    return Image.fromarray(out, 'RGBA')


def pieces():
    rail, stub = naga_rail()
    left_end, right_end = naga_ends()

    return {
        'naga-rail': rail,
        'naga-stub': stub,
        'naga-end-left': left_end,
        'naga-end-right': right_end,
        # flown in the clear sky between rows 46 and 90, under the HUD and 24 px clear of the road
        'kite-high': kite(0, 26, 18, 46),
        'kite-wide': kite(2, 24, 18, 50),
        'kite-small': kite(3, 16, 16, 56),
        **{f'cause-pier-{tall}': finished(pier(tall), rim=False) for tall in (48, 56, 64, 72, 80, 88)},
        'cause-drain': finished(drain(), rim=False),
        **hawk_frames(34, 'hawk-high'),
        **hawk_frames(84, 'hawk-low'),
    }
