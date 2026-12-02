"""The Phnom Kulen road's extras: a ground strip for each zone that is not jungle earth, the raiders'
log dam on the river and the frames of the great falls pouring down the climb's cliff.

Boxes are in the paintings' own pixels.
"""
import numpy as np
from PIL import Image
from scipy import ndimage

from kulen_backdrops import GROUND_ROWS, GROUND_SCALE, falls_cliff
from kulen_cut import best_period, cut, fold, hazed, resized, unmixed

# each zone's ground strip and the painting it is cut from; the zones with steps get a face cut
# from their own strip, as the trail's is from its
ZONE_GROUNDS = {'river': 'k3-ground-river', 'summit': 'k2-ground-ruins', 'pool': 'k2-ground-pool'}
ZONE_FACES = ('river', 'summit')
# the dam's walkway: its middle frame in k2-dam-break, the painted row of its plank deck and the
# deck's middle column; the deck is drawn as wide as the dam's walkway on the road (86 world px)
DAM_BOX = (473, 115, 872, 657)
DAM_DECK = (310, 670)
DAM_SCALE = 86 * 2 / 380
# the great falls in the climb's near layer: where its cliff is laid, how many frames the water
# takes to pour one length of its texture, the rows it falls each frame (a short step, so the eye
# follows it down) and the share of the texture in each frame
CLIFF_AT = 150
FALLS_FRAMES = 12
FALLS_STEP = 5
FALLS_FLOW = 0.6
# the brown boulder's middle light lifted to the thrower's rock's, and that rock's cool grey
STONE_GAIN = 2.0
STONE_TINT = (0.97, 1.0, 1.03)
# the rows of k2-fall-water left out at its top and its bottom
TEXTURE_EDGE = 60


def zone_ground(painting):
    # a strip of the zone's own paving or rock, cut and tiled as the trail's earth is
    strip = unmixed(painting.crop((0, 0, painting.width, GROUND_ROWS)))
    small = resized(strip, GROUND_SCALE)
    left, right = best_period(small, range(1, 60), range(130, small.width), 128)
    tile = fold(small.crop((left, 0, right, small.height)), 32)

    # with no body of its own under it, its last row runs on down under a raised step, so that row
    # is laid in its one most common colour
    last = np.asarray(tile)[-1]
    plain = max(map(tuple, last), key=lambda colour: (last == colour).all(axis=1).sum())
    tile.paste(Image.new('RGBA', (tile.width, 1), plain), (0, tile.height - 1))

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
    frames = Image.new('RGBA', ((right - left) * FALLS_FRAMES, bottom - top))
    for frame_index in range(FALLS_FRAMES):
        rolled = np.roll(texture, frame_index * FALLS_STEP, axis=0)[:bottom - top]
        values = cliff[top:bottom, left:right].copy()
        values[..., :3] = values[..., :3] * (1 - FALLS_FLOW) + rolled * FALLS_FLOW
        values[..., 3] = np.where(mask, 255, 0)
        frame = hazed(Image.fromarray(values.astype(np.uint8), 'RGBA'), 0.15, ground=0.15, top=int(top))
        frames.alpha_composite(frame, ((right - left) * frame_index, 0))

    place = {'x': int(CLIFF_AT + left), 'y': int(top), 'frames': FALLS_FRAMES}

    return fold(frames, 32), place


def flowing_texture(painting, width, height):
    # the falling water's texture as wide as the falls, a copy and its upside-down twin making one
    # length the water pours in exactly its frames' steps, tiled down to cover the falls, so it
    # pours round with no jump and no seam row
    body = painting.crop((0, TEXTURE_EDGE, painting.width, painting.height - TEXTURE_EDGE))
    length = FALLS_FRAMES * FALLS_STEP
    scaled = np.asarray(body.resize((width, length // 2), Image.Resampling.LANCZOS)).astype(float)
    pair = np.concatenate([scaled, scaled[::-1]], axis=0)
    repeats = int(np.ceil(height / length)) + 1

    return np.concatenate([pair] * repeats, axis=0)[:, :, :3]


def zone_grounds(painting):
    return {scene: zone_ground(painting(name)) for scene, name in ZONE_GROUNDS.items()}


def stone(sheet):
    # the Colossus's rust-brown boulder and shards, turned to the grey of the rock the Boulder
    # Thrower lifts, so his rock keeps its colour when it leaves his hands
    values = np.asarray(sheet.convert('RGBA')).astype(float)
    light = values[..., 0] * 0.3 + values[..., 1] * 0.59 + values[..., 2] * 0.11
    values[..., :3] = np.clip(light[..., None] * STONE_GAIN * np.array(STONE_TINT), 0, 255)

    return Image.fromarray(values.astype(np.uint8), 'RGBA')

