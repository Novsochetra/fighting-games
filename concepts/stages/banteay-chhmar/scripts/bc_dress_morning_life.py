"""What breathes in the three zones: the villagers of the dike, the yoked white oxen, the myna that
tells of a raider behind his cover, and the small beasts of the dry bed and of the water.
"""
from bc_dress_morning_tools import (cut, drawn, finished, lined, ordered, shifted, sized, stack)

# the boxes of the order's strip of villagers, in its own pixels
FOLK = {
    'drum': ((20, 220, 196, 505), (238, 220, 405, 505)),
    'cook': ((455, 220, 632, 505), (676, 220, 848, 505)),
    'girl': ((890, 225, 1038, 505),),
    'boy': ((1100, 320, 1280, 505),),
    'gong': ((1292, 220, 1602, 505), (1650, 225, 1905, 505)),
    'grandma': ((1942, 222, 2148, 505),),
}
# a grown villager of 270 of the strip's pixels stands as tall as ours
GROWN = 32 / 270


def folk(box):
    return finished(ordered('villagers', box, round((box[3] - box[1]) * GROWN)))


def aligned(frames, side):
    """Frames of one size, held by the thing on their `side`: the drum, the pot, the gong."""
    width = max(frame.width for frame in frames)
    height = max(frame.height for frame in frames)

    return [stack(width, height, [(frame, 0 if side == 'left' else width - frame.width, height - frame.height)])
            for frame in frames]


def nod(picture, rows, step=1):
    """A second frame of one who only stands or squats: the head and arm a pixel over."""
    width = picture.width + 2
    held = stack(width, picture.height, [(picture, 1, 0)])

    return [held, shifted(held, range(rows), lambda _: step)]


def villagers():
    one = {name: [folk(box) for box in boxes] for name, boxes in FOLK.items()}
    drum = aligned(one['drum'], 'right')
    cook = aligned(one['cook'], 'left')
    gong = aligned(one['gong'], 'right')

    return {
        'br-man-drum': drum,
        'br-woman-hearth': cook,
        'br-man-gong': gong,
        'br-girl-points': nod(one['girl'][0], 14),
        'br-boy-bowl': nod(one['boy'][0], 9),
        'br-grandmother': nod(one['grandma'][0], 10),
    }


def tail(picture, lean):
    """The ox's tail, the dark tassel at his left end, swung."""
    out = picture.copy()
    top, wide = picture.height * 2 // 5, 6
    for y in range(top, picture.height - 6):
        line = picture.crop((0, y, wide, y + 1))
        by = round(lean * (y - top) / (picture.height - 6 - top))
        out.paste((0, 0, 0, 0), (0, y, wide, y + 1))
        out.alpha_composite(line, (max(0, by), y), (max(0, -by), 0))

    return out


def oxen():
    """The pair on dry ground (the painted water cut away) and the pair in the ford."""
    wet = [finished(sized(cut('life-oxen', i), height=38)) for i in (0, 1, 0, 2)]
    wet = aligned(wet, 'left')
    wet = [stack(wet[0].width + 2, wet[0].height, [(frame, 2, 0)]) for frame in wet]
    wet = [tail(frame, lean) for frame, lean in zip(wet, (0, -2, 0, 2))]
    dry = [frame.crop((0, 0, frame.width, frame.height - 3)) for frame in wet]

    return {'br-oxen': [finished(frame) for frame in dry], 'br-oxen-ford': wet}


MYNA_INK = {'k': '#18141c', 'b': '#6c4434', 'r': '#9c6444', 'w': '#f0ece0', 'y': '#f4c030', 'o': '#e08820',
            'e': '#342830'}
SITS = (
    ('.......kkk....', '......kkyykk..', '......kkkykyyy', '.....rbkkkk...', '....rbbbbkk...', '...rbwwbbbb...',
     '..ebbbwbbbb...', '.ekkebbbbr....', 'wwke..rrr.....', 'ww....o.o.....', '......oo.oo...'),
    ('..............', '......kkkk....', '.....kkyykk...', '....rkkkykyyy.', '...rbbkkkk.yy.', '..ebbwwbbbk...',
     '.ekkbbwbbbr...', 'wwke.bbbbr....', 'ww....rrr.....', '......o.o.....', '......oo.oo...'),
    ('.......kkk....', '......kkyykk..', '......kkkykyyy', '.....rbkkkk...', 'ww..rbbbbkk...', 'wwkrbwwbbbb...',
     '..ekebwbbbb...', '....ebbbbr....', '......rrr.....', '......o.o.....', '......oo.oo...'),
)
BODY = ('..........kkk.', '.........kyykk', 'ww.ebbbbbkkyyy', 'wwkkbbbbbbkk..', '..ekbbbbbrr...',
        '.....rrrrr....')
