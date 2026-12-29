"""What is alive on the river, the bridge and the stair: buffalo, butterflies and swallows cut from
the paintings; egrets, mynas, the kingfisher, frog, crab, dragonfly, leaping fish, gecko and the
hill's macaques as pb_life_*.py draw them."""
import pb_life_cave as cave
import pb_life_egret as egret
import pb_life_kingfisher as kingfisher
import pb_life_monkey as monkey
import pb_life_myna as myna
import pb_life_water as water
from pb_art import BACKDROPS
from pb_dress_day_tools import MADE, bit, box, canvas, play, small, stand
from pb_dress_day_moves import nudged
from pb_life_tools import on_canvas

HEAD = (0.6, 0.0, 1.0, 0.62)


def padded(frames):
    width = max(frame.width for frame in frames)
    height = max(frame.height for frame in frames)

    return [stand(canvas(width, height), frame, (width - frame.width) // 2) for frame in frames]


def beasts():
    standing = small(bit('life-buffalo', 1), factor=0.64)
    bird = (0.2, 0.0, 0.62, 0.3)
    play('buffalo', [standing, standing, nudged(standing, bird, dy=1), nudged(standing, HEAD, dy=1)],
         'river', 26, sink=1)
    for name, index, factor in (('buffalo-wading', 0, 0.62), ('buffalo-resting', 2, 0.62),
                                ('buffalo-calf', 5, 0.66)):
        beast = small(bit('life-buffalo', index), factor=factor)
        play(name, [beast, beast, beast, nudged(beast, HEAD, dy=1)], 'river', 34,
             sink=3 if index == 0 else 1)


def record(name, frames, group, period=0, sink=None):
    """Saves a drawn animal as it is, a letter a pixel, and writes it down for the tables. A period of
    0 is a still piece."""
    frames = on_canvas(frames)
    top = min(frame.getchannel('A').getbbox()[1] for frame in frames if frame.getchannel('A').getbbox())
    frames = [frame.crop((0, top, frame.width, frame.height)) for frame in frames]
    for i, frame in enumerate(frames):
        suffix = f'-{i}' if period else ''
        frame.save(BACKDROPS / 'dress' / f'{name}{suffix}.png', optimize=True)

    extra = {} if sink is None else {'sink': sink}
    count = len(frames) if period else 0
    MADE[name] = {'group': group, 'frames': count, 'size': frames[0].size, 'period': period, **extra}


def birds():
    record('egret', egret.standing(), 'river', 30, sink=0)
    record('egret-flying', egret.flying(), 'river', 9)
    record('kingfisher', kingfisher.sits(), 'river', 28)
    record('kingfisher-dive', kingfisher.dives(), 'river', 20)
    mynas()


def mynas():
    """Three looks on a cover (still, calling, pecking) and eight frames as it flies off."""
    record('myna', myna.sits(), 'covers', 40)
    record('myna-flight', myna.flying(), 'covers', 4)


def water_things():
    frogs, _ = water.frogs()
    record('frog', frogs, 'river', 24)
    record('crab', water.crabs(), 'river', 20)
    record('dragonfly', water.dragonfly(), 'river', 3)
    record('fish-leap', water.fish_leap_piece(), 'river', 6)
    record('tokay-gecko', cave.geckos(), 'stair', 30)


def macaques():
    record('monkey-sit', monkey.sits(), 'stair', 30)
    record('monkey-banana', monkey.bananas(), 'stair', 20)
    record('monkey-walk', monkey.walks(), 'stair', 14)
    record('monkey-crouch', monkey.crouches(), 'stair', 24)
    record('monkey-groom', monkey.grooming(), 'stair', 18)
    record('monkey-leap', [monkey.leap()], 'stair')


def animals():
    birds()
    water_things()
    macaques()


# side views of the butterflies, drawn by hand
BUTTERFLY = (('oo...oo', 'oOo.oOo', 'oOOkOOo', '.oOkOo.', '.ooko..', '..o....'),
             ('.oo....', '.oOo...', '.oOOk..', '..oOk..', '..ook..', '...o...'),
             ('...o...', '..oO...', '..oOk..', '...Ok..', '...ok..', '.......'))


def drawn(grid, inks):
    out = canvas(len(grid[0]), len(grid))
    for y, line in enumerate(grid):
        for x, mark in enumerate(line):
            if mark != '.':
                out.putpixel((x, y), (*inks[mark], 255))

    return out


def butterflies():
    for name, wing, light in (('butterfly-cream', (214, 176, 92), (248, 234, 150)),
                              ('butterfly-orange', (200, 98, 30), (250, 164, 40))):
        inks = {'o': wing, 'O': light, 'k': (60, 40, 30)}
        beat = [drawn(BUTTERFLY[i], inks) for i in (0, 1, 2, 1)]
        play(name, beat, 'stair', 5)


def swallows():
    wide, folded = (small(box('life-small', *area), factor=0.45)
                    for area in ((159, 77, 188, 113), (190, 68, 215, 100)))
    play('swallow', padded([wide, folded]), 'stair', 8)


def build():
    beasts()
    butterflies()
    swallows()
    animals()
