"""Phnom Banan's small life that moves, drawn a letter a pixel to sit with the dressing's animals
(pb_dress_day_life.py): egrets, swallows and a kingfisher on the wing, small bats, leaping fish (those
four from pb_life_*.py), a calf and far boats, leaves and frangipani coming down, fireflies, krama tassels in
the wind and the minnows under the clear water. All face right.
"""
import numpy as np

import pb_life_bats as bats
import pb_life_egret as egret
import pb_life_kingfisher as kingfisher
import pb_life_water as water
from pb_air_tools import inked, picture
from pb_life_tools import on_canvas

# egrets far off, seven pixels
EGRET = {'w': (252, 248, 226), 'c': (230, 214, 168), 'o': (228, 144, 52)}
EGRET_FAR = [['..ww...', '..wc...', 'ccwwwwo', '...c...'], ['.......', 'wwc....', 'ccwwwwo', '..c....'],
             ['.......', '.......', 'ccwwwwo', '..wwc..']]

# swallow: blue-slate back, cream belly, rust throat, forked tail
SWALLOW = {'b': (34, 52, 66), 'm': (66, 92, 106), 'c': (236, 226, 188), 'r': (188, 100, 48), 'k': (16, 24, 32)}
SWALLOW_FLY = [
    ['.....b.....', '....bb.....', '....bm.....', 'bb..mmb....', '.bbbbmbbrk.', 'bb..cccccr.', '...........'],
    ['...........', '...bbm.....', '....mmm....', 'bb..bmmbb..', '.bbbbbbbrk.', 'bb..cccccr.', '...........'],
    ['...........', '...........', '...........', 'bb.........', '.bbbbmmbrk.', 'bb.bmmccr..', '..bbm......'],
    ['...........', '...........', '...........', 'bb...mmm...', 'mbbbbbmbrk.', 'bb..cccccr.', '...........'],
]

# far boats on the river: a long low hull, a mat roof, a man at the pole under a straw hat
BOAT = {'h': (86, 74, 44), 'H': (150, 122, 68), 'r': (190, 164, 100), 'R': (222, 200, 134), 'm': (112, 96, 54),
        's': (58, 66, 48), 'y': (232, 204, 112), 'w': (220, 222, 164, 210), 'W': (176, 190, 134, 170),
        'p': (110, 88, 52)}
BOAT_MAT = [
    '..............................p.......',
    '..............................p.......',
    '............RRRRRRRR.........yyyy.....',
    '..........RRrrrrrrrRR.........ss......',
    '.........RrrmrrmrrmrrR........sss.....',
    'HH.......rrmrrmrrmrrr........pss.....H',
    '.HHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHH',
    '..hhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhh.',
    '...hhhhhhhhhhhhhhhhhhhhhhhhhhhhhhh.p..',
    '.wwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwww.',
    '.....WWWW....WWWWWW....WWW.......WW...',
]
BOAT_FISH = [
    '..................p.......',
    '.................yyy......',
    '..................s.....p.',
    'H................sss...p.H',
    'HHHHHHHHHHHHHHHHHHHHHHpHHH',
    '.hhhhhhhhhhhhhhhhhhhhhhhh.',
    '..wwwwwwwwwwwwwwwwwwwwww..',
    '.....WWW......WWWW.....W..',
]

# a tokay's and a frog's voices need no marks; the krama tassel hangs from a knot and leans in the wind
TASSEL = {'s': (120, 90, 52), 'k': (84, 50, 30), 'r': (172, 54, 40), 'R': (212, 90, 56), 'c': (240, 222, 180)}
TASSELS = [
    ['.s..', '.s..', 'kkk.', 'rRr.', 'cRc.', 'rRr.', 'cRc.', 'r.r.', '..r.'],
    ['.s..', '.s..', '.kkk', '.rRr', '.cRc', '.rRr', '.cRc', '.r.r', '.r..'],
    ['.s..', '.s..', 'kkk.', 'rRr.', 'cRc.', 'rRr.', 'cRc.', 'r.r.', 'r...'],
    ['.s..', '.s..', 'kkk.', 'rRr.', '.cRc', '.rRr', '.cRc', '.r.r', '...r'],
]

# leaves and frangipani coming down: three turns of the fall, and one lying
LEAVES = {
    'leaf': {'a': (168, 164, 84), 'b': (110, 122, 66), 'c': (206, 190, 104)},
    'leaf-dry': {'a': (204, 160, 80), 'b': (150, 102, 56), 'c': (232, 198, 116)},
}
LEAF_TURNS = [['.ac.', 'aaab', '.b..'], ['aaacc', '.bbb.'], ['.c', 'ac', 'aa', 'ab', 'b.']]
LEAF_LYING = ['.aac..', 'bbaaac']
PETAL = {'w': (255, 250, 228), 'c': (248, 232, 180), 'y': (244, 188, 56), 'o': (214, 128, 40), 's': (196, 176, 130)}
FLOWER_TURNS = [['..w..', 'wwcww', '.wyw.', 'cw.wc', 'c...c'], ['.cwc.', 'wwoww', '.cwc.'],
                ['.w.', 'cw.', 'cy.', 'cw.', '.c.']]
FLOWER_LYING = ['.wcw.', 'scyys']


# a candle's flame on its wick, painted over the niche's still ones
WICK = {'y': (255, 246, 190), 'o': (255, 180, 70), 'r': (214, 110, 40)}
WICKS = [['.o.', '.y.', '.y.'], ['o..', '.y.', '.y.'], ['.r.', '.o.', '.y.'], ['..o', '.y.', '.y.']]


# a weathered bamboo stake standing in the river, a ring of light at its water line; and a lip of
# mossy laterite a spring wells out from
STAKE = {'l': (206, 170, 96), 'm': (146, 112, 60), 'd': (78, 58, 34), 'k': (40, 32, 22), 'w': (232, 232, 188, 220),
         'g': (98, 112, 58)}
