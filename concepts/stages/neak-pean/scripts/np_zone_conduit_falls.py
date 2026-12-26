"""The Conduit's two falls: the thin one out of the worn hole under the capital of the root hall's left pillar
(np_zone_conduit_roothall.py) and the curtain on the zone's wind, from the worn lip in the vault over the step
(its beats: neak-pean-air-conduit-falls.js). The bodies are rework/w-falls-b, which the game runs down by itself;
what gathers and spills at the lip before and after is rework/d-falls, row 2.
"""
import numpy as np
from PIL import Image

from np_water_falls import CONDUIT, CURTAIN, fall, foot, inked, stream
from np_water_join import placed
from np_zone_conduit_lip import LIP_AT, STEP_WIDE, STONE_ROWS, spill

# the curtain's picture, and where its left top corner is on the road
SHEET, SHEET_AT = (64, 118), (772, 48)
LEFT, TOP = LIP_AT[0] - SHEET_AT[0], LIP_AT[1] - SHEET_AT[1]
# the row it strikes the step on, and its threads there: a broad one and a lone one beside it
FLOOR = 109
BODY_AT, BODY_WIDE = (16, 22), 22
THREADS = [('middle-a', 0, 0), ('single-b', 17, 20)]
STRUCK = [(24, 'burst'), (34, 'crown')]
# how much of the painted spill is seen once the body falls from under it, and how much lower each column of its
# full part ends
BRIM, HANGS = 5, (4, 5, 8, 11, 9, 6, 4, 7, 12, 10, 7, 5, 9, 6, 4, 8, 11, 6, 4)


def under_lip(water, down=0):
    """`water` laid so that it leaves the lip's notch."""
    return placed(water, SHEET, (LEFT, TOP + down))


def ragged(picture, row):
    """The fall ends at `row` as the painted spill does, thread by thread."""
    ends = (np.asarray(spill(4))[STONE_ROWS:, :, 3] > 0).sum(0)
    pixels = np.asarray(picture).copy()
    for along, tall in enumerate(ends):
        pixels[max(0, row + tall - 30):, LEFT + along] = 0

    return Image.fromarray(pixels)


def falling(run):
    """The full fall from under the lip to the step."""
    left, top = BODY_AT

    return placed(stream((BODY_WIDE, FLOOR - top), THREADS, run), SHEET, (left, top))


def struck(look, places=STRUCK):
    return foot(look, SHEET, FLOOR + 1, places)


def seep(number):
    """What gathers in the notch while nothing pours, till it is heavy enough to drip."""
    return under_lip(spill(0).crop((0, 0, STEP_WIDE, (9, 13, 18)[number])))


def swell(number):
    return under_lip(spill(min(number, 1)).crop((0, 0, STEP_WIDE, (14, 20, 40)[number])))


def brim():
    pixels = np.asarray(spill(4)).copy()
    ends = BRIM + np.pad(HANGS, (0, STEP_WIDE - len(HANGS)))
    pixels[np.arange(len(pixels))[:, None] >= ends] = 0

    return under_lip(Image.fromarray(pixels))


def dribble(number):
    """The painted steps, then its threads run on down to the stone."""
    if number < 3:
        return under_lip(spill((2, 3, 4)[number]))

    out = ragged(falling(number * 9), 62 + 22 * (number - 2))
    out.alpha_composite(brim())
    if number > 3:
        out.alpha_composite(struck(0, STRUCK[1:]))

    return out


def pour(look):
    """What stays while the body runs: its brim, and what it throws up from the step."""
    out = brim()
    out.alpha_composite(struck(look))

    return out


# how far the torn head of each column hangs behind the first one's as the lip lets go
HEAD = (9, 4, 0, 3, 1, 6, 5, 11, 14, 12, 16, 15, 19, 17, 20, 40, 40, 6, 3, 8, 12, 14)


def ebb(number):
    """The last threads fall away from the lip, each with a torn head."""
    top = (40, 58, 78, 96)[number]
    pixels = np.asarray(falling(number * 9 + 40)).copy()
    for along, behind in enumerate(HEAD):
        pixels[:top + behind, BODY_AT[0] + along] = 0

    out = Image.fromarray(pixels)
    out.alpha_composite(struck(number, STRUCK[number // 2:]))

    return out


def curtain():
    steps = {
        'conduit-burst': pour(3),
        **{f'conduit-seep-{number}': seep(number) for number in range(3)},
        **{f'conduit-swell-{number}': swell(number) for number in range(3)},
        **{f'conduit-dribble-{number}': dribble(number) for number in range(5)},
        **{f'conduit-pour-{look}': pour(look) for look in range(4)},
        **{f'conduit-ebb-{number}': ebb(number) for number in range(4)},
    }

    return {'conduit-curtain': stream((BODY_WIDE, 64), THREADS), **steps}


def build():
    rootfall = fall('conduit-rootfall', CONDUIT, 14, [('thin-b', 1, 0)],
                    [('small', 0, 1), ('drop', 9, 0)], [(6, 'crown')])

    return {**{name: inked(picture, CURTAIN) for name, picture in curtain().items()}, **rootfall}
