"""Each Bokor zone's layers from its paintings, laid as the build spec's "Changes" ask: far strips
scaled to a height with their foot on row 170 and ragged ends, middle and near pieces spread out
and standing on their own feet, fronts as dark silhouettes with a pale rim on the upper left.
"""
from pathlib import Path

import numpy as np
from PIL import Image

from bk_backdrops import (
    AIR, FOG, MID_BASE, NEAR_BASE, column_cut, far, finished, laid, own_haze, pieces_of, rimmed_front, tall,
)
from bk_cut import fold, keyed, leaned, no_pink, resized, trimmed
from bk_moon import moon_rimmed
from pv_cut import pure, standing_pieces, strip, unmixed

ART = Path(__file__).resolve().parents[1] / 'art'
# the hotel's front made longer by the designer (art/hotel-long.png): key 0.28, foot on row 176
HOTEL_SCALE = 0.28
HOTEL_BASE = 176


def paler(image, haze, desaturate, toward=(184, 200, 196)):
    values = np.asarray(image).astype(float)
    grey = values[..., :3].mean(axis=2, keepdims=True)
    values[..., :3] += (grey - values[..., :3]) * desaturate
    values[..., :3] += (np.array(toward) - values[..., :3]) * haze

    return Image.fromarray(values.astype(np.uint8), 'RGBA')


def no_fringe(image, toward=FOG):
    # what is left of the key shows as a red-pink edge on far trees and walls
    values = np.asarray(image).astype(float)
    fringe = (values[..., 0] > values[..., 1] + 40) & (values[..., 3] > 0)
    values[fringe, :3] = toward

    return Image.fromarray(values.astype(np.uint8), 'RGBA')


# the road's far hill and its mid pieces are the designer's own recut (art/r2, bk_r2_road_layers.py):
# each piece to its own outline, both ends of the hill sloping to nothing, soft alpha feet
DESIGNER_ART = ART / 'r2'


def road():
    near = pieces_of('bk-road-near')
    wall, fern, cart = tall(near[0], 40), tall(near[3], 90), tall(near[4], 34)
    small_fern = tall(fern.transpose(Image.Transpose.FLIP_LEFT_RIGHT), 79)

    return {
        'road-far': Image.open(DESIGNER_ART / 'road-far.png').convert('RGBA'),
        'road-mid': Image.open(DESIGNER_ART / 'road-mid.png').convert('RGBA'),
        'road-near': laid(900, [(fern, 40), (cart, 260), (wall, 470), (small_fern, 700)], NEAR_BASE, 'road', 0.12),
    }


def heath_front():
    found = pieces_of('bk-heath-front')
    first = np.asarray(found[0]).copy()
    pale = first[..., :3].astype(int).mean(axis=2) > 170
    first[pale] = 0
    grass_boulder = trimmed(Image.fromarray(first, 'RGBA'))
    boulder = trimmed(found[3].crop((found[3].width // 2, 0, found[3].width, found[3].height)))
    pieces = [tall(grass_boulder, 50), tall(found[1], 36), tall(found[2], 44), tall(boulder, 30)]

    return rimmed_front(list(zip(pieces, (20, 300, 560, 860))), 1000)


def heath():
    mid = column_cut('bk-heath-mid', [(0, 380), (380, 604), (604, 966), (966, 1236), (1236, 1568)], ground=30)
    mid = [tall(piece, height) for piece, height in zip(mid, (70, 140, 64, 60, 56))]
    near = pieces_of('bk-heath-near')
    near = [tall(piece, height) for piece, height in zip(near, (30, 18, 34, 46, 24, 80))]
    far_strip = far('bk-heath-far', 'heath', 0.45, 78)

    return {
        'heath-far': fold(no_fringe(far_strip), 48),
        'heath-mid': laid(760, list(zip(mid, (20, 600, 180, 340, 470))), MID_BASE, 'heath', 0.3, 0.2),
        'heath-near': laid(900, list(zip(near, (30, 190, 330, 480, 620, 780))), NEAR_BASE, 'heath', 0.12),
        'heath-front': heath_front(),
    }


def lower_darker(image, share=0.1):
    # so a building's foot sinks into the fog
    values = np.asarray(image).astype(float)
    rows = np.nonzero(values[..., 3].max(axis=1) > 0)[0]
    top, bottom = rows.min(), rows.max()
    cut = bottom - (bottom - top) // 3
    values[cut:, :, :3] *= 1 - share

    return Image.fromarray(values.astype(np.uint8), 'RGBA')


def hotel():
    painted = Image.open(ART / 'hotel-long.png').convert('RGB')
    front = trimmed(no_pink(resized(unmixed(pure(painted)), HOTEL_SCALE)))
    layer = strip(front.width, [(front, 0, HOTEL_BASE)])
    # the leaning shutter read as a stair in the collapsed section's pit, so it is left out
    pieces = column_cut('bk-hotel-front', [(0, 330), (340, 620), (790, 1150)])
    pieces = [tall(piece, height) for piece, height in zip(pieces, (60, 56, 34))]

    return {
        'hotel-long': fold(lower_darker(own_haze(layer, 0.2, (168, 184, 188), ground=0.0)), 48),
        # the urn stands on the forecourt, left of the grand stair's first step, as the camera climbs it
        'hotel-front': rimmed_front(list(zip(pieces, (10, 270, 700))), 1000),
    }


def roof_skyline():
    # as the review asks: the balustrade alone, low across the open left so the moon, the sea and
    # the fog show over it, the tall parts in the right third behind the beacon house
    keyed_sheet = keyed('bk-roof-skyline')
    rail = trimmed(keyed_sheet.crop((0, 490, 1568, 600)))
    rail = tall(rail, 26)
    rails = [(rail, x, 176) for x in range(0, 560, rail.width)]
    parts = [trimmed(keyed_sheet.crop(box)) for box in ((120, 100, 310, 490), (330, 100, 550, 490), (580, 100, 870, 490))]
    chimney, tank, turret = (moon_rimmed(tall(part, height)) for part, height in zip(parts, (46, 40, 62)))
    pieces = [(chimney, 252, 152), (tank, 286, 152), (turret, 318, 152)]
    layer = strip(560, pieces + rails)

    return fold(own_haze(no_pink(layer), 0.35, (124, 152, 168), ground=0.0), 48)


def roof_front():
    found = pieces_of('bk-roof-front', join=3)
    stack = tall(pieces_of('bk-roof-props')[0], 40)
    low = [tall(piece, 26) for piece in found[1:]]
    at, x = [(stack, 0)], 120
    for piece in low:
        # nothing in front of the skylight well (x 236-308 on the roof's one screen), so the pit
        # the fight drops into can be seen
        if not (x < 308 and x + piece.width > 236):
            at.append((piece, x))

        x += piece.width + 50

    return rimmed_front(at, max(504, x))


def roof():
    return {'roof-skyline': roof_skyline(), 'roof-front': roof_front()}


def road_front():
    # kept where the first export laid it (the review's ruling); the second piece, a boulder in a
    # timber frame, could read as a ladder and the third stays a soft smear beside the crisp
    # tiles, so both are left out
    found = [tall(finished(piece), 40) for piece in standing_pieces('bk-road-front', ground_rows=60, join=0)]
    # the first piece stood over the blurred edge the road opened on; Koh Ker's door stands there now
    first, kept = found[0], found[3]
    at = [(kept, 20 + first.width + 220)]
    x = at[0][1] + kept.width + 220

    return rimmed_front(at, x + 20)


def layers():
    return {**road(), 'road-front': road_front(), **heath(), **hotel(), **roof()}