# the wing over the back, level, and under: its rows, and the row of the body its top is on
WINGS = {
    'up': (('ee.......', 'eee......', '.eee.....', '..eeee...', '..wweee..', '...wweee.', '....wwbb.',
            '.....bbb.'), -5),
    'high': (('eee......', '.eeee....', '..eeeee..', '...wweee.', '....wwbb.', '.....bbb.'), -3),
    'level': (('eeee.....', 'eeeeewwbb', '.eeeeebbb'), 1),
    'low': (('.....bbb.', '....wwbb.', '...wweee.', '..eeeee..', '.eeee....', 'eee......'), 2),
    'down': (('.....bbb.', '....wwbb.', '...wwee..', '...eee...', '..eee....', '..ee.....', '.ee......'), 2),
}
BEAT = ('up', 'up', 'high', 'level', 'low', 'down', 'low', 'level')


def flight(number):
    rows, top = WINGS[BEAT[number]]
    body = drawn(BODY, MYNA_INK)
    wing = drawn(rows, MYNA_INK)
    bob = 1 if BEAT[number] in ('up', 'high') else 0

    return finished(lined(stack(16, 18, [(body, 1, 6 + bob), (wing, 3, 6 + bob + top)])))


def myna():
    return {
        'myna': [finished(lined(drawn(rows, MYNA_INK))) for rows in SITS],
        'myna-flight': [flight(number) for number in range(8)],
    }


def beasts():
    hen = finished(sized(cut('life-small', 8), height=19))
    duck = finished(sized(cut('life-water', 12), height=12))
    heron = finished(sized(cut('life-water', 5), height=27))
    kingfisher = finished(sized(cut('life-water', 7), height=13))
    turtle = finished(sized(cut('life-water', 9), height=16))
    dove = finished(sized(cut('life-birds', 6), height=11))

    return {
        'br-dog-asleep': [finished(sized(cut('life-small', 0), height=13))],
        'br-dog-sits': [finished(sized(cut('life-small', 5), height=21))],
        'br-hen-mother': nod(hen, 9),
        'br-dove': nod(dove, 5),
        'br-crab': nod(finished(sized(cut('life-small', 14), height=8)), 3),
        'mt-duck': [duck, stack(duck.width, duck.height, [(duck.crop((0, 0, duck.width, duck.height - 1)), 0, 1)])],
        'mt-heron': aligned([heron, heron, heron, finished(shifted(heron, range(9), lambda _: -1))], 'left'),
        'mt-kingfisher': nod(kingfisher, 6),
        'mt-turtle': nod(turtle, 7),
    }


def egret():
    """An egret crossing, its wings up and down."""
    frames = [finished(sized(cut('life-birds', i), height=15)) for i in (2, 5, 8, 11)]
    width = max(frame.width for frame in frames)
    height = max(frame.height for frame in frames)

    return {'mt-egret': [stack(width, height, [(frame, width - frame.width, 0)]) for frame in frames]}


def dragonfly():
    ink = {'w': '#e8f4f0', 'b': '#2ca8c0', 'd': '#186478', 'k': '#141c24'}
    open_ = ('..ww...ww..', '...ww.ww...', '....www....', 'dbdbdbbbbk.', '....www....', '...ww......')
    shut = ('...........', '....ww.ww..', '.....www...', 'dbdbdbbbbk.', '.....www...', '...........')

    return {'mt-dragonfly': [finished(drawn(rows, ink)) for rows in (open_, shut)]}


def butterfly():
    ink = {'a': '#3a2018', 'o': '#f09428', 'y': '#ffd458', 'w': '#fff0c0'}
    open_ = ('.aa...aa.', 'aooa.aooa', 'aoyoaoyoa', '.aooaooa.', '..aoaoa..', '.ayoayoa.', '..aa.aa..')
    half = ('.........', '..aa.aa..', '..aoaoa..', '..ayaya..', '...aaa...', '...aoa...', '....a....')

    return {'br-butterfly': [finished(drawn(rows, ink)) for rows in (open_, half)]}


def pieces():
    return {**villagers(), **oxen(), **myna(), **beasts(), **egret(), **dragonfly(), **butterfly()}

