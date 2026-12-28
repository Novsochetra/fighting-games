"""The smallest life of Banteay Chhmar and what the wind carries.

    fx/bc-dragon-red-0..1, -blue-0..1  13 x 7   dragonflies, wings out and drawn back
    fx/bc-fly-white-0..3, -gold-0..3   9 x 8    butterflies, wings open, half, shut, half
    fx/bc-moth-0..1                    7 x 5    pale moths
    fx/bc-glow-0..2                    3 / 5 / 7 px  fireflies, gold-green, added light
    fx/bc-leaf-dry-0..4, -green-0..4, -gold-0..4  7 x 5  leaves turning as they fall; 4 lies flat
    fx/bc-straw-0..3                   5 x 3    a straw in the wind; 3 lies flat
    fx/bc-frog-leap-0..1               14 x 9   a frog in the air
    fx/bc-fish-leap-0..7               17 x 22  a fish leaves the water and goes back
    fx/bc-monitor-0..3                 41 x 13  a monitor lizard walking
    fx/bc-monitor-rest-0..3            41 x 13  the same at rest, its tongue out now and then

    PYTHONDONTWRITEBYTECODE=1 ~/flux3-env/bin/python bc_life_small.py
"""
import numpy as np
from PIL import Image, ImageDraw

from bc_life_tools import blank, dot, framed, keep, outlined, rows


def dragonfly(body, lit):
    inks = {'b': body, 'l': lit, 'h': (40, 52, 60), 'w': (228, 242, 236, 190), 'v': (180, 214, 214, 150)}
    out = ['....ww...ww..', '.....ww.ww...', '......www....', 'bbbblllbhhh..', '......vvv....',
           '.....vv.vv...', '....vv...vv..']
    back = ['.............', '..www........', '...wwwww.....', 'bbbblllbhhh..', '...vvvvv.....',
            '..vvv........', '.............']

    return [rows(out, inks), rows(back, inks)]


def butterfly(wing, lit, edge):
    inks = {'w': wing, 'l': lit, 'e': edge, 'b': (58, 42, 40)}
    open_ = ['.ee...ee.', 'ewle.elwe', 'ewllbllwe', '.ewlblwe.', '..ewbwe..', '.ewwbwwe.', '..ee.ee..', '.........']
    half = ['.........', '..ee.ee..', '.ewlelwe.', '..ewblwe.', '..ewbwe..', '...wbw...', '...e.e...', '.........']
    shut = ['....ee...', '...ewle..', '...ewlle.', '....ewle.', '....bwe..', '....b....', '.........', '.........']

    return [rows(pose, inks) for pose in (open_, half, shut, half)]


def moth():
    inks = {'w': (226, 220, 190), 'd': (168, 158, 134), 'b': (96, 86, 76)}

    return [rows(['ww...ww', 'wwwbwww', '.wdbdw.', '..dbd..', '.......'], inks),
            rows(['.......', '..wbw..', '.wwbww.', 'wd.b.dw', 'd.....d'], inks)]


# light on black, added: gold-green, a small hard point, and for the brightest a thin cross of light
def glow():
    core, warm, soft, faint = (255, 244, 150), (176, 184, 50), (74, 76, 14), (30, 34, 6)
    inks = {'c': core, 'w': warm, 's': soft, 'f': faint}
    ember = rows(['.f.', 'fwf', '.f.'], inks)
    lit = rows(['..f..', '.fsf.', 'fscsf', '.fsf.', '..f..'], inks)
    bright = rows(['...f...', '..fsf..', '.fswsf.', 'fswccsf', '.fsccf.', '..fsf..', '...f...'], inks)

    return [ember, lit, bright]


LEAVES = {
    'dry': ((188, 122, 60), (226, 168, 86), (116, 74, 48)),
    'green': ((96, 130, 66), (150, 178, 92), (54, 82, 52)),
    'gold': ((214, 164, 62), (248, 208, 104), (138, 100, 46)),
}
TURNS = [
    ['..ll...', '.llmm..', 'llmmmd.', '.mmmdd.', '...d..d'],
    ['.......', '.lllll.', 'mmmmmmd', '.ddddd.', '.......'],
    ['....l..', '...llm.', '..llmd.', '.lmmd..', 'dmd....'],
    ['..d....', '.dmm...', '.mmml..', '..mll..', '...l...'],
    ['.......', '.......', '.......', '.llmml.', 'dmmmmdd'],
]


def leaves(name):
    mid, lit, dark = LEAVES[name]

    return [rows(turn, {'m': mid, 'l': lit, 'd': dark}) for turn in TURNS]


def straw():
    inks = {'l': (244, 214, 132), 'd': (172, 134, 74)}
    turns = [['l....', '.ll..', '...dd'], ['.....', 'llldd', '.....'], ['...dd', '.ll..', 'l....'],
             ['.....', '.....', 'lllld']]

    return [rows(turn, inks) for turn in turns]


def frog_leap():
    inks = {'o': (24, 52, 34), 'g': (108, 148, 56), 'l': (176, 196, 84), 'w': (236, 232, 190), 'e': (20, 24, 22)}
    rising = ['..........oo..', '.........oleo.', '.......ooggwo.', '.....oolggwo..', '...oolggwwo...',
              '..ogggwwoo....', '.ogoooo.ogo...', 'ogo......o....', 'oo............']
    level = ['..............', '..............', '.........oo...', '....oooooleoo.', '..oolllggggwwo',
             '.oggggwwwwwoo.', 'ogooo....ogo..', 'oo........o...', '..............']

    return [rows(rising, inks), rows(level, inks)]


