"""The Phnom Kulen sprites: breakables, barricade and bridge planks (one world pixel a pixel, the
Tonle Sap's frame layouts), three platform decks and the stockade gate (half scale, two sprite
pixels a world pixel). Boxes are in the paintings' own pixels.
"""
import numpy as np
from PIL import Image

from kulen_cut import cut, fold, frames, keyed_band, resized, settled

# the breakables share one scale, so a jar stands as tall beside a crate as it would
GOODS_SCALE = 0.072
FENCE_SCALE = 0.09
GATE_SCALE = 0.273
# the stockade gate and its smashed twin are painted side by side, 666 pixels apart
GATE_BOXES = ((40, 20, 652, 746), (706, 20, 1318, 746))
# the painted x of the post each gate stands on: the whole one's right post, the smashed one's left
GATE_POSTS = (557, 815)
PLATFORM_WIDTH = 160
# the log deck's stumps, stretched down to the ground: their bark and its dark edge
BARK = (93, 49, 51, 255)
BARK_EDGE = (34, 30, 44, 255)
# the log deck's stumps: their last rows of bark, run on once more below them
STUMP_ROWS = 12
# the barricade's red flag on its pole, painted over the sandbags
FLAG = (696, 180, 846, 300)
# the rope bridge, three spans of k3-bridge-break-b, each 454 painted pixels between its posts' outer
# edges, scaled to the 66 columns of the Tonle Sap's planks; its planks hang from the rope on row 24
BRIDGE_SCALE = 0.145
BRIDGE_DECK_ROW = 24


def breakables(painting):
    goods, food = painting('k2-breakables'), painting('k2-breakables-food')
    pieces = [
        cut(goods, (752, 4, 1010, 370), GOODS_SCALE, main=True),
        settled(cut(goods, (742, 452, 1356, 762), GOODS_SCALE)),
        cut(goods, (14, 14, 338, 378), GOODS_SCALE, main=True),
        settled(cut(goods, (374, 460, 698, 762), GOODS_SCALE)),
        lifted_reds(cut(food, (110, 30, 572, 370), GOODS_SCALE, main=True)),
        lifted_reds(settled(cut(food, (52, 436, 642, 746), GOODS_SCALE))),
        cut(food, (678, 0, 1202, 386), GOODS_SCALE, main=True),
        settled(cut(food, (716, 492, 1292, 754), GOODS_SCALE)),
    ]

    return fold(frames(pieces, 48, 30), 32)


def fence(painting):
    # whole, hit once and wrecked: the barricade, the same with its flag shot away, then its stub;
    # the plain stakes the sheet paints first would grow into the barricade at the first blow
    sheet = painting('k2-barricade-break')
    barricade = (478, 190, 900, 554)
    pieces = [
        cut(sheet, barricade, FENCE_SCALE, main=True),
        cut(sheet, barricade, FENCE_SCALE, drop=[FLAG], main=True),
        cut(sheet, (946, 404, 1324, 554), FENCE_SCALE, main=True),
    ]

    return fold(frames(pieces, 40, 42), 24)


def lifted_reds(image, gain=1.7):
    # at a fourteenth of their painted size the lychees' dark outlines swallow their red: the red
    # is lifted back to the deep lychee red the painting has
    values = np.asarray(image).astype(float)
    red, green, blue = values[..., 0], values[..., 1], values[..., 2]
    berry = (red > 2.5 * green + 10) & (red > 1.5 * blue)
    values[berry, :3] = np.minimum(255, values[berry, :3] * gain)

    return Image.fromarray(values.astype(np.uint8), 'RGBA')


def bridge_frame(sheet, box):
    # a span of the rope bridge as the boardwalk planks' frame (66 x 87, the deck's top on row 8):
    # the posts are cut down to 8 rows over the deck and keep their caps, the hand ropes above the
    # deck are left out, and the posts run on down to the frame's foot as legs
    values = np.asarray(keyed_band(sheet, box, BRIDGE_SCALE))

    out = np.zeros((87, 66, 4), np.uint8)
    body = values[BRIDGE_DECK_ROW:values.shape[0] - 2]
    out[8:8 + len(body)] = body

    posts = leg_runs(values[-7, :, 3] > 0)
    for left, right in posts:
        out[0:6, left:right] = values[0:6, left:right]
        out[6:8, left:right] = values[BRIDGE_DECK_ROW - 2:BRIDGE_DECK_ROW, left:right]
        out[8 + len(body):, left:right] = values[values.shape[0] - 7, left:right]

    return Image.fromarray(out, 'RGBA')


def planks(painting):
    sheet = painting('k3-bridge-break-b')
    boxes = ((48, 200, 504, 526), (558, 200, 1012, 526), (1064, 200, 1520, 526))
    out = Image.new('RGBA', (66 * 3, 87))
    for i, box in enumerate(boxes):
        out.alpha_composite(bridge_frame(sheet, box), (66 * i, 0))

    return fold(out, 24)


def leg_runs(row_alpha):
    # the two widest runs of paint in a row: the deck's two legs
    runs, start = [], None
    for x, solid in enumerate(list(row_alpha) + [False]):
        if solid and start is None:
            start = x
        elif not solid and start is not None:
            runs.append((start, x))
            start = None

    return sorted(sorted(runs, key=lambda run: run[0] - run[1])[:2])


