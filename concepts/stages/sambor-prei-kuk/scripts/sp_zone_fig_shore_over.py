"""What becomes of the round timber under the Fig Ruin's pier once it is knocked out
(`topples/sp-pier-shore-over.png`): its foot shoots off the shelf into the seep with one splash, and it comes to rest
there, foot in the water, laid back over the shelf's edge, and stays. The footing stone keeps its place in every
frame. FRAMES frames of FRAME, the stone's foot at FOOT, as `sp_zone_fig_shore.py` draws it standing.

    python3 sp_zone_fig_shore_over.py [--look]
"""
import numpy as np
from PIL import Image

import sp_art as art
from sp_dress_kit import dice
from sp_zone_fig_draw import blank, dot, looked, only_looking
from sp_zone_fig_shore import Timber, barked, block, edged, sawn

FRAME, FOOT = (112, 132), (48, 92)
# the seep's top line, and how much of what is under it still shows, in rows under the shelf
WATER, DEEP = 28, 9
WET = np.array((52, 98, 104), float)
FOAM = [(226, 240, 222), (168, 210, 198), (112, 164, 160)]
# the timber's foot from the stone's, and its angle: sliding, over the edge, in, and at rest
PATH = [(15, 1, -26), (24, 12, -33), (33, 24, -40), (39, 33, -45), (40, 34, -46), (40, 33, -45), (40, 32, -45), (40, 33, -45), (40, 33, -45)]
FRAMES = len(PATH)
# the splash, a frame each from the one its foot goes in on: jets (across, how high), and how wide its ring is
SPLASH = {3: ([(-6, 9), (0, 14), (5, 11), (10, 6)], 9), 4: ([(-12, 12), (-5, 22), (1, 27), (7, 19), (14, 10)], 15), 5: ([(-16, 9), (-7, 14), (4, 17), (15, 8)], 20), 6: ([(-19, 3), (17, 4)], 25), 7: ([], 29)}


def timbered(values, across, down, angle):
    lying = blank(*FRAME)
    timber = Timber(lying, (FOOT[0] + across, FOOT[1] + down), angle)
    timber.raking = False
    barked(timber, dice('pier-shore-bark'))
    sawn(timber)
    edged(lying)

    surface = FOOT[1] + WATER
    lying[surface + DEEP:] = 0
    wet = lying[surface:, :, 3] > 0
    lying[surface:][wet, :3] = lying[surface:][wet, :3] * 0.4 + WET * 0.6
    solid = lying[..., 3] > 0
    values[solid] = lying[solid]


def splashed(values, frame, across):
    jets, ring = SPLASH.get(frame, ([], 0))
    rng, surface, x = dice(f'pier-shore-splash-{frame}'), FOOT[1] + WATER, FOOT[0] + across - 3
    for away in range(-ring, ring + 1):
        near = abs(away) / max(1, ring)
        if near > 0.45 and rng.random() < 0.8:
            dot(values, x + away, surface + (near < 0.8), FOAM[0 if near < 0.9 else 1])

    for lean, high in jets:
        for up in range(high):
            share = up / high
            wide = 4 if share < 0.3 else 3 if share < 0.55 else 2 if share < 0.8 else 1
            for side in range(wide):
                if rng.random() < 1 - share * 0.3:
                    dot(values, x + lean * (0.55 + 0.6 * share) + side, surface - up, FOAM[0 if side == 0 and share > 0.2 else 2 if side == wide - 1 and wide > 1 else 1])

        dot(values, x + lean * 1.3 + 1, surface - high - 2, FOAM[0])


def at_rest(values, across):
    """a pale line where the water goes round it"""
    surface = FOOT[1] + WATER
    for column in range(FOOT[0] + across - 16, FOOT[0] + across + 10):
        if column % 7 < 4:
            dot(values, column, surface, FOAM[1])


def frame(index):
    values = blank(*FRAME)
    across, down, angle = PATH[index]
    block(values, *FOOT, dice('pier-shore'))
    timbered(values, across, down, angle)
    splashed(values, index, across)
    if index >= FRAMES - 2:
        at_rest(values, across)

    return values


def main():
    made = {'sp-pier-shore-over': Image.fromarray(np.concatenate([frame(i) for i in range(FRAMES)], axis=1), 'RGBA')}
    looked(made, 2)
    if not only_looking():
        art.save(made['sp-pier-shore-over'], 'backdrops/sambor-prei-kuk/topples/sp-pier-shore-over.png')


if __name__ == '__main__':
    main()
