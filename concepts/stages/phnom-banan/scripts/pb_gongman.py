"""The Gong Bearer's sheet, from the twelve poses of ChatGPT's two strips of him (../chatgpt/gongman-move.png and
gongman-fight.png), every pixel by the user's Pixelize (pb_raider_sheet.py).

    ~/flux3-env/bin/python -B pb_gongman.py [--look <folder>]

writes assets/sprites/enemies/gongman.png; `python3 tools/pack_enemy_sheets.py gongman` then packs what the game loads."""
from pb_art import grown
from pb_raider_poses import LINE, Strip, laid, moved, part, pose, turned, without
from pb_raider_sheet import Frame, write

# between the lunge's legs the painter left the magenta half covered
STAINED = (slice(434, 474), slice(1056, 1099))


# the checks of his kerchief are as small as a game pixel, and beside white they would come out as skin: all their reds go
# into this one
CHECK = (196, 18, 30)


def ready(values):
    """The painter's thin teal light down his back is the outline there and goes the outline's colour; the kerchief's reds
    become one."""
    red, green, blue = (values[..., i].astype(int) for i in range(3))
    values[(values[..., 3] > 0) & (green > red + 25) & (blue > red + 12), :3] = LINE
    # not at his edge, where the magenta has left a red of its own
    inner = ~grown(values[..., 3] == 0, 3)
    values[inner & (red > 170) & (red > green * 2.4), :3] = CHECK

    return values


def unstained(values):
    values = ready(values)
    patch = values[STAINED]
    patch[patch[..., 0].astype(int) - patch[..., 1] > 34] = 0

    return values


# the fight strip is painted a sixth smaller
MOVE = Strip('gongman-move', 6.4, 572, (172, 560, 934, 1270, 1632, 2040), ready)
FIGHT = Strip('gongman-fight', 5.45, 539, (182, 494, 812, 1120, 1575, 1956), unstained)

# with the mallet raised: its head and the haft up to the fist, and the gong with the hand that carries it
MALLET = [(88, 180), (98, 145), (140, 145), (140, 192), (104, 196), (92, 204)]
HAFT = (90, 191)
GONG = [(240, 220), (312, 220), (346, 280), (346, 415), (212, 415), (212, 290), (232, 262)]
GRIP = (275, 245)
# in the lunge: the far arm and the gong, all that is not behind the near fist, and where that fist holds
SHOVED = [(1184, 262), (1260, 215), (1385, 215), (1385, 415), (1232, 415), (1232, 356), (1256, 350), (1258, 318),
          (1215, 316), (1184, 318)]
FIST = (1246, 337)
BALL = (1545, 390)


def struck(degrees):
    """The lunge with the mallet in the near fist, and the gong hung low behind him by the far hand."""
    raised = FIGHT.figure(0)
    mallet = turned(part(raised, MALLET), degrees, HAFT, FIST)
    gong = moved(part(raised, GONG), 1212 - GRIP[0], 340 - GRIP[1])

    return pose(FIGHT, 3, laid(gong, mallet, without(FIGHT.figure(3), SHOVED)))


def fallen(degrees):
    return pose(FIGHT, 4, turned(FIGHT.figure(4), degrees, BALL))


def poses():
    lying = FIGHT.figure(5)

    return {
        **{f'step{place}': pose(MOVE, place) for place in range(4)},
        'low': pose(MOVE, 4), 'reel': pose(MOVE, 5),
        'raised': pose(FIGHT, 0), 'beaten': pose(FIGHT, 1), 'held': pose(FIGHT, 2), 'shoved': pose(FIGHT, 3),
        'strike': struck(24), 'after': struck(62),
        'fall1': fallen(12), 'fall2': fallen(0), 'fall3': fallen(-14), 'fall4': fallen(-26),
        'landed': pose(FIGHT, 5, turned(lying, -6, (1956, 520))), 'lying': pose(FIGHT, 5), 'sitting': fallen(-16),
    }


STAND = Frame('step0')
ROWS = {
    'idle': [STAND, Frame('step0', sunk=1), Frame('step0', sunk=1), STAND],
    'walk': [STAND, Frame('step0', sunk=1), Frame('step1'), Frame('step1', sunk=1), Frame('step3'),
             Frame('step3', sunk=1), Frame('step2'), Frame('step2', sunk=1)],
    'attack': [STAND, Frame('held', -1), Frame('raised', -1), Frame('raised', -3, sunk=1), Frame('raised', -2),
               Frame('strike', 5), Frame('after', 4), Frame('held', 1), STAND],
    'hurt': [Frame('reel', -2), Frame('reel'), Frame('held', -1), Frame('low')],
    'ko': [Frame('reel'), Frame('fall1', lift=8), Frame('fall2', lift=13), Frame('fall3', lift=11), Frame('fall4', lift=4),
           Frame('landed'), Frame('lying', lift=2), Frame('lying'), Frame('lying')],
    'hop': [Frame('step1', lift=6), Frame('low', lift=2)],
    'push': [Frame('held', -1), Frame('low', -2), Frame('low', -3, sunk=1), Frame('shoved', 3), Frame('shoved', 2),
             Frame('shoved'), Frame('beaten'), STAND],
    'beat': [Frame('low'), Frame('held'), Frame('beaten'), Frame('beaten', sunk=1), Frame('held'), Frame('beaten'),
             Frame('beaten', sunk=1), Frame('raised'), Frame('beaten'), Frame('reel'), Frame('beaten'), STAND],
    'getup': [Frame('sitting'), Frame('low', sunk=3), Frame('low')],
    'block': [Frame('low'), Frame('low', sunk=1)],
    'turn': [Frame('held')],
}


if __name__ == '__main__':
    write('gongman', poses(), ROWS, width=160, waist=16, accent=CHECK)
