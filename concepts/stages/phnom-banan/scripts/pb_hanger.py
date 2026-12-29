"""The Roof Hanger's sheet, from the twelve poses of ChatGPT's two strips of him (../chatgpt/hanger-move.png and
hanger-fight.png), every pixel by the user's Pixelize (pb_raider_sheet.py).

    ~/flux3-env/bin/python -B pb_hanger.py [--look <folder>]

writes assets/sprites/enemies/hanger.png; `python3 tools/pack_enemy_sheets.py hanger` then packs what the game loads."""
import numpy as np

from pb_raider_poses import Strip, laid, moved, part, pose, turned, without
from pb_raider_sheet import Frame, write


def warm(values):
    """The painter's grey-green far arm and leg in the brown of the far foot, light for light."""
    red, green, blue = (values[..., i].astype(int) for i in range(3))
    light = (red * 3 + green * 6 + blue) / 10
    knee = (green > red - 53) & (green < red - 44) & (light > 114) & (light < 128)
    grey = (green > red - 24) | ((green > red - 44) & (light < 108)) | knee
    cold = (values[..., 3] > 0) & grey & (green > blue + 3) & (light > 52) & (light < 140)
    values[cold, :3] = np.clip(np.outer(light[cold], (1.3, 0.66, 0.46)), 0, 255)

    return values


MOVE = Strip('hanger-move', 5.4, 551, (170, 525, 912, 1262, 1618, 1985), warm)
FIGHT = Strip('hanger-fight', 5.4, 598, (160, 465, 752, 1108, 1545, 1940), warm)

# the rope he hangs by, which the game draws from the roof; a length of it lies along the throw of the hook
ROPE = [(149, 0), (170, 0), (170, 136), (149, 136)]
# in the lunge: the far hand with its pick, so that one hook strikes before both do; and that pick alone, out of the hand
FAR_HAND = [(1199, 292), (1372, 292), (1372, 350), (1262, 374), (1199, 374)]
FAR_PICK = [(1290, 292), (1372, 292), (1372, 348), (1312, 346), (1290, 344)]
# the same pick as he crouches, and the end of its haft under the fist
CROUCH_PICK = [(1735, 355), (1812, 355), (1812, 425), (1768, 425), (1757, 408), (1735, 406)]
CROUCH_HAFT = [(1723, 438), (1742, 443), (1742, 460), (1723, 460)]
# the body from the sash up with both picks raised, and the crouch from the sash down
RAISED = [(340, 120), (600, 120), (600, 330), (482, 372), (478, 383), (398, 383), (340, 330)]
PLANTED = [(1571, 409), (1665, 416), (1722, 443), (1722, 480), (1745, 560), (1505, 560), (1505, 492), (1571, 466)]
SASH, HIPS = (440, 380), (1614, 418)
KNEES = [(380, 374), (600, 374), (600, 580), (380, 580)]
# the middle of the falling body, about which he goes over
BALL = (1555, 385)


def raised():
    """Both picks over his head, his feet planted: the leap's body on the crouch's legs."""
    body = part(FIGHT.figure(1), RAISED)
    legs = part(MOVE.figure(4), PLANTED)

    return laid(legs, moved(body, HIPS[0] - SASH[0], HIPS[1] - SASH[1]))


def pulled_up():
    """The leap with his knees drawn up toward his hands."""
    leap = FIGHT.figure(1)

    return laid(moved(part(leap, KNEES), 0, -16), without(leap, KNEES))


def thrown(figure, pick, hand, reach):
    """The far hand's pick gone out on the painted rope, its point `reach` pixels of the painting past the hand."""
    lunge = FIGHT.figure(3)
    hook = turned(part(lunge, FAR_PICK), 32, (1292, 340), (hand[0] + reach - 78, hand[1]))
    lay = turned(part(FIGHT.figure(0), ROPE), 90, (159, 136), hand)
    long = 132
    ropes = [moved(lay, at, 0) for at in range(0, reach - 78, long)]
    cut = (hand[0] + reach - 74, 0), (2172, 0), (2172, 724), (hand[0] + reach - 74, 724)

    return laid(without(laid(*ropes), cut), hook, pick(figure))


def over(degrees):
    return turned(FIGHT.figure(4), degrees, BALL, (BALL[0], FIGHT.ground - 227))


