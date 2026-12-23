"""The Pole Vaulter going over the top of his vault: laid back from the pole as his legs swing up, flat on his back feet
first, and folding again. No picture shows it, so his head and his chest are drawn by hand and the rest round its bones."""
from bm_raider_layers import stacked
from bm_raider_vaulter_bodies import fist_at
from bm_raider_vaulter_coil import coil
from bm_raider_vaulter_feet import loose_leg
from bm_raider_vaulter_heads import KEY, TAILS
from bm_raider_vaulter_limbs import bare_arm, creased, leg
from bm_raider_vaulter_parts import STAGE

# his head laid half back
HEAD = '''
.....kk.k.....
...kkskkkkr...
..kskkskkrrw..
.kskkkkkwwrro.
kksskkkrrwddoo
.kskkkwwrdkkoo.
kskkkrrwkoowkoo
.kkkrwwkkooooooo
..krrrkkdnoooook
...wrkkkddooook.
....rkkkddoooooo
......kkndooomo.
........nddmmm..
'''
# his vest on its back, from his collar to the belt: the opening and his chest on top, the rope's strap down across it
CHEST = dict(
    rising='''
.....ooo...........
....mmooo..........
...nmmooooo........
...nbbbLooou.......
..bbuubbLLouy......
..bbuuuubLLuyc.....
..bbuuuuuuuuyc.....
...bbuuuuuuuuyc....
...bbbuuuuuuuyc....
....bbuubuuuuuyc...
....bbuuubuuuuyc...
.....bbuuuuuuuuyc..
.....bbbuuubuuuyc..
......bbbuuuubuuyq.
.......bbbbuuuubyqh
........bbbbbuubqqh
..........bbbbbqqh.
............bbqqh..
''',
    level='''
......ooouyc........
...mooobLLuycuu.....
.mmmoobLLuuuycuuu...
.nmmbbLLuuuuuycuuuq.
.nbbbLuuuuuuuuycuuqh
.bbuuuuuuuuubuuycbqh
..buuuuubuuuuubuycqh
..bbuuuubbuuubuubycq
...bbbbuubbuubbbbbq.
.....bbbbbbbbbbb....
''',
    falling='''
......ooo...........
....mooobyc.........
...mmoobLLyc........
..nmmobLLuuycu......
..nbbbLuuuuuycuuu...
..bbuuuuuuuuuycuuu..
...buuuuuuuubuycuuq.
...bbuuubuuubbuycqh.
....bbbuuuuuubuuycq.
......bbbbuuubbuqh..
.........bbbbbbbqq..
............bbbq....
''',
)
CHEST_KEY = KEY | dict(L='blue_light', q='cloth_dark', h='cloth_shade', y='straw', c='cloth_shade')

# as his legs swing up, as his hips pass his hands, flat over the top, and as he starts to fall and folds, feet first:
# where his head, his krama's ends and his chest are, his arms' and his legs' joints, near and far, from the body out,
# the folds of his breeches, the coil, and what is drawn over what
OVER = dict(
    rising=dict(
        head=(-10, 55), tails=(-16, 49), chest=(-5, 42), near_arm=((-2, 39), (1.5, 30), (12.5, 29.5)), far_arm=((5, 39), (8, 39), (15, 37)),
        near_leg=((9, 26), (19.5, 32), (30.5, 35), 76), far_leg=((10, 28), (18.5, 36.5), (28.5, 43.5), 92),
        rope=((0, 27), (-3.5, 30), (-5.5, 35), (-4, 40)),
        order='far_arm rope far_leg tails chest near_leg pole far_hand head near_arm near_hand',
    ),
    tipping=dict(
        body='rising', head=(-13, 52), tails=(-19, 47), chest=(-8, 40), near_arm=((-5, 36), (-3, 27), (2, 19)), far_arm=((2, 34), (6, 30), (5, 25)),
        near_leg=((6, 25), (16, 32.5), (26.5, 37.5), 84), far_leg=((7, 28), (15, 37.5), (24.5, 45), 100),
        rope=((-1, 24), (-5.5, 27), (-8, 32), (-7, 37)),
        order='rope far_leg near_leg pole far_arm far_hand tails chest head near_arm near_hand',
    ),
    level=dict(
        body='level', head=(-17, 50), tails=(-23, 44), chest=(-3, 42), near_arm=((1, 37), (-4, 28.5), (-3.5, 18.5)), far_arm=((3, 36), (4, 30), (-1.5, 24.5)),
        near_leg=((18, 36), (26, 37.5), (39, 41), (42, 46.5)), far_leg=((18, 38.5), (24, 42), (36, 47), (38, 53)),
        folds=(((20, 39), (23, 36)), ((25, 40), (27, 37))), rope=((12, 34), (8, 30.5), (3, 31), (-2, 35)),
        order='pole far_arm far_hand rope far_leg near_leg tails chest head near_arm near_hand',
    ),
    falling=dict(
        body='falling', head=(-17, 47), tails=(-23, 41), chest=(-3, 37), near_arm=((2, 34), (-8, 31), (-17, 31)), far_arm=((3, 36), (-7, 34), (-15, 34)),
        near_leg=((17, 25), (26, 26.5), (34, 14), (40, 16.5)), far_leg=((17, 28), (27, 30.5), (39, 23.5), (43.5, 27.5)),
        folds=(((20, 29), (22, 25)), ((24, 27), (25, 23))), rope=((13, 25), (8, 24), (3, 26), (-2, 31)),
        order='rope far_leg near_leg tails chest head pole far_arm far_hand near_arm near_hand',
    ),
    folding=dict(
        body='rising', head=(-11, 48), tails=(-17, 44), chest=(-7, 36), near_arm=((-4, 33), (-13, 31), (-18, 38)), far_arm=((2, 33), (7, 40), (5, 47)),
        near_leg=((7, 19), (17, 20), (13, 8), (19, 5)), far_leg=((8, 21), (20, 23), (20, 11), (26.5, 9)),
        folds=(((11, 22), (13, 18)), ((15, 21), (16, 17))), rope=((-1, 21), (-5, 24), (-7.5, 29), (-6, 34)),
        order='rope far_leg near_leg pole far_arm far_hand tails chest head near_arm near_hand',
    ),
)


def stretched(table):
    return loose_leg(*table['near_leg']), loose_leg(*table['far_leg'], near=False)


def folded(table):
    return creased(leg(*table['near_leg']), 'cloth_shade', *table['folds']), leg(*table['far_leg'], near=False)


def flying(name, stick, kind):
    """On the pole or over the top of it, his hands the last of him to leave the `stick`."""
    table = OVER[name]
    near, far = stretched(table) if 'folds' not in table else folded(table)

    parts = dict(
        pole=stick, rope=coil(*table['rope']), far_leg=far, near_leg=near,
        tails=STAGE.painted(TAILS[kind], *table['tails'], KEY), head=STAGE.painted(HEAD, *table['head'], KEY),
        chest=STAGE.painted(CHEST[table.get('body', name)], *table['chest'], CHEST_KEY),
        near_arm=bare_arm(*table['near_arm']), near_hand=fist_at(table['near_arm'][-1]),
        far_arm=bare_arm(*table['far_arm'], False), far_hand=fist_at(table['far_arm'][-1]),
    )

    return stacked(*(parts[name] for name in table['order'].split()))
