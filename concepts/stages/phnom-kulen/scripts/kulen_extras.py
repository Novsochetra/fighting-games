"""The Phnom Kulen road's extras: a ground strip for each zone that is not jungle earth, the raiders'
log dam on the river and the frames of the great falls pouring down the climb's cliff.

Boxes are in the paintings' own pixels.
"""
import numpy as np
from PIL import Image
from scipy import ndimage

from kulen_backdrops import GROUND_ROWS, GROUND_SCALE, falls_cliff
from kulen_cut import best_period, cut, fold, hazed, resized, unmixed

# each zone's ground strip and the painting it is cut from
ZONE_GROUNDS = {'river': 'k3-ground-river', 'summit': 'k2-ground-ruins', 'pool': 'k2-ground-pool'}
# the dam's walkway: its middle frame in k2-dam-break, the painted row of its plank deck and the
# deck's middle column; the deck is drawn as wide as the dam's walkway on the road (86 world px)
DAM_BOX = (473, 115, 872, 657)
DAM_DECK = (310, 670)
DAM_SCALE = 86 * 2 / 380
# the great falls in the climb's near layer: where its cliff is laid, how many frames the water
# takes to pour one length of its texture, and the share of the texture in each frame
CLIFF_AT = 150
FALLS_FRAMES = 6
FALLS_FLOW = 0.6
# the rows of k2-fall-water left out at its top and its bottom
TEXTURE_EDGE = 60


def zone_ground(painting):
    # a strip of the zone's own paving or rock, cut and tiled as the trail's earth is
    strip = unmixed(painting.crop((0, 0, painting.width, GROUND_ROWS)))
    small = resized(strip, GROUND_SCALE)
    left, right = best_period(small, range(1, 60), range(130, small.width), 128)
    tile = fold(small.crop((left, 0, right, small.height)), 32)
    alpha = np.asarray(tile.getchannel('A'))

    return tile, next(y for y in range(tile.height) if alpha[y].all())


def dam(painting):
    # the log dam with its walkway and sluice wheel, at the props' half scale; its feet are the
    # middle of its deck, which stands on the dam's walkway
    sheet = painting('k2-dam-break')
    sprite = cut(sheet, DAM_BOX, DAM_SCALE, main=True)
    if sprite.width % 2:
        padded = Image.new('RGBA', (sprite.width + 1, sprite.height))
        padded.alpha_composite(sprite)
        sprite = padded

    feet = {
        'feetX': round((DAM_DECK[1] - DAM_BOX[0]) * DAM_SCALE),
        'feetY': round((DAM_DECK[0] - DAM_BOX[1]) * DAM_SCALE),
    }

    return fold(sprite, 32), feet


def falls_frames(painting):
    # the water of the great falls, its texture pouring down one step a frame over the painted
    # water and hazed as the cliff is; the frames sit side by side, laid where the water is
    cliff = np.asarray(falls_cliff(painting)).astype(float)
    light = cliff[..., :3].mean(axis=2)
    # the falls' light streaks and the darker ones between them are one column of water
    streaks = (cliff[..., 3] > 0) & (light > 150) & (cliff[..., 2] >= cliff[..., 0] - 15)
    water = ndimage.binary_fill_holes(ndimage.binary_closing(streaks, iterations=3)) & (cliff[..., 3] > 0)
    rows, columns = np.nonzero(water)
    top, bottom, left, right = rows.min(), rows.max() + 1, columns.min(), columns.max() + 1
    mask = water[top:bottom, left:right]

    texture = flowing_texture(painting('k2-fall-water'), right - left, bottom - top)
    step = texture.shape[0] // FALLS_FRAMES
    frames = Image.new('RGBA', ((right - left) * FALLS_FRAMES, bottom - top))
    for frame_index in range(FALLS_FRAMES):
        rolled = np.roll(texture, frame_index * step, axis=0)[:bottom - top]
        values = cliff[top:bottom, left:right].copy()
        values[..., :3] = values[..., :3] * (1 - FALLS_FLOW) + rolled * FALLS_FLOW
        values[..., 3] = np.where(mask, 255, 0)
        frame = hazed(Image.fromarray(values.astype(np.uint8), 'RGBA'), 0.15, ground=0.15, top=int(top))
        frames.alpha_composite(frame, ((right - left) * frame_index, 0))

    place = {'x': int(CLIFF_AT + left), 'y': int(top), 'frames': FALLS_FRAMES}

    return fold(frames, 32), place


def flowing_texture(painting, width, height):
    # the falling water's texture as wide as the falls, tiled down to cover them, each copy below
    # the last turned upside down so no seam row shows, and a whole number of frame steps long so it
    # pours round with no jump
    # the painting's own first and last rows are lighter than its water, so they are left out
    body = painting.crop((0, TEXTURE_EDGE, painting.width, painting.height - TEXTURE_EDGE))
    scaled = np.asarray(body.resize((width, round(body.height * width / body.width)), Image.Resampling.LANCZOS)).astype(float)
    pair = np.concatenate([scaled, scaled[::-1]], axis=0)
    repeats = int(np.ceil(height / pair.shape[0])) + 1
    tiled = np.concatenate([pair] * repeats, axis=0)
    length = (tiled.shape[0] // FALLS_FRAMES) * FALLS_FRAMES

    return tiled[:length, :, :3]


def zone_grounds(painting):
    return {scene: zone_ground(painting(name)) for scene, name in ZONE_GROUNDS.items()}
