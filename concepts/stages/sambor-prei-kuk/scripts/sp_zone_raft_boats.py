"""What sp_rides.py's ferry pictures need to sit in the Old Moat's light: the brick raft's posts carry the
rope and its load is fresh brick and sacks of rice; the canoes are dark teak, low in the water, with
their paddles in it.
"""
import numpy as np
from PIL import Image

from sp_art import GAME
from sp_zone_raft_bricks import heap
from sp_zone_raft_logs import WATER, post, shadow

DRESS = GAME / 'backdrops/sambor-prei-kuk/dress'
# the painted raft's walk row
RAFT_WALK = 19


def dress(name):
    return Image.open(DRESS / f'{name}.png').convert('RGBA')


def footless(picture, rows):
    # a dress piece without the shadow rows under its foot
    values = np.asarray(picture).copy()[: picture.height - rows]
    cut = Image.fromarray(values, 'RGBA')

    return cut.crop(cut.getbbox())


def load():
    # rice for the camp and bricks for its wall
    bricks, sacks = heap(), footless(dress('rd-sacks'), 3)
    out = Image.new('RGBA', (bricks.width + sacks.width - 1, 25))
    out.alpha_composite(sacks, (0, 25 - sacks.height))
    out.alpha_composite(bricks, (out.width - bricks.width, 25 - bricks.height))

    return out


def ring_posts(values, walk):
    # a post at each end of the deck with the block the ferry's rope runs through
    shifted = np.zeros_like(values)
    out = values.copy()
    for x in (20, 113):
        post(shifted, x, 1)

    top = walk - RAFT_WALK
    region = shifted[: values.shape[0] - top]
    seen = region[..., 3] > 0
    out[top:][seen] = region[seen]

    return out


def brick_raft(raft):
    # the first raft of the two: the painted pontoon, its lamp post gone for the raiders' load
    values = np.asarray(raft).copy()
    values[:18, 104:] = 0
    sheet = np.zeros((values.shape[0] + 11, values.shape[1], 4), np.uint8)
    sheet[6:values.shape[0] + 6] = values

    # under its waterline the hull shows dark through the water, broken by ripples, as the log raft's does
    under = np.zeros((sheet.shape[0] - 6, values.shape[1], 4), np.uint8)
    shadow(under, 8, 126, seed=6)

    under = under[WATER:]
    target = sheet[6 + WATER:6 + WATER + len(under)]
    seen = (under[..., 3] > 0) & (target[..., 3] == 0)
    target[seen] = under[seen]

    picture = Image.fromarray(ring_posts(sheet, RAFT_WALK + 6), 'RGBA')
    cargo = load()
    picture.alpha_composite(cargo, (110 - cargo.width, 6 + RAFT_WALK + 1 - cargo.height))

    return picture
