"""The Conduit's carved stone, cut from ChatGPT's paintings and set in the drain's light: the
old lintel over the sump, and the drowned stones, whole.
"""
import numpy as np
from PIL import Image

from np_art import MISSION, painting, pieces
from np_settle import settled
from np_zone_conduit_cells import art, few
from np_zone_conduit_tone import toned

# rework/d-lintel-2 so wide that the lintel is as long as its deck
WIDE, COLOURS, DEEP = 107, 40, 64
# it is painted a little lower than the deck stands over the pool: the plinths' own rows once more, turned over, so
# many from this row on, and what of them the water lies over
PLINTH, SOAKED = 50, 8


def lintel():
    """A fallen door lintel over the sump, on a broken pillar and two tumbled blocks."""
    whole = art('d-lintel-2', WIDE, COLOURS)
    solid = whole[..., 3] > 0
    # but for the dark line over the edge they walk on
    stone = whole[solid.any(1)][1:, solid.any(0)]
    more = DEEP - len(stone)
    stone = np.concatenate([stone[:PLINTH + more], stone[PLINTH:PLINTH + more][::-1], stone[PLINTH + more:]])
    # the day comes down on its right end
    light = np.interp(np.arange(stone.shape[1]), [0, 52, 78, 95], [0.54, 0.56, 0.7, 0.74])

    return under_water(toned(stone, light[None]), SOAKED, 0.35)


def drowned(number):
    """One of drowned-things' eight, from the left, on its own grid."""
    whole = pieces(painting(str(MISSION / 'chatgpt/drowned-things.png'), None, 256))[number]

    return few(np.asarray(whole.crop(whole.getbbox())), 28)


def under_water(pixels, rows, share, colour=(16, 50, 54)):
    """Its lowest `rows` rows seen through the water they stand in."""
    out = pixels.copy()
    low = out[-rows:]
    solid = low[..., 3] > 0
    low[solid, :3] = (low[solid, :3] * (1 - share) + np.array(colour) * share).round()

    return out


def decks():
    return {'npDrainLintel96': settled(Image.fromarray(lintel()))}
