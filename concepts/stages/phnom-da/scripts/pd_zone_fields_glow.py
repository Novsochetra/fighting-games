"""The light of the three flames on the things about them, edge by edge, as pictures of the light alone that
the scene lays over the road: so the fire bowl lights the posts by it, the canes over it and the turf
under it, and not the air between."""
import numpy as np

from pd_zone_fields_day import ROAD
from pd_zone_fields_embers import fire_bowl
from pd_zone_fields_tools import picture
from pd_zone_fields_warm import light_on

FIRE_BOWL = fire_bowl(0)
# how far each beat of the flame throws, and how strong
BEATS = ((1.0, 1.0), (1.07, 0.9), (0.95, 0.8), (1.03, 0.95))
# each flame: the world column and row it burns at, how far it reaches, how much of its light the broad
# of a thing takes and how much the edges turned to it, half the breadth and height of the room its own bowl
# stands in, and the last row it comes to: a flame on the turf leaves the clay under it dark
LAMPS = {
    'stage': ((486, 122), 74, 0.34, 0.95, (14, 12), 143),
    'niche': ((1020, 131), 58, 0.3, 0.8, None, 184),
    'fire': ((1292, 106), 84, 0.34, 0.95, None, 127),
}
# the keeper's own clay lamp, dark before its flame: its rows and world columns
BOWL = (135, 141, 1020, 1028)


def light_only(pixels, spot, reach, body, rim):
    """The light alone: what `warmed` turns each pixel to, as thick as it is seen there."""
    lit, share = light_on(pixels, spot, reach, body, rim)
    alpha = np.round(np.clip(share, 0, 1) * 10) / 10 * 255
    out = np.dstack([lit, alpha]).round().astype(np.uint8)
    out[alpha == 0] = 0

    return out


def without_bowl(road, flame, room):
    """The road without the fire bowl, which does not light itself: its picture is looked for near its flame."""
    if not room:
        return road

    bowl = np.asarray(FIRE_BOWL)
    own = bowl[..., 3] > 200
    height, width = own.shape
    spots = [(top, left) for top in range(max(0, flame[1] - room[1]), flame[1] - height // 2 + 6)
             for left in range(flame[0] - room[0], flame[0] + room[0] - width + 1)]
    away = [np.abs(road[top:top + height, left:left + width, :3].astype(int) - bowl[..., :3])[own].sum() for top, left in spots]
    top, left = spots[int(np.argmin(away))]
    road[top:top + height, left:left + width][own] = 0

    return road


def about(spot, reach):
    """The road round a flame, and where the flame is in it."""
    far = round(reach * 1.1)
    left, top = spot[0] - far, max(0, spot[1] - far)

    return ROAD[top:min(216, spot[1] + far), left:spot[0] + far].copy(), (far, spot[1] - top), top


def past_the_bowl(light, left, top):
    """The light without what of it falls on the back of the bowl it burns in."""
    first, last, start, end = BOWL
    light[max(0, first - top):max(0, last - top), max(0, start - left):max(0, end - left)] = 0

    return light


def glow_pieces():
    out = {}
    for name, (spot, reach, body, rim, room, last) in LAMPS.items():
        road, flame, top = about(spot, reach)
        road = without_bowl(road, flame, room)
        road[last - top:] = 0
        for beat, (far, strong) in enumerate(BEATS):
            light = light_only(road, flame, reach * far, body * strong, rim * strong)
            out[f'fields-glow-{name}-{beat}'] = picture(past_the_bowl(light, spot[0] - flame[0], top))
        print(f'{name}: middle {spot[0] - 300}, first row {top}')

    return out
