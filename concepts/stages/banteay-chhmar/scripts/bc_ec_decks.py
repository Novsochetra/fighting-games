"""The picture decks of the four eclipse zones, each as wide as its name says, its walked row
written beside it (`walk`), and tall enough that its feet meet the floor under it.
"""
import math

from bc_art import boxed, painting, trimmed
from bc_ec_lib import Brush, blank, cut, given, reramp, rows_of, small


def deck(picture, walk=0):
    return {'frames': [picture], 'walk': walk}


def sized_to(picture, width, height):
    """Exactly `width` x `height`, trimmed or centred: a deck is placed by its own size."""
    canvas = blank(width, height)
    canvas.alpha_composite(picture, (max(0, (width - picture.width) // 2), 0),
                           (max(0, (picture.width - width) // 2), 0))

    return canvas


def corbel_roof():
    """The first four pillars of the ordered vault, their shafts fitted to the drop."""
    whole = small(given('gallery-vault').crop((0, 0, 234, 134)), 112 / 234, 24)
    crest = 6
    fitted = rows_of(whole, 48 + crest, (whole.height * 6 // 10, whole.height - 10))

    return deck(sized_to(fitted, 112, 48 + crest), crest)


def plank_top(brush, x0, x1, y=0):
    """A walked top of planks on a beam, their ends showing."""
    brush.timber(x0, y, x1, y + 4, upright=False, base=4)
    for x in range(x0 + 13, x1 - 4, 17):
        brush.rect(x, y + 1, x, y + 3, 0)
        brush.dot(x + 2, y + 2, 1)

    brush.timber(x0 + 2, y + 4, x1 - 2, y + 9, upright=False, base=3)


def post(brush, x, top, foot):
    brush.timber(x, top, x + 7, foot - 4, base=3)
    for y in (top + 1, foot - 12):
        brush.lashing(x, y, x + 7, 3)


def pad(picture, x, foot):
    stone = Brush(picture.width, picture.height, 'gallery', x + 2)
    stone.stone(x - 2, foot - 5, x + 9, foot - 1, 3, wear=False)
    picture.alpha_composite(stone.image)


def brace(brush, start, end):
    brush.line([start, end], 0, 5)
    brush.line([start, end], 2, 3)
    brush.line([(start[0], start[1] - 1), (end[0], end[1] - 1)], 4)


def saw_and_block(width, height):
    """A half-sawn stone on its bearers and the long two-man saw standing tilted in the cut."""
    stone = Brush(width, height, 'gallery', 33)
    stone.stone(54, height - 19, 92, height - 6, 4)
    stone.rect(72, height - 19, 73, height - 11, 0)
    wood = Brush(width, height, 'timber', 4)
    for x in (57, 82):
        wood.timber(x, height - 6, x + 8, height - 1, upright=False, base=2)

    low, high = height - 17, height - 29
    steel = Brush(width, height, 'yard', 6)
    edge = [(48, low), (99, high)]
    steel.poly([edge[0], edge[1], (96, high - 4), (74, height - 31), (50, low - 4)], 0)
    steel.poly([(50, low - 1), (97, high + 1), (95, high - 2), (74, height - 29), (51, low - 3)], 3)
    steel.line([(51, low - 3), (74, height - 29), (95, high - 2)], 5)
    for step in range(1, 16):
        x = 48 + step * 51 // 16
        y = low - step * (low - high) // 16
        steel.rect(x, y + 1, x, y + 2, 0)
        steel.dot(x + 1, y + 1, 4)

    for x, y in ((46, low), (98, high)):
        wood.timber(x - 1, y - 10, x + 3, y + 1, base=4)
        wood.rect(x - 3, y - 11, x + 5, y - 9, 0)
        wood.rect(x - 2, y - 10, x + 4, y - 10, 5)

    out = stone.image
    out.alpha_composite(steel.image)
    out.alpha_composite(wood.image)

    return out


def cut_stage():
    """A planked stage on two posts, the left one set in so it stands on either floor, the saw at
    work under it."""
    brush = Brush(112, 48, 'timber', 12)
    brace(brush, (6, 9), (38, 30))
    post(brush, 36, 9, 48)
    post(brush, 100, 9, 48)
    brace(brush, (44, 9), (56, 19))
    brace(brush, (100, 9), (88, 19))
    plank_top(brush, 0, 111)
    picture = brush.image
    picture.alpha_composite(saw_and_block(112, 48))
    for x in (36, 100):
        pad(picture, x, 48)

    return deck(picture)


def fallen_beam():
    """A fallen stone beam, plain, resting on a low block on the left and a stack on the right."""
    brush = Brush(112, 32, 'gallery', 41)
    brush.stone(2, 10, 15, 15, 2)
    for x0, y0, x1, y1 in ((97, 24, 111, 31), (99, 17, 110, 24), (96, 11, 111, 18)):
        brush.stone(x0, y0, x1, y1, 2)

    brush.stone(0, 0, 111, 11, 3)
    brush.rect(3, 3, 108, 3, 4)
    brush.rect(3, 8, 108, 8, 2)
    brush.line([(47, 1), (51, 5), (49, 8), (52, 10)], 0)
    for x, deep in ((8, 3), (33, 2), (70, 4), (101, 2)):
        brush.rect(x, 1, x + 7, deep, 2)

    lichen = Brush(112, 32, 'leaf', 3)
    for _ in range(46):
        x, y = lichen.dice.randrange(2, 108), lichen.dice.choice((1, 1, 2, 9, 10))
        lichen.rect(x, y, x + lichen.dice.randint(0, 2), y, lichen.dice.choice((2, 3)))

    picture = brush.image
    picture.alpha_composite(lichen.image)

    return deck(picture)


def shed_roof():
    """The ordered yard's thatched shed, brought to the deck's width and drop."""
    found = boxed(painting('yard-mid').crop((98, 108, 234, 201)))
    whole = max(found, key=lambda item: item[1].width * item[1].height)[1]
    shed = small(whole, 80 / whole.width, 20)
    fitted = rows_of(shed, 51, (shed.height // 2, shed.height - 9))

    return deck(sized_to(fitted, 80, 51), 3)


def sorted_stack(box, height):
    """One of the ordered stacks, brought to this height without stretching its stones."""
    whole = trimmed(given('stone-rows').crop(box))
    stack = small(whole, height / whole.height, 20)

    return rows_of(stack, height, (stack.height // 3, stack.height * 2 // 3))


def stack_walk(width, height, stacks):
    """Planks laid from stack to stack; a stack's `x` below nought is counted from the right."""
    canvas = blank(width, height)
    for box, x in stacks:
        stack = sorted_stack(box, height - 9)
        canvas.alpha_composite(stack, (x if x >= 0 else width + x - stack.width, 9))

    brush = Brush(width, height, 'timber', width)
    plank_top(brush, 0, width - 1)
    canvas.alpha_composite(brush.image)

    return deck(canvas)


def rope_slab():
    """A slab slung flat on two ropes that run up out of the picture."""
    brush = Brush(48, 94, 'rope', 2)
    for x in (7, 40):
        brush.rope([(x, 0), (x, 80)], 2)

    stone = Brush(48, 94, 'yard', 17)
    stone.stone(0, 80, 47, 93, 3)
    picture = brush.image
    picture.alpha_composite(stone.image)
    knots = Brush(48, 94, 'rope', 5)
    for x in (5, 38):
        knots.rect(x, 78, x + 5, 93, 0)
        knots.lashing(x + 1, 79, x + 4, 7)
        knots.rect(x + 1, 70, x + 4, 73, 3)

    picture.alpha_composite(knots.image)

    return deck(picture, 80)


def scaffold():
    brush = Brush(64, 48, 'timber', 23)
    brace(brush, (11, 40), (52, 12))
    brace(brush, (11, 12), (52, 40))
    post(brush, 5, 9, 48)
    post(brush, 51, 9, 48)
    brush.lashing(29, 24, 34, 3)
    plank_top(brush, 0, 63)
    picture = brush.image
    for x in (5, 51):
        pad(picture, x, 48)

    return deck(picture)


# the strands of the braided root, back to front: (tone, middle row, thickness, waver, phase)
STRANDS = (
    (2, 9, 5, 5, 2.4),
    (2, 6, 4, 3, 0.3),
    (3, 8, 5, 4, 4.4),
    (3, 4, 4, 2, 5.6),
)


def strand(brush, tone, middle, thick, waver, phase):
    """A round root seen from the side, sagging and weaving as it crosses; thicker at its ends."""
    for x in range(160):
        arch = abs(x - 80) / 80
        half = (thick + 4 * arch ** 3) / 2
        centre = middle + waver * math.sin(x / 19 + phase) + 9 * arch ** 3
        high, low = max(0, round(centre - half)), round(centre + half)
        brush.rect(x, max(0, high - 1), x, low + 1, 0)
        brush.rect(x, high, x, low, tone)
        brush.rect(x, high, x, high + 1, tone + 2)
        brush.rect(x, low - 1, x, low, tone - 1)
        if (x * 7 + int(phase * 10)) % 23 < 2:
            brush.dot(x, (high + low) // 2, tone - 1)


def root_bridge():
    """Pale fig roots braided into one arch over the fallen hall, their tops worn flat where they
    are walked, lesser roots dropping from them."""
    brush = Brush(160, 40, 'root', 9)
    for x, drop in ((17, 34), (45, 27), (68, 20), (104, 30), (141, 33)):
        points = [(x, 10), (x + 3, (10 + drop) // 2), (x + 1, drop)]
        brush.line(points, 0, 4)
        brush.line(points, 2, 2)
        brush.line([(x + 1, drop - 6), (x - 3, drop + 2)], 2, 1)

    for look in STRANDS:
        strand(brush, *look)

    brush.rect(0, 0, 159, 0, 0)
    for x in range(160):
        brush.dot(x, 1, 5 if (x // 9) % 4 else 4)
        brush.dot(x, 2, 4)

    moss = Brush(160, 40, 'moss', 4)
    for x in (4, 40, 86, 126, 150):
        wide = moss.dice.randint(7, 12)
        moss.rect(x, 0, x + wide, 1, 3)
        moss.rect(x + 1, 2, x + wide - 3, 2, 2)
        moss.rect(x + 2, 3, x + 4, 5, 1)
        moss.dot(x + 2, 0, 5)
        moss.dot(x + wide - 2, 0, 4)

    picture = brush.image
    picture.alpha_composite(moss.image)

    return deck(trimmed(picture))


def shield_bridge():
    """Stone soldiers waist deep, each holding a round shield up, shield to shield for a road."""
    figure = soldier()
    canvas = blank(144, figure.height + 5)
    for i in range(6):
        canvas.alpha_composite(figure, (i * 24 + (24 - figure.width) // 2, 5))

    shields = Brush(144, canvas.height, 'gallery', 6)
    for i in range(6):
        x = i * 24
        shields.oval([x, 0, x + 23, 9], 0)
        shields.oval([x + 1, 0, x + 22, 7], 2)
        shields.oval([x + 2, 0, x + 21, 5], 3)
        shields.rect(x + 3, 0, x + 20, 1, 4)
        shields.oval([x + 8, 2, x + 15, 6], 1)
        shields.oval([x + 9, 2, x + 14, 5], 4)
        shields.dot(x + 10, 3, 5)

    canvas.alpha_composite(shields.image)

    return deck(canvas)


# A stone warrior from the waist: k outline, d shade, b stone, l lit, h highlight.
SOLDIER = (
    '.kk..............kk.',
    'klbk............kbdk',
    'klbk....kkkk....kbdk',
    'klbk...kllbbk...kbdk',
    'klbk..kkkkkkkk..kbdk',
    'klbk..khlllbbk..kbdk',
    'klbk..klkkbkkk..kbdk',
    'klbk..kllklbbk..kbdk',
    'klbk..klkkkbdk..kbdk',
    '.klbk..kbbbdk..kbdk.',
    '.klbkkkkkkkkkkkkbdk.',
    '..klbllllllbbbbbdk..',
    '...kllhhllbbbbddk...',
    '....klllllbbbbdk....',
    '....kllkkbbkkddk....',
    '.....klllbbbbdk.....',
    '.....kbbbbbbddk.....',
    '....kkkkkkkkkkkk....',
    '....khlhlhlhbdbk....',
    '....kkkkkkkkkkkk....',
    '....kllbkbbkbddk....',
    '....kllbkbbkbddk....',
    '...kllbbkbbkbbddk...',
    '...klbbbkbbkbbddk...',
)
STONE = {'k': 0, 'd': 1, 'b': 2, 'l': 3, 'h': 4}


def soldier():
    brush = Brush(20, len(SOLDIER), 'heart', 8)
    for y, row in enumerate(SOLDIER):
        for x, key in enumerate(row):
            if key in STONE:
                brush.dot(x, y, STONE[key])

    return brush.image


def gong_plinth():
    pedestal = reramp(small(cut('sanct-props-r2b', 3), 32 / 48, 16), 'honey')
    fitted = rows_of(pedestal, 16, (pedestal.height // 3, pedestal.height * 2 // 3))

    return deck(sized_to(fitted, 32, 16))


def deck_pieces():
    tall, left, right = (102, 0, 197, 161), (0, 0, 85, 161), (420, 0, 520, 161)

    return {
        'bcCorbelRoof112': corbel_roof(),
        'bcCutStage112': cut_stage(),
        'bcFallenBeam112': fallen_beam(),
        'bcShedRoof80': shed_roof(),
        'bcStackWalk112': stack_walk(112, 56, ((left, 2), (tall, 40), (right, -2))),
        'bcStackWalk96': stack_walk(96, 48, ((right, 3), (left, -3))),
        'bcRopeSlab48': rope_slab(),
        'bcScaffold64': scaffold(),
        'bcRootBridge160': root_bridge(),
        'bcShieldBridge144': shield_bridge(),
        'bcGongPlinth32': gong_plinth(),
    }