def poses():
    lunge, crouch, leap = FIGHT.figure(3), MOVE.figure(4), FIGHT.figure(1)
    one_hand = lambda figure: without(figure, FAR_PICK)
    empty = lambda figure: without(without(figure, CROUCH_PICK), CROUCH_HAFT)

    return {
        **{f'run{place}': pose(MOVE, place) for place in range(4)},
        'ready': pose(MOVE, 4), 'reel': pose(MOVE, 5),
        'hang': pose(FIGHT, 0, without(FIGHT.figure(0), ROPE)),
        'leap': pose(FIGHT, 1), 'leap-back': pose(FIGHT, 1, turned(leap, -5, (460, 200))),
        'pulled': pose(FIGHT, 1, pulled_up()), 'raised': pose(MOVE, 4, raised()),
        'back': pose(FIGHT, 2), 'both': pose(FIGHT, 3), 'one': pose(FIGHT, 3, without(lunge, FAR_HAND)),
        'throw': pose(FIGHT, 3, thrown(lunge, one_hand, (1286, 346), 230)),
        'catch': pose(FIGHT, 3, thrown(lunge, one_hand, (1286, 346), 405)),
        'haul': pose(MOVE, 4, thrown(crouch, empty, (1742, 420), 390)),
        'drag': pose(MOVE, 4, thrown(crouch, empty, (1742, 420), 210)),
        **{f'over{at}': pose(FIGHT, 4, over(-at)) for at in range(0, 271, 45)},
        'falling': pose(FIGHT, 4, over(12)), 'sitting': pose(FIGHT, 4, over(-20)),
        'lying': pose(FIGHT, 5), 'landed': pose(FIGHT, 5, turned(FIGHT.figure(5), -7, (1940, 560))),
        'bounced': pose(FIGHT, 5, turned(FIGHT.figure(5), 5, (1940, 560))),
    }


READY = Frame('ready')
ROWS = {
    'idle': [READY, Frame('ready', sunk=1), Frame('ready', sunk=1), READY],
    'walk': [Frame('run3'), Frame('run3', sunk=1), Frame('run1', lift=4), Frame('run2'), Frame('run2', sunk=1), Frame('run0')],
    'attack': [READY, Frame('back', -3, sunk=1), Frame('back', -4, sunk=2), Frame('back', -2), Frame('one', -5),
               Frame('one', 4), Frame('one', 1), Frame('ready', 1, sunk=1)],
    'hurt': [Frame('reel', -2), Frame('reel'), Frame('reel', sunk=1), Frame('ready', -2)],
    'ko': [Frame('reel'), Frame('falling', lift=6), Frame('over0', lift=12), Frame('over45', lift=11), Frame('over45', lift=4),
           Frame('landed'), Frame('bounced', lift=5), Frame('lying'), Frame('lying')],
    'cross': [Frame('one', sunk=1), Frame('raised', 1), Frame('raised', -1), Frame('both', -6), Frame('both', 4),
              Frame('both', 1), Frame('ready', 1, sunk=1)],
    'pull': [READY, Frame('back', -3, sunk=1), Frame('raised'), Frame('back', -2), Frame('throw'), Frame('catch'),
             Frame('haul'), Frame('drag', -2, sunk=2), Frame('ready', sunk=1)],
    'land': [Frame('ready', sunk=4), Frame('both', 3), Frame('both', sunk=2), Frame('ready', sunk=3), READY],
    'hop': [Frame('run1', lift=4), Frame('leap', lift=1)],
    'drop': [Frame('leap', lift=1), Frame('leap-back', lift=2)],
    'hang': [Frame('hang', lift=1), Frame('hang', 1, lift=1)],
    'climb': [Frame('leap', lift=1), Frame('pulled', lift=6), Frame('leap-back', lift=1), Frame('pulled', lift=6)],
    'flip': [Frame('ready', sunk=3), Frame('leap', lift=1), *(Frame(f'over{at}', lift=20) for at in range(0, 271, 45)),
             Frame('ready', sunk=3)],
    'getup': [Frame('lying'), Frame('sitting'), Frame('ready', sunk=4), READY],
    'turn': [Frame('over90', lift=20)],
}


if __name__ == '__main__':
    write('hanger', poses(), ROWS, width=192, waist=12)