STAKE_ROWS = (['..lmd..', '..ldk..', '..lmd..', '..lmd..', '..kkk..', '..lmd..', '..lmd..', '..lmd..']
              + ['..lmd..'] * 7 + ['..lgg..', '..ggd..', '..lmd..', '..lmd..', '.wlmdw.', 'w.....w'])
SPOUT = {'a': (170, 112, 66), 'b': (130, 80, 50), 'c': (84, 52, 38), 'h': (208, 150, 90), 'g': (110, 124, 56),
         'G': (150, 158, 72), 'w': (232, 244, 220)}
SPOUT_ROWS = ['.GGgG..gG...', 'hgahhagahhg.', 'aaabaaabaaab', 'abbcbbbcbbbc', '.ccbwwwwbcc.', '..cc.ww.cc..']


# a calf cooling beside its mother, in the dressing's buffalo colours: head up, then an ear flicked
CALF = {'a': (1, 5, 11), 'i': (59, 65, 75), 'h': (35, 45, 53), 'l': (80, 91, 84), 'o': (195, 183, 125),
        'w': (174, 196, 156, 210)}
CALF_ROWS = [
    '.....................aa...aa..',
    '....................aooa.aoa..',
    '.....................aaaaaa...',
    '.........aaaaaa......allllaa..',
    '......aaallllllaaaaaaaliiiiia.',
    '....aallllllllllllllliiiahiiaa',
    '...alliiiiiiiiiiiiiiiiiiiiiill',
    '..alihiiiiiiiiiiiiiiiiiiiahhha',
    '..aihhhiiiiiiihhiiiiiiihha.aa.',
    '..ahhhhhhhhhhhhhhhhhhhhha.....',
    '.wwwwwww.wwwwwwwwwww.wwwwww...',
]
CALF_FLICK = CALF_ROWS[:1] + ['....................aooa..aa..', '.....................aaaaaa...'] + CALF_ROWS[3:]


def turned(rows, colours):
    return inked(rows, colours)


def fireflies():
    """A spark that swells from a dim point to a little halo and fades: four strengths."""
    out = {}
    for i, (core, halo) in enumerate([(110, 0), (200, 36), (255, 74), (190, 40)]):
        pixels = np.zeros((5, 5, 4))
        pixels[1:4, 1:4] = (232, 222, 110, halo)
        pixels[2, 0:5:4] = (232, 222, 110, halo // 2)
        pixels[0:5:4, 2] = (232, 222, 110, halo // 2)
        pixels[2, 2] = (255, 246, 170, core)
        out[f'air-firefly-{i}'] = picture(pixels)

    return out


def shoal():
    """The minnows of a shoal, drawn under the line by the engine: olive-silver, its flank catching
    the light as it turns."""
    ink = {'h': (232, 238, 190), 'b': (160, 170, 118), 'd': (46, 72, 56), 'e': (20, 40, 34), 't': (100, 126, 86),
           'w': (252, 250, 222)}
    rows = [['t...ddd..', '.tddbbbd.', '..bhhhbeb', '.t..bbb..'],
            ['....ddd..', 'ttddbbbd.', '..bhhhbeb', '....bbb..'],
            ['....ddd..', 'ttbhhhbd.', '..wwwwheb', '....hhb..']]

    return {f'shoal-fish-{i}': inked(one, ink) for i, one in enumerate(rows)}


def numbered(name, frames):
    return {f'air-{name}-{i}': frame for i, frame in enumerate(frames)}


def animals():
    """What flies and leaps, drawn by pb_life_*.py."""
    far_sit, far_dive, far_fly = kingfisher.far()
    out = numbered('egret-fly', egret.flying()) | numbered('egret-mid', egret.flying_mid())
    out |= numbered('egret-stand-far', on_canvas(egret.standing_far()))
    out |= numbered('egret-far', [turned(rows, EGRET) for rows in EGRET_FAR])
    out |= numbered('kingfisher-fly', kingfisher.flying()) | numbered('kingfisher-far-sit', far_sit)
    out |= numbered('kingfisher-far-fly', far_fly) | {'air-kingfisher-far-dive': far_dive}

    return out | numbered('bat', bats.flaps()) | numbered('leap', water.leap_frames())


def build():
    out = fireflies() | shoal() | animals()
    for i, rows in enumerate(SWALLOW_FLY):
        out[f'air-swallow-{i}'] = turned(rows, SWALLOW)

    out['air-calf-0'] = turned(CALF_ROWS, CALF)
    out['air-calf-1'] = turned(CALF_FLICK, CALF)
    out['air-boat-mat'] = turned(BOAT_MAT, BOAT)
    out['air-boat-fish'] = turned(BOAT_FISH, BOAT)
    for i, rows in enumerate(TASSELS):
        out[f'air-tassel-{i}'] = turned(rows, TASSEL)

    for name, ink in LEAVES.items():
        out |= {f'air-{name}-{i}': inked(rows, ink) for i, rows in enumerate(LEAF_TURNS)}
        out[f'air-{name}-lying'] = inked(LEAF_LYING, ink)

    out |= {f'air-petal-{i}': inked(rows, PETAL) for i, rows in enumerate(FLOWER_TURNS)}
    out['air-petal-lying'] = inked(FLOWER_LYING, PETAL)
    out |= {f'air-wick-{i}': inked(rows, WICK) for i, rows in enumerate(WICKS)}
    out['air-off'] = inked(['.'], {})
    out['air-stake'] = inked(STAKE_ROWS, STAKE)
    out['air-spout'] = inked(SPOUT_ROWS, SPOUT)

    return out
