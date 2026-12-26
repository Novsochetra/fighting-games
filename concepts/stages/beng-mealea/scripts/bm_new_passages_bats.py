"""The bats of the Passages, out of ChatGPT's sheet `bats-p`: one on the wing near by and one further off
(`fx/pass-bat*`), and the nine that sleep under a floor of the hall until somebody comes (`dress/pass-bats*`)."""
import numpy as np

from bm_new_roofs_things import clean, reduced
from bm_new_sheet import keyed, pieces, saved

ART = 'apps/web/games/steel-and-dust-2/assets/backdrops/beng-mealea'
BEATS, CELL, FIRST, BODY = 6, 62, 37, 114
NEAR, FAR = (24, 16), (15, 10)
FUR, DUSK = (1.2, 0.95, 0.76), np.array([0.92, 0.88, 0.86])
# asleep, one stretching, awake: the sheet's last three pieces
ASLEEP = slice(12, 15)
AIR = (132, 76)
# where each of the nine is once they are out, from the middle of the flock: [across, down], and how far its wings
# are ahead of the first one's
OUT = [(-56, 40, 0), (-40, 22, 2), (-30, 50, 4), (-12, 34, 1), (0, 14, 3), (10, 54, 5), (24, 30, 2), (38, 46, 0),
       (50, 20, 4)]
# how much of that way they have gone in the two pictures between hanging and flying
LETTING_GO = (0.3, 0.65)


def toned(part):
    part = clean(part, FUR)
    # a speck of the key on a wing's tip
    part[(part[..., 0] > 150) & (part[..., 0] > 2.5 * part[..., 2]), 3] = 0
    part[..., :3] = (part[..., :3] * DUSK).astype(int)

    return part


def on_the_wing():
    sheet = toned(keyed('bats-p'))
    width, rows = NEAR
    for beat in range(BEATS):
        left, top = FIRST + beat * CELL - width // 2, BODY - rows // 2

        yield sheet[top : top + rows, left : left + width]


def lay(air, part, x, y):
    rows, columns = part.shape[:2]
    spot = air[y : y + rows, x : x + columns]
    shown = part[: spot.shape[0], : spot.shape[1], 3] > 0
    spot[shown] = part[: spot.shape[0], : spot.shape[1]][shown]


def flock(bats, beat, share):
    air = np.zeros((AIR[1], AIR[0], 4), int)
    for across, down, ahead in OUT:
        bob = (beat + ahead) % BEATS // 3
        x, y = AIR[0] // 2 + round(across * share) - NEAR[0] // 2, round((down - 10) * share) + bob
        lay(air, bats[(beat + ahead) % BEATS], max(0, x), max(0, y))

    return air


def hanging():
    for _, _, part in pieces('bats-p')[ASLEEP]:
        air = np.zeros((AIR[1], AIR[0], 4), int)
        lay(air, toned(part), (AIR[0] - part.shape[1]) // 2, 0)

        yield air


def main():
    bats = list(on_the_wing())
    for beat, bat in enumerate(bats):
        saved(bat, f'{ART}/fx/pass-bat-{beat}.png')
        saved(reduced(bat, *FAR), f'{ART}/fx/pass-bat-far-{beat}.png')

    letting_go = [flock(bats, beat, share) for beat, share in enumerate(LETTING_GO)]
    for index, air in enumerate([*hanging(), *letting_go]):
        saved(air, f'{ART}/dress/pass-bats-{index}.png')

    for beat in range(BEATS):
        saved(flock(bats, beat, 1), f'{ART}/dress/pass-bats-fly-{beat}.png')


if __name__ == '__main__':
    main()