def fish(canvas, x, y, angle):
    """A silver fish bent to the way it is going."""
    ahead = np.array([np.cos(angle), -np.sin(angle)])
    side = np.array([-ahead[1], ahead[0]])
    for i, half in enumerate((0, 1.4, 0.4, 1.2, 1.9, 2.2, 2.0, 1.6, 0.8, 0)):
        along = np.array([x, y]) + ahead * (i - 5)
        for step in np.arange(-half, half + 0.1, 0.5):
            spot = along + side * step
            belly = step * side[1] > 0.6
            tone = (236, 240, 220) if belly else (78, 122, 120) if step * side[1] < -0.6 else (150, 184, 170)
            dot(canvas, spot[0], spot[1], tone)

    eye = np.array([x, y]) + ahead * 2.6
    dot(canvas, eye[0], eye[1], (20, 44, 48))


def fish_leap():
    """Up out of the water, over and back: the splash it leaves and the one it makes."""
    frames = []
    for frame in range(8):
        canvas = blank(29, 22)
        share = (frame + 0.5) / 8
        x, y = 5 + share * 19, 20 - np.sin(share * np.pi) * 14
        fish(canvas, x, y, np.arctan(np.cos(share * np.pi) * 14 * np.pi / 19))
        for at, age in ((5, frame), (24, frame - 6)):
            if 0 <= age < 4:
                for dx, up in ((-2, 2), (0, 3), (2, 2), (-3, 1), (3, 1)):
                    dot(canvas, at + dx * (1 + age * 0.4), 21 - up * max(0, 2 - age * 0.7), (232, 244, 226, 255 - age * 50))
                for dx in range(-3 - age, 4 + age, 2):
                    dot(canvas, at + dx, 21, (206, 232, 214, 220 - age * 40))

        frames.append(Image.fromarray(canvas))

    return frames


HIDE, LIT, DARK, BAND, LINE = (108, 112, 78), (168, 164, 104), (74, 78, 62), (204, 192, 130), (32, 36, 34)
# each foot's place along the ground in the walk's four beats, and whether it is lifted
STEPS = [(0, 0), (-2, 0), (0, 1), (2, 0)]


def monitor(beat, walking, tongue=0, head_up=0):
    """A water monitor, head to the right: a long whipping tail, a heavy barrel, four bent legs."""
    picture = Image.new('RGBA', (43, 15))
    pen = ImageDraw.Draw(picture)
    sway = [0, 1, 0, -1][beat] if walking else 0
    pen.line([(1, 12 + sway), (7, 11), (12, 9 - sway), (17, 8)], fill=DARK, width=1)
    pen.line([(7, 11), (12, 9 - sway), (19, 8)], fill=HIDE, width=2)
    legs = [(17, 0, -2), (28, 2, 2), (20, 2, -2), (31, 0, 2)]
    for number, (hip, offset, knee) in enumerate(legs):
        step, up = STEPS[(beat + offset) % 4] if walking else (0, 0)
        tone = DARK if number < 2 else HIDE
        pen.line([(hip, 8), (hip + knee, 10), (hip + knee // 2 + step, 13 - up)], fill=tone, width=2)
        pen.point([(hip + knee // 2 + step + 2, 13 - up)], fill=tone)

    pen.ellipse([15, 5, 32, 11], fill=HIDE)
    pen.line([(17, 5), (30, 5)], fill=LIT)
    pen.line([(17, 10), (30, 10)], fill=DARK)
    for x in (19, 23, 27):
        pen.point([(x, 6), (x + 1, 7), (x, 8)], fill=BAND)

    top = 4 - head_up
    pen.polygon([(29, 6), (34, top), (37, top), (40, top + 2), (37, top + 3), (33, 9), (29, 9)], fill=HIDE)
    pen.line([(33, top), (37, top)], fill=LIT)
    pen.point([(36, top + 1)], fill=LINE)
    pen.point([(38, top + 2), (37, top + 3), (35, top + 3)], fill=BAND)
    if tongue:
        pen.line([(40, top + 2), (40 + tongue, top + 2)], fill=(214, 96, 92))
        if tongue > 1:
            pen.point([(42, top + 1), (42, top + 3)], fill=(214, 96, 92))

    return Image.fromarray(outlined(np.asarray(picture), LINE))


def build():
    return {
        **framed('bc-dragon-red', dragonfly((170, 62, 48), (232, 110, 62))),
        **framed('bc-dragon-blue', dragonfly((38, 108, 138), (94, 196, 196))),
        **framed('bc-fly-white', butterfly((236, 232, 206), (255, 252, 232), (112, 116, 108))),
        **framed('bc-fly-gold', butterfly((232, 156, 50), (255, 214, 100), (108, 60, 36))),
        **framed('bc-moth', moth()),
        **framed('bc-glow', glow()),
        **framed('bc-leaf-dry', leaves('dry')),
        **framed('bc-leaf-green', leaves('green')),
        **framed('bc-leaf-gold', leaves('gold')),
        **framed('bc-straw', straw()),
        **framed('bc-frog-leap', frog_leap()),
        **framed('bc-fish-leap', fish_leap()),
        **framed('bc-monitor', [monitor(beat, True) for beat in range(4)]),
        **framed('bc-monitor-rest', [monitor(0, False, tongue, up)
                                     for tongue, up in ((0, 1), (0, 1), (1, 1), (2, 1))]),
    }


if __name__ == '__main__':
    keep(build())
