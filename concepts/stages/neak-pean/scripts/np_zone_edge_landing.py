"""The landing of Baray's Edge: the open pavilion (`np-landing`), and between its posts the bronze gong
(`rework/edge-props`)."""
from functools import lru_cache

import numpy as np
from PIL import Image

import np_zone_edge_props as props
from np_art import graded, painting, pieces

# between the two inner posts, from under the eave to the floor: a black gong was painted there
BAY = (34, 66, 64, 111)
EAVE, FLOOR = 65, 111
# the woven roof between its ridges and boards, whose even dots are drawn together by this share
WEAVE, CLOSER, DIM = (5, 14, 93, 61), 0.66, 0.8
WORN = dict(multiply=(0.84, 0.86, 0.84), saturation=0.68)
BRONZE = dict(multiply=(0.92, 0.92, 0.88), saturation=0.86)


@lru_cache(maxsize=None)
def parts():
    return pieces(painting('landing', width=308), smallest=400)


def quiet(pixels):
    """The roof's straw and its dark gaps nearer to each other: a chequer turns into old thatch."""
    left, top, right, foot = WEAVE
    red, green, blue, there = (pixels[..., i].astype(int) for i in range(4))
    straw = np.zeros(there.shape, bool)
    straw[top:foot, left:right] = True
    straw &= (there > 0) & (red > blue + 14) & (green * 10 > red * 5)
    round_it = sum(np.roll(straw, (down, across), (0, 1)).astype(int) for down in (-1, 0, 1) for across in (-1, 0, 1))
    gaps = ~straw & (there > 0) & (round_it >= 4)
    rgb = pixels[..., :3].astype(float)
    pixels[straw, :3] = (rgb[straw] * (1 - CLOSER) + rgb[straw].mean(0) * CLOSER).round()
    pixels[gaps, :3] = (rgb[gaps] * (1 - CLOSER) + rgb[straw].mean(0) * DIM * CLOSER).round()

    return pixels


def pavilion():
    painted = np.asarray(parts()[0]).copy()
    left, top, right, foot = BAY
    painted[top:foot, left:right] = 0
    house = graded(Image.fromarray(quiet(painted)), **WORN)
    gong = graded(props.prop(props.GONG), **BRONZE)
    out = house.copy()
    out.alpha_composite(gong, ((left + right - gong.width) // 2, FLOOR - gong.height))
    out.paste(house.crop((0, 0, house.width, EAVE)), (0, 0), house.crop((0, 0, house.width, EAVE)))

    return out


PICTURES = {'dress/ed-pavilion': pavilion}
