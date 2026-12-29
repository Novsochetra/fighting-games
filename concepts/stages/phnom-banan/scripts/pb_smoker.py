"""The Smoke Carrier's sheet, from the twelve poses of ChatGPT's two strips of him (../chatgpt/smoker-move.png and
smoker-fight.png), every pixel by the user's Pixelize (pb_raider_sheet.py).

    ~/flux3-env/bin/python -B pb_smoker.py [--look <folder>]

writes assets/sprites/enemies/smoker.png; `python3 tools/pack_enemy_sheets.py smoker` then packs what the game loads."""
from PIL import Image

from pb_raider_poses import Pose, Strip, laid, moved, part, pose, turned, without
from pb_raider_sheet import Frame, write

# the herbs in the pot and the band round it are a few pixels of a green that would come out as the grey of his scarf: all
# their greens go into this one
HERB = (62, 104, 34)


def ready(values):
    red, green, blue = (values[..., i].astype(int) for i in range(3))
    values[(values[..., 3] > 0) & (green > red + 6) & (green > blue + 24) & (green > 60), :3] = HERB

    return values


# the fight strip is painted a tenth smaller
MOVE = Strip('smoker-move', 6.1, 546, (182, 550, 914, 1272, 1632, 1984), ready)
FIGHT = Strip('smoker-fight', 5.5, 562, (228, 543, 875, 1169, 1560, 1760), ready)

# the fist that holds the pot's cords in each pose of the move strip, and the pot with its cords from there
FISTS = {0: (313, 285), 1: (677, 285), 2: (1038, 285), 3: (1400, 285), 4: (1755, 285)}
HANGING = [(-24, 12), (26, 12), (45, 45), (45, 150), (-58, 150), (-58, 48)]
# the pot swung back, and the fist it goes round
SWUNG = [(70, 384), (100, 389), (110, 400), (110, 500), (15, 500), (15, 400), (55, 394)]
FIST = (90, 374)
ROUND = 150
# the fan in both hands, and where they hold it
LOW_FAN = [(1255, 441), (1288, 431), (1300, 422), (1372, 422), (1372, 526), (1254, 526), (1254, 458)]
HANDS = (1264, 440)
# the fan held clear of him, for when he has let go of it
LOOSE_FAN = [(728, 150), (838, 150), (838, 210), (818, 232), (806, 254), (728, 254)]
FAN = (780, 204)
FALL = (1560, 410)


def swaying(place, degrees):
    """The pot swung on its cords, ahead for a positive turn."""
    figure = MOVE.figure(place)
    x, y = FISTS[place]
    corners = [(x + across, y + down) for across, down in HANGING]

    return pose(MOVE, place, laid(without(figure, corners), turned(part(figure, corners), -degrees, (x, y))))


def whirled(degrees):
    """The pot gone round his fist on its cords, back and over."""
    figure = FIGHT.figure(0)
    pot, body = part(figure, SWUNG), without(figure, SWUNG)
    # clear of the painting's edge, so that the pot has room to go round
    pot, body = turned(pot, degrees, FIST, (FIST[0] + ROUND, FIST[1])), moved(body, ROUND, 0)

    return Pose(laid(pot, body), FIGHT, FIGHT.hips[0] + ROUND)


def fanning(degrees):
    figure = FIGHT.figure(3)

    return pose(FIGHT, 3, laid(turned(part(figure, LOW_FAN), degrees, HANDS), without(figure, LOW_FAN)))


def fan_at(spot, degrees, flat=1.0):
    fan = turned(part(FIGHT.figure(2), LOOSE_FAN), degrees, FAN)
    box = fan.getbbox()
    fan = fan.crop(box)
    fan = fan.resize((fan.width, round(fan.height * flat)), Image.LANCZOS)
    out = Image.new('RGBA', (2172, 724))
    out.paste(fan, (spot[0] - fan.width // 2, spot[1] - fan.height // 2))

    return out


def thrown(degrees, spot, spin):
    return pose(FIGHT, 4, laid(fan_at(spot, spin), turned(FIGHT.figure(4), degrees, FALL)))


def down(degrees=0, fan=((2055, 541), 90, 0.42)):
    """On his back, the fan come to rest on its side past his feet."""
    body = turned(moved(FIGHT.figure(5), -200, 0), degrees, (1760, 540))

    return pose(FIGHT, 5, laid(fan_at(*fan), body))


def poses():
    sitting = laid(fan_at((1855, 541), 90, 0.42), moved(turned(FIGHT.figure(4), -14, FALL), 0, 55))

    return {
        **{f'step{place}{way}': swaying(place, degrees) for place in range(4) for way, degrees in (('-', -7), ('+', 7))},
        'stand': pose(MOVE, 4), 'stand+': swaying(4, 5), 'stand-': swaying(4, -5), 'reel': pose(MOVE, 5),
        **{f'whirl{degrees}': whirled(degrees) for degrees in (0, 60, 100, 125, 180, 325)},
        'let-go': pose(FIGHT, 1), 'high': pose(FIGHT, 2),
        'low': pose(FIGHT, 3), 'level': fanning(-62), 'through': fanning(22),
        'fall1': thrown(14, (1665, 195), 20), 'fall2': thrown(0, (1715, 215), 110),
        'fall3': thrown(-16, (1755, 275), 200), 'fall4': thrown(-32, (1790, 365), 290),
        'landed': down(-5, ((2045, 480), 60, 0.8)), 'lying': down(), 'sitting': pose(FIGHT, 4, sitting),
    }


STAND = Frame('stand')
ROWS = {
    'idle': [STAND, Frame('stand+', sunk=1), Frame('stand', sunk=1), Frame('stand-')],
    'walk': [Frame('step0-'), Frame('step0+', sunk=1), Frame('step3+'), Frame('step3-', sunk=1), Frame('step1-'),
             Frame('step1+', sunk=1), Frame('step2+'), Frame('step2-')],
    'lob': [STAND, *(Frame(f'whirl{degrees}', ahead) for degrees, ahead in ((0, 0), (60, -1), (125, -1), (180, 0), (325, 0), (100, 0))),
            Frame('let-go', 4), Frame('let-go', 4, sunk=1), STAND],
    'fan': [STAND, Frame('high'), Frame('high', -2), Frame('level'), Frame('low', 1), Frame('through', 1, sunk=1),
            Frame('level'), Frame('high', -2), Frame('low', 1), Frame('through', 1, sunk=1), STAND],
    'shove': [Frame('high', -2), Frame('high', -4, sunk=2), Frame('level', 2), Frame('level', 8), Frame('level', 6),
              Frame('low', 2), STAND],
    'hurt': [Frame('reel'), Frame('reel', -2), Frame('reel', -1), Frame('stand', -1)],
    'ko': [Frame('reel'), Frame('fall1', lift=8), Frame('fall2', lift=12), Frame('fall3', lift=11), Frame('fall4', lift=4),
           Frame('landed'), Frame('lying', lift=2), Frame('lying'), Frame('lying')],
    'getup': [Frame('sitting'), Frame('low', sunk=2), Frame('stand', sunk=3)],
    'hop': [Frame('step2+'), Frame('step1-')],
}


if __name__ == '__main__':
    write('smoker', poses(), ROWS, width=160, waist=9, accent=HERB)
