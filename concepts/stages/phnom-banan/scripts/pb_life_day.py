"""What lives on the river, the bridge and the naga stair: which painted poses make each motion, and how many of the
painting's pixels go into one of the game's. The first name of a motion is its file: `dress/myna` is dress/myna-0.png on."""
from PIL import Image

from pb_life_cut import FLIP, aired, beating, on_one_canvas, pose, standing, unlined

HAZE = (206, 220, 208)
PALE = (246, 244, 228)
SLATE = (84, 110, 124)
# the big heron-white birds: standing, wading, and three beats of a flight
STANDS = [('egret', 1, {}), ('egret', 0, dict(part=(0, 0.2, 0.52, 1)))]
FLIES = [('egrets', 0, {}), ('egrets', 2, {}), ('egrets', 1, dict(part=(0, 0, 0.482, 1)))]


def cut(poses, **also):
    return [pose(name, which, **{**options, **also}) for name, which, options in poses]


def egrets():
    near, stand = cut(FLIES, flip=True), cut(STANDS)
    paler = [aired(each, PALE, 0.4) for each in near]
    far = [aired(each, PALE, 0.24) for each in stand]

    return {
        'dress/egret': standing(stand, 21), 'fx/air-egret-fly': beating(near, 14.5),
        'fx/air-egret-mid': beating(paler, 21), 'fx/air-egret-stand-far': standing(far, 36),
        'fx/air-egret-far': beating([aired(unlined(each), PALE, 0.55) for each in near], 38),
    }


def kingfishers():
    sits = [pose('kingfisher', 1, part=(0, 0, 1, 0.71)), pose('kingfisher', 3)]
    flies = [pose('kingfisher', 0), pose('kingfisher', 2, part=(0, 0, 0.7, 1))]
    dives = [pose('kingfisher', 3, turn=24)]
    pale = lambda poses: [aired(each, HAZE, 0.16) for each in poses]

    return {
        'dress/kingfisher': standing(sits, 16), 'dress/kingfisher-dive': standing(dives, 16),
        'fx/air-kingfisher-fly': beating(flies, 16),
        'fx/air-kingfisher-far-sit': standing(pale(sits), 25), 'fx/air-kingfisher-far-dive': standing(pale(dives), 25),
        'fx/air-kingfisher-far-fly': beating(pale(flies), 25),
    }


def mynas():
    sits = [pose('small', 15), pose('small', 16)]
    # off it goes, wings up, half down, down
    flies = [pose('myna', 0), pose('myna', 2), pose('myna', 3)]

    return {'dress/myna': standing(sits, 10.5), 'dress/myna-flight': beating(flies, 23)}


def small_fliers():
    dragonflies = [pose('small', 7), pose('small', 6)]
    orange = [pose('insects', 14), pose('insects', 11)]
    cream = [pose('own', 3), pose('insects', 12)]
    cream[0] = cream[0].resize([round(edge * 1.35) for edge in cream[0].size], 0)

    return {
        'dress/dragonfly': beating(dragonflies, 20), 'dress/butterfly-orange': standing(orange, 23),
        'dress/butterfly-cream': standing(cream, 23),
        'fx/air-swallow': beating([aired(pose('swifts', which), SLATE, 0.36) for which in (0, 2, 3)], 13.5),
    }


def fish():
    """one fish, its tail swung as it was painted, laid level for the shoals and nose down for the end of a leap"""
    leaps = [pose('small', 9), pose('small', 10), pose('small', 11), pose('small', 10, turn=62)]
    swims = [pose('small', 11), pose('small', 10, turn=17), pose('small', 11, turn=-4), pose('small', 9, turn=38)]
    middle = [(-each.width / 2, -each.height / 2) for each in leaps]
    still = [(-each.width / 2, -each.height / 2) for each in swims]
    kinds = [frame for scale in (17, 21, 26) for frame in on_one_canvas(swims, still, scale)]

    return {'fx/air-leap': on_one_canvas(leaps, middle, 14), 'fx/shoal-fish': kinds}


def bobbing(picture, scale):
    """what swims, and the same a game pixel deeper in the water"""
    deeper = Image.new('RGBA', (picture.width, picture.height))
    deeper.alpha_composite(picture.crop((0, 0, picture.width, picture.height - scale)), (0, scale))

    return [picture, deeper]


def beasts():
    monkeys = [pose('macaque', which) for which in (1, 2, 3)]
    frogs = [pose('small', 2), pose('small', 1), pose('small', 0)]
    wading = [pose('buffalo', 1), pose('buffalo', 0)]
    calf = bobbing(aired(pose('calf', 5), HAZE, 0.22), 9)
    tokay = pose('own', 11)

    return {
        'dress/st-macaque': beating(monkeys, 8), 'dress/st-macaque-leap': standing([pose('macaque', 0)], 8),
        'dress/frog': standing(frogs, 12), 'dress/zs-tokay': standing([tokay, tokay.transpose(FLIP)], 12),
        'dress/rb-wader': standing([aired(each, HAZE, 0.22) for each in wading], 9), 'dress/rb-calf': standing(calf, 9),
    }


def litter():
    """a leaf and a frangipani flower at three turns of their fall, and lying"""
    out = {}
    for name, which in (('leaf', 16), ('leaf-dry', 12)):
        out[f'fx/air-{name}'] = standing([unlined(pose('leaves', which, turn=turn)) for turn in (0, 40, -46)], 27)
        out[f'fx/air-{name}-lying'] = standing([unlined(pose('leaves', which, turn=44))], 27)
    out['fx/air-petal'] = standing([unlined(pose('leaves', each)) for each in (3, 6, 5)], 29)
    out['fx/air-petal-lying'] = standing([unlined(pose('leaves', 6, part=(0, 0, 1, 0.62)))], 29)

    return out


def boats():
    mat, laden = (aired(pose('boats', which), HAZE, 0.3) for which in (1, 0))

    return {'fx/air-boat-mat': standing([mat], 13.5), 'fx/air-boat-fish': standing([laden], 18)}


FAR = ('fx/air-egret-mid', 'fx/air-egret-stand', 'fx/air-egret-far', 'fx/air-kingfisher-far', 'dress/rb-', 'fx/air-boat', 'fx/shoal')
LOW = ('dress/frog', 'dress/st-macaque', 'dress/dragonfly', 'dress/butterfly', 'fx/air-leaf', 'fx/air-petal')


def sheet_of(name):
    if name == 'dress/zs-tokay':
        return 'wall'

    return 'far' if name.startswith(FAR) else 'low' if name.startswith(LOW) else 'near'


def motions(sheet):
    """`far` is what is seen through the river's haze or its water, `low` what is small and bright: the birds' dark
    browns would take its colours on one sheet with them; `wall` is the tokay, whose own few colours keep its spots whole"""
    every = {**egrets(), **kingfishers(), **mynas(), **small_fliers(), **fish(), **beasts(), **litter(), **boats()}

    return {name: poses for name, poses in every.items() if sheet_of(name) == sheet}