def platform(painting, box, drop=(), margin=0):
    # a deck 160 wide, `margin` clear columns at each side; its last row is redrawn as the clean
    # cross-section of its two legs, which the game stretches down to the ground
    sheet = painting('k2-platforms')
    full = cut(sheet, box, 1, drop=drop)
    width = PLATFORM_WIDTH - 2 * margin
    painted = resized(full, size=(width, round(full.height * width / full.width)))
    deck = Image.new('RGBA', (PLATFORM_WIDTH, painted.height))
    deck.alpha_composite(painted, (margin, 0))

    values = np.asarray(deck).copy()
    source = values[-1].copy()
    legs = leg_runs(source[:, 3] > 0)
    clean = np.zeros_like(source)
    for left, right in legs:
        clean[left:right] = source[left:right]
    values[-1] = clean

    deck = fold(Image.fromarray(values, 'RGBA'), 32)
    alpha = np.asarray(deck.getchannel('A')) > 0
    # a fighter stands two rows into the deck's first full row, as on the other decks, and on a row
    # that runs nearly the whole width of it
    full_row = next(y for y in range(deck.height) if alpha[y].sum() >= 0.55 * deck.width) + 2
    top = max(full_row, next(y for y in range(deck.height) if alpha[y].sum() >= 0.9 * deck.width))
    centres = [round((left + right) / 4) for left, right in legs]

    return deck, {'topY': top, 'legs': centres}


def platforms(painting):
    log, numbers = platform(painting, (696, 40, 1320, 318), margin=2)

    return {
        'bamboo': platform(painting, (62, 64, 626, 252), drop=[(206, 145, 484, 360)]),
        'logdeck': (plain_legs(log), numbers),
        'brickslab': platform(painting, (52, 436, 640, 662)),
    }


def plain_legs(deck):
    # the log deck's stumps are ringed bark: they run on once more with their own last rows of bark,
    # so the game stretches little of them, and their last row, which it stretches, is laid as a
    # bark post with a dark edge either side, as a stretched ring of bark would draw streaks
    values = np.asarray(deck)
    height = values.shape[0]
    legs = leg_runs(values[-1, :, 3] > 0)
    out = np.zeros((height + STUMP_ROWS, values.shape[1], 4), np.uint8)
    out[:height] = values
    for left, right in legs:
        out[height:, left:right] = values[height - 1 - STUMP_ROWS:height - 1, left:right]

    last = out[-1]
    for left, right in legs:
        last[left:right] = BARK
        last[left:left + 2] = BARK_EDGE
        last[right - 2:right] = BARK_EDGE

    return Image.fromarray(out, 'RGBA')


def gates(painting):
    # whole and smashed at one scale and one width, the smashed one's posts on the whole one's
    sheet = painting('k2-endwall')
    whole, broken = (keyed_band(sheet, box, GATE_SCALE) for box in GATE_BOXES)
    whole, broken = even_width(fold(whole, 40)), even_width(fold(broken, 40))

    return whole, broken, gate_numbers(whole, broken)


def even_width(image):
    # a prop is drawn at half scale, so its sprite must be an even number of pixels wide
    if image.width % 2 == 0:
        return image
    padded = Image.new('RGBA', (image.width + 1, image.height))
    padded.paste(image, (0, 0))

    return padded


def gate_numbers(whole, broken):
    # the closing gate stands on its right post, the smashed one (a way in) on its left; the
    # opening is the widest run of columns clear between the doors under the gong, down to the feet
    right_post = round((GATE_POSTS[0] - GATE_BOXES[0][0]) * GATE_SCALE)
    left_post = round((GATE_POSTS[1] - GATE_BOXES[1][0]) * GATE_SCALE)
    alpha = np.asarray(whole.getchannel('A')) > 0
    feet = max(y for y in range(alpha.shape[0]) if alpha[y, right_post]) - 1

    gap = np.asarray(broken.getchannel('A')) > 0
    clear = [not gap[90:feet - 25, x].any() for x in range(gap.shape[1])]
    runs = leg_runs(clear[left_post:right_post])
    left, right = (x + left_post for x in max(runs, key=lambda run: run[1] - run[0]))
    top = max(y for y in range(feet // 2) if gap[y, left:right].any()) + 1

    return {
        'whole': {'feetX': right_post, 'feetY': feet},
        'broken': {'feetX': left_post, 'feetY': feet, 'doorway': {'opening': [left, top, right, feet]}},
    }


def sprites(painting):
    out = [
        ('lake/kulen-breakables.png', breakables(painting), '8 frames 48x30, anchor 24,29'),
        ('lake/kulen-fence.png', fence(painting), '3 frames 40x42, anchor 20,41'),
        ('lake/kulen-planks.png', planks(painting), '3 frames 66x87, anchor 33,8'),
    ]
    for name, (deck, numbers) in platforms(painting).items():
        out.append((f'platforms/{name}.png', deck, numbers))

    whole, broken, numbers = gates(painting)
    out.append(('props/kulen-gate.png', whole, numbers['whole']))
    out.append(('props/kulen-gate-broken.png', broken, numbers['broken']))

    return out
