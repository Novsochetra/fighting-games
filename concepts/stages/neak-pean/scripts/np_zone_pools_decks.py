"""What is walked on in the Four Pools and is not ground: the giant's root over the sunken lane, the
raiders' dredging stage with its arm and bucket, and their bamboo bridge over the emptied pool. Each picture is centred on its deck; `WALK` is the row underfoot.
"""
import numpy as np

from np_art import MISSION, graded, painting, pieces, trimmed
from np_layers_temple_kit import canvas, image, pixels
from np_pools_paint import settled, things
from np_zone_pools_trees_near import root_walk

# rows of a painted board floor left out, so that it is seen from the side as all of the road is: the
# first of them in each length of the bridge, and how many
BOARDS = {'poolBridgeA': (13, 5), 'poolBridgeB': (18, 5), 'poolBridgeC': (15, 5)}
# the row of each length its floor and the beam under it end on: what stands under that lies in the emptied
# pool's own haze, more of it the deeper it stands, so that whoever fights before it is found at once and no
# post seems to be of two pieces
UNDER, HAZE, HAZY, FADES = {'poolBridgeA': 34, 'poolBridgeB': 36, 'poolBridgeC': 33}, (106, 100, 78), 0.42, 44
# the stage's bamboo, as dry as the bridge's
DRY = (1.0, 0.96, 0.84)


def dredge(width=177):
    """The painted stage in two: itself with its arm, on a canvas as wide each side of its deck, and
    the bucket on its rope."""
    whole = trimmed(painting(MISSION / 'chatgpt/dredge-stage.png', width=width))
    values = tanned(pixels(whole))
    rope_left = int(whole.width * 0.875)
    rope_top = int(whole.height * 0.1)
    bucket = np.zeros_like(values)
    bucket[rope_top:, rope_left:] = values[rope_top:, rope_left:]
    values[rope_top:, rope_left:] = 0

    return image(values), max(pieces(image(bucket)), key=lambda piece: piece.height)


def tanned(values):
    """The painting's red bamboo brought toward the camp's brown, and all of it a step greyer than the kerb,
    as mustard poles outshone the chapel beside them."""
    rgb = values[..., :3].astype(float)
    red = (rgb[..., 0] > rgb[..., 1] * 1.25)[..., None]
    brown = np.where(red, np.clip(rgb * (0.96, 1.12, 1.06), 0, 255), rgb)
    values[..., :3] = weathered(brown).astype(np.uint8)

    return values


def weathered(rgb, share=0.34):
    """Colours gone `share` of the way to the grey-straw of old bamboo as bright as themselves."""
    bright = (rgb * (0.3, 0.59, 0.11)).sum(-1, keepdims=True)

    return np.clip(rgb * (1 - share) + bright * (1.04, 0.98, 0.78) * share, 0, 255) * 0.96


def bridge(index, name):
    """A length of the bridge at a fifth of the painting, its floor's far edge folded onto its near one."""
    piece = things('o-bridge', 307, 40)[index]
    first, rows = BOARDS[name]
    values = pixels(graded(piece, multiply=(0.98, 1.06, 0.92)))
    whole = np.concatenate([values[:first], values[first + rows:]])

    return settled(image(hazed(whole, UNDER[name])), 0.14)


def hazed(values, top):
    share = np.clip((np.arange(len(values)) - top) / FADES, 0, 1)[:, None, None] * HAZY
    values[..., :3] = values[..., :3] * (1 - share) + np.array(HAZE) * share

    return values


def widened(picture, middle):
    """Clear columns added so that the picture's own column `middle` is its middle."""
    half = max(middle, picture.width - middle)
    out = canvas(half * 2, picture.height)
    out.alpha_composite(picture, (half - middle, 0))

    return out


def roped(bucket, more=5):
    """The rope's cut end away, and enough rope over it to reach the lashing on the arm's tip."""
    values = pixels(bucket)

    return image(np.concatenate([values[3:3 + more], values[2:]]))


def swung(bucket, lean, room=4):
    """The bucket on its rope, each row further out than the one above it."""
    values = pixels(bucket)
    out = np.zeros((bucket.height, bucket.width + room * 2, 4), np.uint8)
    for y in range(bucket.height):
        across = room + int(round(lean * (y / bucket.height) ** 1.0))
        out[y, across:across + bucket.width] = values[y]

    return image(out)


def layers():
    frame, bucket = dredge()
    decks = {
        'poolRoot': root_walk(),
        'poolDredge': widened(settled(graded(frame, multiply=DRY, saturation=0.68), 0.16, 16), int(frame.width * 0.372)),
        **{name: bridge(i, name) for i, name in enumerate(BOARDS)},
    }
    lone = settled(graded(roped(bucket), multiply=DRY, saturation=0.68), 0.16, 16)
    swings = {f'dress/pool-bucket-{i}': swung(lone, lean) for i, lean in enumerate((-3, -1.6, 0, 1.6, 3))}

    return {**{f'decks/{name}': picture for name, picture in decks.items()}, **swings}
