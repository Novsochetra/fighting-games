"""The Thorn Bearer's painted bodies without hurdle and hood: braced, drawn back, shoving, rocked, and his
arms thrown up as the hurdle leaves them. Each in two, so the chest breathes over still legs."""
import numpy as np

from bm_raider_inks import CLEAR
from bm_raider_layers import moved, stacked
from bm_raider_thornman_arms import PAINTED, stitched
from bm_raider_thornman_cloth import bare_of_krama, count_beside, trousered, uncaned, washed
from bm_raider_thornman_feet import shod
from bm_raider_thornman_kilt import kilt, wearing
from bm_raider_thornman_parts import STAGE, club, head, pose, without_club
from bm_raider_thornman_steps import leg

# what goes (hurdle and hood), the row his belt is on, how far his feet stand from the painted place, where his
# ankles are, near and far, how far his feet stand off his chest, how far his belt stands from the walking one's, where
# his head goes, and his kilt: the column it hangs round, the row it hangs from and how its hem falls;
# `open` is the air between his thighs, up to it
BODIES = dict(
    stance=dict(gone=[(20, -4, 60, 80), (8, 53, 20, 62), (13, 47, 20, 56)], belt=30, along=-4, ankles=(-22, 11), club=(1, -1), head=(1, -1), kilt=(0, 28, 'apart'), open=(-4, 6, 6, 17)),
    drawn=dict(gone=[(19, -4, 60, 80), (16, -4, 20, 34), (9, 49, 20, 62), (15, 43, 20, 56)], belt=27, along=-8, ankles=(-21, 7), feet=-1, club=(4, -4), head=(2, -4), kilt=(-1, 25, 'apart'), open=(0, 6, 1, 8)),
    shove=dict(gone=[(33, -4, 80, 80), (16, 46, 30, 62), (21, 44, 30, 50)], belt=26, along=-4, ankles=(-25, 12), club=(4, -5), head=(11, -6), kilt=(0, 24, 'shoving'), open=(0, 6, 1, 8)),
)

# the rows his feet, his shins and his shoulders end at
FOOT, SHIN, SHOULDER = 6, 12, 44
# the tones of a far leg with nothing before it
FRONT = ('breech_light', 'breech', 'breech')


def body(name):
    """`(legs, chest)` of a pose, feet where they stay, the painted club gone, his krama not checked yet."""
    table = BODIES[name]
    layer = uncaned(STAGE.without(pose(name), *(STAGE.box(*place) for place in table['gone'])))
    x, y = table['club']
    layer = moved(without_club(moved(layer, -x, -y)), x + table['along'], y)
    belt = table['belt']

    legs = trousered(bare_of_krama(washed(STAGE.cut(layer, STAGE.box(-60, 0, 60, belt - 4)))))
    legs = shod(STAGE.without(legs, STAGE.box(*table['open'])), *table['ankles'])

    chest = STAGE.cut(layer, STAGE.box(-60, belt - 1, 60, 80))

    return moved(legs, table.get('feet', 0), 0), stitched(chest, *PAINTED[name])


def sitting(legs, belt, back, down, front):
    """The hips `back` over his still hind foot and `down`: that knee takes up what is over. His front leg is drawn
    anew, its knee, its ankle and its foot told by `front`: bent on his side of the hurdle, light on its thigh."""
    x, y = STAGE.spots()
    bent = np.where(y < SHIN, legs, moved(np.where(y < SHIN, CLEAR, legs), 0, -down))
    cloth = np.isin(bent, [STAGE.inks.at[name] for name in ('breech', 'breech_light', 'line')])
    hind = STAGE.without(bent, (x > 1) & (y < SHIN), cloth & (x > 1) & (y < 23))
    frayed = (hind != CLEAR) & (count_beside(hind != CLEAR) < 4) & (x > 1) & (y < 17)
    hind = STAGE.without(hind, frayed)

    return stacked(leg((3 - back, 20 - down), *front, False, FRONT), STAGE.leaning(hind, FOOT, belt - down, -back))


def driving(legs):
    """The painted legs of the shove with the hind one straight, its heel off the floor."""
    x, y = STAGE.spots()

    return stacked(leg((-3, 20), (-14, 12), (-25, 5), 'push', True), (STAGE.without(legs, x < -2), False))


def dressed(name, down, nod, swing, face, shy=0, back=0, bow=0, front=None, tail='rest', late=(0, 0, 0), pushes=False):
    """A body put together: chest and hood lower by whole pixels, the club a beat behind, his head drawn back
    `shy` pixels from the hurdle. He sits `back` over his hind foot, his `front` one told by its knee, its ankle and
    how it stands, and his chest leans `bow` further. `late` is how far his krama's ends and his club are still over
    where they belong, and his kilt's hem ahead of it. Comes in two, his head apart: an arm may lie behind it."""
    table = BODIES[name]
    legs, chest = body(name)
    x, y = table['club']
    place = (table['along'] + table['head'][0] - shy - back - bow, table['head'][1] - nod)
    chest = STAGE.leaning(moved(chest, -back, -down), table['belt'] - down, SHOULDER, -bow)

    legs = sitting(legs, table['belt'], back, down, front) if front else driving(legs) if pushes else legs
    along, belt, hem = table['kilt']
    cloth = kilt('sitting' if down > 1 and front else hem, along - back, belt - down, late[2])
    body_ = stacked(wearing(legs, chest, cloth), club(swing, x + table['along'] - back, y - down + late[1]))

    return body_, head(*place, face, tail, late[0])
