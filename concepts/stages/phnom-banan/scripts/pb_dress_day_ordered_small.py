"""The ordered front plants as dressing, and the hill's macaques."""
from pb_dress_day_tools import canvas, keep, mirrored, play, small, stand, swayed
from pb_dress_day_life import padded
from pb_dress_day_ordered import olive, thing


def plants():
    named = (('big-fern', 0.7), ('broad-leaf', 0.66), ('blade-grass', 0.75), ('moss-rocks', 0.8),
             ('old-root', 0.75), ('frangipani-sprig', 0.66), ('bamboo-stump', 0.7))
    for index, (name, factor) in enumerate(named):
        piece = small(olive(thing('front-plants', index, 418)), factor=factor)
        keep(name, piece, 'stair', sink=2)
    vine = small(olive(thing('front-plants', 7, 418)), factor=0.72)
    play('vine-curtain', [swayed(vine, shift, fixed=0.15, hung=True) for shift in (0, 1, 2, 1)],
         'stair', 18)


def macaque(index):
    return small(thing('macaque', index), factor=0.58)


def pair():
    """Two sitting close, one grooming the other."""
    groomer, groomed = macaque(1), mirrored(macaque(0))
    frames = []
    for one in (groomer, groomer, macaque(0), groomer):
        out = canvas(28, max(one.height, groomed.height))
        stand(out, groomed, 28 - groomed.width)
        stand(out, one, 0)
        frames.append(out)

    return frames


def monkeys():
    sit, scratch, eat, step, stride, crouch, leap, land = (macaque(i) for i in range(8))
    play('monkey-sit', padded([sit, sit, sit, scratch]), 'stair', 30)
    play('monkey-banana', padded([eat, sit, eat, eat]), 'stair', 20)
    play('monkey-walk', padded([step, stride]), 'stair', 14)
    play('monkey-crouch', padded([crouch, crouch, land, crouch]), 'stair', 24)
    play('monkey-groom', pair(), 'stair', 18)
    keep('monkey-leap', leap, 'stair')


def build():
    plants()
    monkeys()
